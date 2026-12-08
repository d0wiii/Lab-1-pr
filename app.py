from flask import Flask, render_template, request, redirect, url_for
from logger_config import setup_logger
from output_handlers import WebOutputHandler, FileCustomerStorage
from Cashier import Cashier
from CashRegister import CashRegister
from customer import Customer, VIPCustomer
from DiscountSystem1 import DiscountSystem
from Inventory import Inventory
from product import Product, PerishableProduct
from ShoppingCart import ShoppingCart
from SupermarketSimulation import SupermarketSimulation

app = Flask(__name__)

# Ініціалізуємо логер, веб-вивід та JSON-базу клієнтів
logger = setup_logger("supermarket.log")
web_output = WebOutputHandler()
customer_storage = FileCustomerStorage("customers_db.json")

# Каталог товарів
CATALOG = {
    "Фрукти": [
        PerishableProduct("4820001234567", "Яблуко", 15.0, "Фрукти", (10.0, 10.0, 10.0), {"proteins": 0.3, "fats": 0.2, "carbs": 14.0}, 14),
        PerishableProduct("4820001234568", "Банан", 30.0, "Фрукти", (15.0, 5.0, 5.0), {"proteins": 1.1, "fats": 0.3, "carbs": 23.0}, 5)
    ],
    "Випічка": [
        PerishableProduct("4820007654321", "Хліб", 25.0, "Випічка", (20.0, 10.0, 10.0), {"proteins": 8.0, "fats": 1.0, "carbs": 49.0}, 3),
        PerishableProduct("4820007654322", "Булочка", 12.0, "Випічка", (10.0, 10.0, 10.0), {"proteins": 6.0, "fats": 3.0, "carbs": 40.0}, 2)
    ],
    "Напої": [
        Product("4820006767671", "Pepsi", 50.0, "Напої", (20.0, 10.0, 10.0), {"proteins": 0.0, "fats": 0.0, "carbs": 11.0}),
        Product("4820006767672", "Вишневий сік", 100.0, "Напої", (20.0, 10.0, 10.0), {"proteins": 0.5, "fats": 0.0, "carbs": 12.0})
    ]
}

# Стан поточної сесії магазину
state = {
    "customer": None,
    "is_vip": False,
    "cart": ShoppingCart(output=web_output, capacity=20),
    "inventory": Inventory(output=web_output),
    "discount_system": DiscountSystem(output=web_output),
    "cashier": Cashier(101, "Марія", 15.0, (8, 20), output=web_output),
    "simulation": SupermarketSimulation("Сільпо", (8, 22), output=web_output),
    "promo_applied": False
}

# Наповнюємо склад і реєструємо касу при старті сервера
for products in CATALOG.values():
    for prod in products:
        state["inventory"].add_product_stock(prod, quantity=50)

register = CashRegister(1, output=web_output, cashier=state["cashier"])
state["simulation"].add_register(register)
state["register"] = register
web_output.clear()  # Очищаємо технічні повідомлення старту складу


def find_product_by_barcode(barcode: str):
    for products in CATALOG.values():
        for prod in products:
            if prod.barcode == barcode:
                return prod
    return None


@app.route("/", methods=["GET"])
def index():
    return render_template(
        "index.html",
        catalog=CATALOG,
        customer=state["customer"],
        is_vip=state["is_vip"],
        cart=state["cart"],
        cashier=state["cashier"],
        register=state["register"],
        logs=web_output.logs,
        promo_applied=state["promo_applied"]
    )


@app.route("/login", methods=["POST"])
def login():
    name = (request.form.get("customer_name") or "Олексій").strip()
    vip_choice = request.form.get("is_vip") == "on"

    web_output.clear()
    state["cart"].clear()
    state["promo_applied"] = False

    saved = customer_storage.get_customer_data(name)
    if saved is not None:
        is_vip = saved["is_vip"]
        budget = saved["budget"]
        web_output.write(f"🔄 З поверненням, {name}! Профіль завантажено з бази (баланс: {budget:.2f} грн).")
    else:
        is_vip = vip_choice
        budget = 500.0
        customer_storage.save_customer_data(name, is_vip, budget)
        web_output.write(f"🆕 Створено нового покупця: {name} (стартовий баланс: {budget:.2f} грн).")

    if is_vip:
        customer = VIPCustomer(1, name, budget, [], {"Фрукти", "Випічка"}, output=web_output, cashback_percent=5.0)
    else:
        customer = Customer(1, name, budget, [], {"Фрукти", "Випічка"}, output=web_output)

    state["customer"] = customer
    state["is_vip"] = is_vip
    web_output.write(f"👋 Вітаємо! {customer.get_role_info()}")
    return redirect(url_for("index"))


@app.route("/add_to_cart", methods=["POST"])
def add_to_cart():
    if not state["customer"]:
        return redirect(url_for("index"))

    barcode = request.form.get("barcode")
    product = find_product_by_barcode(barcode)
    if product and state["cart"].add_item(product):
        customer = state["customer"]
        customer.shopping_list.append(product.name)
        if product.category in customer.favorite_categories:
            web_output.write(f"🌟 {customer.name} дуже радий(а) додати улюблений товар: {product.name}")

    return redirect(url_for("index"))


@app.route("/apply_promo", methods=["POST"])
def apply_promo():
    if not state["customer"] or not state["cart"].items or state["promo_applied"]:
        return redirect(url_for("index"))

    code = (request.form.get("promo_code") or "").strip().upper()
    ds = state["discount_system"]
    if code in ds.promo_codes:
        percent = ds.promo_codes[code]
        web_output.write(f"🎉 Застосовано промокод '{code}' (-{percent}%)")
        for item in set(state["cart"].items):
            item.apply_discount(percent, output=web_output)
        state["promo_applied"] = True
    else:
        web_output.write(f"⚠️ Промокод '{code}' недійсний!")

    return redirect(url_for("index"))


@app.route("/checkout", methods=["POST"])
def checkout():
    customer = state["customer"]
    cart = state["cart"]
    if not customer or not cart.items:
        web_output.write("⚠️ Кошик порожній — нічого оплачувати!")
        return redirect(url_for("index"))

    customer.cart = list(cart.items)
    total_before_pay = cart.calculate_total()

    register = state["register"]
    register.add_to_queue(customer)
    state["simulation"].run_simulation_step(current_hour=10)

    # Оновлюємо баланс у базі та нараховуємо бонуси
    customer_storage.save_customer_data(customer.name, state["is_vip"], customer.budget)
    state["discount_system"].add_loyalty_points(customer.person_id, total_before_pay)
    state["simulation"].print_summary()

    cart.clear()
    state["promo_applied"] = False
    return redirect(url_for("index"))


@app.route("/reset_catalog", methods=["POST"])
def reset_catalog():
    """Відновлює початкові ціни товарів після знижок."""
    CATALOG["Фрукти"][0].price = 15.0
    CATALOG["Фрукти"][1].price = 30.0
    CATALOG["Випічка"][0].price = 25.0
    CATALOG["Випічка"][1].price = 12.0
    CATALOG["Напої"][0].price = 50.0
    CATALOG["Напої"][1].price = 100.0
    state["promo_applied"] = False
    web_output.write("🔄 Ціни в каталозі скинуто до початкових.")
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
