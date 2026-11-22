from logger_config import setup_logger
from output_handlers import FileOutputHandler, FileCustomerStorage
from Cashier import Cashier
from CashRegister import CashRegister
from customer import Customer, VIPCustomer
from DiscountSystem1 import DiscountSystem
from Inventory import Inventory
from product import Product, PerishableProduct
from ShoppingCart import ShoppingCart
from SupermarketSimulation import SupermarketSimulation


def run_simulation():
    logger = setup_logger("supermarket.log")
    file_output = FileOutputHandler("simulation_report.txt")
    customer_storage = FileCustomerStorage("customers_db.json")
    logger.info("Ініціалізація симуляції супермаркету")

    catalog = {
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

    inventory = Inventory(output=file_output)
    for category_products in catalog.values():
        for product in category_products:
            inventory.add_product_stock(product, quantity=50)

    customer_name = (input("Введіть ім'я покупця: ") or "Олексій").strip()
    saved_profile = customer_storage.get_customer_data(customer_name)

    if saved_profile is not None:
        is_vip = saved_profile["is_vip"]
        budget = saved_profile["budget"]
        status_text = "VIP-покупець 👑" if is_vip else "звичайний покупець"
        print(f"🔄 З поверненням, {customer_name}! Система впізнала вас ({status_text}, баланс: {budget:.2f} грн).")
        logger.info(f"Завантажено профіль покупця '{customer_name}' (is_vip={is_vip}, budget={budget})")
    else:
        is_vip = input("Новий клієнт! Це VIP-покупець із кешбеком? (так/ні): ").strip().lower() == "так"
        budget = 500.0
        customer_storage.save_customer_data(customer_name, is_vip, budget)
        logger.info(f"Створено новий профіль покупця '{customer_name}' (is_vip={is_vip})")

    if is_vip:
        customer = VIPCustomer(1, customer_name, budget, [], {"Фрукти", "Випічка"}, output=file_output, cashback_percent=5.0)
    else:
        customer = Customer(1, customer_name, budget, [], {"Фрукти", "Випічка"}, output=file_output)

    cart = ShoppingCart(output=file_output, capacity=20)
    file_output.write(f"Вітаємо! {customer.get_role_info()}")

    while True:
        print("\nДоступні категорії:")
        categories = list(catalog.keys())
        for i, cat in enumerate(categories, 1):
            print(f"{i}. {cat}")
        print("0. Завершити вибір і перейти до каси")

        choice = input("Оберіть номер категорії: ")
        if choice == "0":
            break

        if choice.isdigit() and 1 <= int(choice) <= len(categories):
            selected_category = categories[int(choice) - 1]
            products_in_cat = catalog[selected_category]
            for j, prod in enumerate(products_in_cat, 1):
                print(f"{j}. {prod.get_formatted_info()}")

            prod_choice = input("Оберіть номер товару (або 0 для повернення): ")
            if prod_choice.isdigit() and 1 <= int(prod_choice) <= len(products_in_cat):
                chosen_product = products_in_cat[int(prod_choice) - 1]
                if cart.add_item(chosen_product):
                    customer.shopping_list.append(chosen_product.name)
                    if chosen_product.category in customer.favorite_categories:
                        file_output.write(f"🌟 {customer.name} дуже радий(а) додати улюблений товар: {chosen_product.name}")

    customer.cart = cart.items
    if not cart.items:
        file_output.write("\nКошик порожній. Покупець пішов додому без покупок.")
        print("Симуляцію завершено. Перевірте файли simulation_report.txt та supermarket.log")
        return

    discount_system = DiscountSystem(output=file_output)
    promo_code = "SUMMER2026"
    if promo_code in discount_system.promo_codes:
        discount_percent = discount_system.promo_codes[promo_code]
        file_output.write(f"🎉 Застосовано промокод '{promo_code}' (-{discount_percent}%)")
        for item in set(cart.items):
            item.apply_discount(discount_percent, output=file_output)

    discounted_total = cart.calculate_total()

    cashier = Cashier(101, "Марія", 15.0, (8, 20), output=file_output)
    register = CashRegister(1, output=file_output, cashier=cashier)

    simulation = SupermarketSimulation("Сільпо", (8, 22), output=file_output)
    simulation.add_register(register)

    file_output.write("\n--- 👥 Учасники на касі ---")
    for person in [cashier, customer]:
        file_output.write(person.get_role_info())

    register.add_to_queue(customer)
    simulation.run_simulation_step(current_hour=10)

    # Оновлюємо баланс покупця у файлі бази даних після покупки
    customer_storage.save_customer_data(customer.name, is_vip, customer.budget)

    discount_system.add_loyalty_points(customer.person_id, discounted_total)
    simulation.print_summary()

    print("\n✅ Роботу завершено! Результати записано у 'simulation_report.txt', базу клієнтів — у 'customers_db.json', логи — у 'supermarket.log'.")


if __name__ == "__main__":
    run_simulation()