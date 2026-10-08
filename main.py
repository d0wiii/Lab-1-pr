from Cashier import Cashier
from CashRegister import CashRegister
from customer import Customer
from DiscountSystem1 import DiscountSystem
from Inventory import Inventory
from product import Product
from ShoppingCart import ShoppingCart
from SupermarketSimulation import SupermarketSimulation


def run_simulation():
    print("=== 🛒 ЗАПУСК СИМУЛЯЦІЇ СУПЕРМАРКЕТУ ===\n")

    # 1. Створюємо товари (Product)
    apple = Product(
        barcode="4820001234567",
        name="Яблуко",
        price=15.0,
        category="Фрукти",
        dimensions=(10.0, 10.0, 10.0),
        nutritional_info={"proteins": 0.3, "fats": 0.2, "carbs": 14.0}
    )

    bread = Product(
        barcode="4820007654321",
        name="Хліб",
        price=25.0,
        category="Випічка",
        dimensions=(20.0, 10.0, 10.0),
        nutritional_info={"proteins": 8.0, "fats": 1.0, "carbs": 49.0}
    )

    # 2. Додаємо товари на склад (Inventory)
    inventory = Inventory()
    inventory.add_product_stock(apple, quantity=50)
    inventory.add_product_stock(bread, quantity=30)

    # 3. Створюємо покупця (Customer) та кошик (ShoppingCart)
    customer = Customer(
        customer_id=1,
        name="Олексій",
        budget=500.0,
        shopping_list=["Яблуко", "Хліб"],
        favorite_categories={"Фрукти", "Випічка"}
    )

    cart = ShoppingCart(capacity=20)
    cart.add_item(apple)
    cart.add_item(bread)

    print(f"🌟 {customer.name} дуже радий додати улюблений товар: {apple.name}")
    print(f"🌟 {customer.name} дуже радий додати улюблений товар: {bread.name}")
    # Прив'язуємо товари з кошика до покупця для каси
    customer.cart = cart.items

    # 4. Застосовуємо систему знижок (DiscountSystem)
    discount_system = DiscountSystem()
    current_total = cart.calculate_total()
    print(f"\nСума в кошику до знижки: {current_total:.2f} грн")

    # Перевіряємо промокод
    discounted_total = discount_system.apply_promo_code("SUMMER2026", current_total)

    # 5. Створюємо касира та касу
    cashier = Cashier(
        cashier_id=101,
        name="Марія",
        scan_speed=15.0,
        shift_hours=(8, 20)
    )
    register = CashRegister(register_id=1, cashier=cashier)

    # 6. Створюємо симуляцію та додаємо до неї касу
    simulation = SupermarketSimulation(name="Сільпо", working_hours=(8, 22))
    simulation.add_register(register)

    print("Касу №1 відчинено!")
    print("Касир: Марія")

    # 7. Додаємо покупця в чергу
    register.add_to_queue(customer)

    print("Список покупок:", customer.shopping_list)
    print("Улюблені категорії:", customer.favorite_categories)
    # 8. Запускаємо крок симуляції (симуляція сама викличе process_checkout!)
    print("\n--- Запуск кроку симуляції ---")
    simulation.run_simulation_step(current_hour=10)

    # Нараховуємо бонуси
    discount_system.add_loyalty_points(customer.customer_id, discounted_total)

    
    print("\n--- Запуск кроку симуляції ---")
    simulation.run_simulation_step(current_hour=10)
    simulation.print_summary()


if __name__ == "__main__":
    run_simulation()
