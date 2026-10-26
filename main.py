from Cashier import Cashier
from CashRegister import CashRegister
from customer import Customer
from DiscountSystem1 import DiscountSystem
from Inventory import Inventory
from product import Product
from ShoppingCart import ShoppingCart
from SupermarketSimulation import SupermarketSimulation


def run_simulation():
    print("=== 🛒 ЗАПУСК ІНТЕРАКТИВНОЇ СИМУЛЯЦІЇ СУПЕРМАРКЕТУ ===\n")

    # 1. Створюємо загальний каталог доступних товарів у магазині
    catalog = {
        "Фрукти": [
            Product(
                barcode="4820001234567",
                name="Яблуко",
                price=15.0,
                category="Фрукти",
                dimensions=(10.0, 10.0, 10.0),
                nutritional_info={"proteins": 0.3, "fats": 0.2, "carbs": 14.0}
            ),
            Product(
                barcode="4820001234568",
                name="Банан",
                price=30.0,
                category="Фрукти",
                dimensions=(15.0, 5.0, 5.0),
                nutritional_info={"proteins": 1.1, "fats": 0.3, "carbs": 23.0}
            )
        ],
        "Випічка": [
            Product(
                barcode="4820007654321",
                name="Хліб",
                price=25.0,
                category="Випічка",
                dimensions=(20.0, 10.0, 10.0),
                nutritional_info={"proteins": 8.0, "fats": 1.0, "carbs": 49.0}
            ),
            Product(
                barcode="4820007654322",
                name="Булочка",
                price=12.0,
                category="Випічка",
                dimensions=(10.0, 10.0, 10.0),
                nutritional_info={"proteins": 6.0, "fats": 3.0, "carbs": 40.0}
            )
        ],
        "Напої": [
            Product(
                barcode="4820006767671",
                name="Pepsi",
                price=50.0,
                category="Напої",
                dimensions=(20.0, 10.0, 10.0),
                nutritional_info={"proteins": 8.0, "fats": 10.0, "carbs": 100.0}
            ),
            Product(
                barcode="4820006767672",
                name="Вишневий сік",
                price=100.0,
                category="Напої",
                dimensions=(20.0, 10.0, 10.0),
                nutritional_info={"proteins": 8.0, "fats": 5.0, "carbs": 90.0}
            )
        ]
    }

    # 2. Додаємо товари на склад (Inventory)
    inventory = Inventory()
    for category_products in catalog.values():
        for product in category_products:
            inventory.add_product_stock(product, quantity=50)

    print("-" * 40)

    # 3. Створюємо покупця (Customer) та кошик (ShoppingCart)
    customer_name = input("Введіть ім'я покупця: ") or "Олексій"
    customer = Customer(
        customer_id=1,
        name=customer_name,
        budget=500.0,
        shopping_list=[],
        favorite_categories={"Фрукти", "Випічка"}
    )

    cart = ShoppingCart(capacity=20)

    # 4. Інтерактивний вибір товарів покупцем через консоль
    print(f"\n Вітаємо, {customer.name}! Ваш бюджет: {customer.budget:.2f} грн.")
    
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
            print(f"\nТовари в категорії '{selected_category}':")
            
            products_in_cat = catalog[selected_category]
            for j, prod in enumerate(products_in_cat, 1):
                print(f"{j}. {prod.name} — {prod.price:.2f} грн")
            
            prod_choice = input("Оберіть номер товару для додавання в кошик (або 0 для повернення): ")
            
            if prod_choice.isdigit() and 1 <= int(prod_choice) <= len(products_in_cat):
                chosen_product = products_in_cat[int(prod_choice) - 1]
                
                # Додаємо товар у кошик та до списку покупок покупця
                if cart.add_item(chosen_product):
                    customer.shopping_list.append(chosen_product.name)
                    if chosen_product.category in customer.favorite_categories:
                        print(f"🌟 {customer.name} дуже радий(а) додати улюблений товар: {chosen_product.name}")
            elif prod_choice != "0":
                print("⚠️ Невірний вибір товару!")
        else:
            print("⚠️ Невідома категорія, спробуйте ще раз.")

    print(f"🌟 {customer.name} дуже радий додати улюблений товар: {apple.name}")
    print(f"🌟 {customer.name} дуже радий додати улюблений товар: {bread.name}")
    # Прив'язуємо товари з кошика до покупця для каси
    customer.cart = cart.items

    # Якщо нічого не купили, завершуємо симуляцію
    if not cart.items:
        print("\n Кошик порожній. Покупець пішов додому без покупок.")
        return

    discount_system = DiscountSystem()
    current_total = cart.calculate_total()
    print(f"\nСума в кошику до знижки: {current_total:.2f} грн")

    
    promo_code = "SUMMER2026"
    if promo_code in discount_system.promo_codes:
        discount_percent = discount_system.promo_codes[promo_code]
        print(f"🎉 Застосовано промокод '{promo_code}' (-{discount_percent}%)")
        
        discounted_items = set()
        for item in cart.items:
            if item not in discounted_items:
                item.apply_discount(discount_percent)
                discounted_items.add(item)
            
    discounted_total = cart.calculate_total()
    print(f"Сума в кошику після знижки: {discounted_total:.2f} грн")

    # 6. Створюємо касира та касу
    cashier = Cashier(
        cashier_id=101,
        name="Марія",
        scan_speed=15.0,
        shift_hours=(8, 20)
    )
    register = CashRegister(register_id=1, cashier=cashier)

    # 7. Створюємо симуляцію та додаємо до неї касу
    simulation = SupermarketSimulation(name="Сільпо", working_hours=(8, 22))
    simulation.add_register(register)

    # 8. Додаємо покупця в чергу та відкриваємо касу
    print("\nКасу №1 відчинено!")
    print(f"Касир: {cashier.name}")

    register.add_to_queue(customer)
    print("Список покупок покупця:", customer.shopping_list)
    print("Улюблені категорії:", customer.favorite_categories)

    # 9. Запускаємо крок симуляції (симуляція сама викличе process_checkout!)
    print("\n--- Запуск кроку симуляції ---")
    simulation.run_simulation_step(current_hour=10)

    # Нараховуємо бонуси
    discount_system.add_loyalty_points(customer.customer_id, discounted_total)

    # Виводимо підсумковий звіт
    simulation.print_summary()


if __name__ == "__main__":
    run_simulation()
