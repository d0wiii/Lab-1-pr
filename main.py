from Cashier import Cashier
from CashRegister import CashRegister
from customer import Customer, VIPCustomer
from DiscountSystem1 import DiscountSystem
from Inventory import Inventory
from product import Product, PerishableProduct
from ShoppingCart import ShoppingCart
from SupermarketSimulation import SupermarketSimulation


def run_simulation():
    print("=== 🛒 ЗАПУСК ІНТЕРАКТИВНОЇ СИМУЛЯЦІЇ СУПЕРМАРКЕТУ  ===\n")

    catalog = {
        "Фрукти": [
            PerishableProduct(
                barcode="4820001234567",
                name="Яблуко",
                price=15.0,
                category="Фрукти",
                dimensions=(10.0, 10.0, 10.0),
                nutritional_info={"proteins": 0.3, "fats": 0.2, "carbs": 14.0},
                days_until_expiry=14
            ),
            PerishableProduct(
                barcode="4820001234568",
                name="Банан",
                price=30.0,
                category="Фрукти",
                dimensions=(15.0, 5.0, 5.0),
                nutritional_info={"proteins": 1.1, "fats": 0.3, "carbs": 23.0},
                days_until_expiry=5
            )
        ],
        "Випічка": [
            PerishableProduct(
                barcode="4820007654321",
                name="Хліб",
                price=25.0,
                category="Випічка",
                dimensions=(20.0, 10.0, 10.0),
                nutritional_info={"proteins": 8.0, "fats": 1.0, "carbs": 49.0},
                days_until_expiry=3
            ),
            PerishableProduct(
                barcode="4820007654322",
                name="Булочка",
                price=12.0,
                category="Випічка",
                dimensions=(10.0, 10.0, 10.0),
                nutritional_info={"proteins": 6.0, "fats": 3.0, "carbs": 40.0},
                days_until_expiry=2
            )
        ],
        "Напої": [
            Product(
                barcode="4820006767671",
                name="Pepsi",
                price=50.0,
                category="Напої",
                dimensions=(20.0, 10.0, 10.0),
                nutritional_info={"proteins": 0.0, "fats": 0.0, "carbs": 11.0}
            ),
            Product(
                barcode="4820006767672",
                name="Вишневий сік",
                price=100.0,
                category="Напої",
                dimensions=(20.0, 10.0, 10.0),
                nutritional_info={"proteins": 0.5, "fats": 0.0, "carbs": 12.0}
            )
        ]
    }

    inventory = Inventory()
    for category_products in catalog.values():
        for product in category_products:
            inventory.add_product_stock(product, quantity=50)

    print("-" * 40)

    customer_name = input("Введіть ім'я покупця: ") or "Олексій"
    is_vip = input("Це VIP-покупець із кешбеком? (так/ні): ").strip().lower() == "так"

    if is_vip:
        customer = VIPCustomer(
            customer_id=1,
            name=customer_name,
            budget=500.0,
            shopping_list=[],
            favorite_categories={"Фрукти", "Випічка"},
            cashback_percent=5.0
        )
    else:
        customer = Customer(
            customer_id=1,
            name=customer_name,
            budget=500.0,
            shopping_list=[],
            favorite_categories={"Фрукти", "Випічка"}
        )

    cart = ShoppingCart(capacity=20)
    print(f"\nВітаємо! {customer.get_role_info()}")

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
                # Поліморфний виклик get_formatted_info()
                print(f"{j}. {prod.get_formatted_info()}")

            prod_choice = input("Оберіть номер товару для додавання в кошик (або 0 для повернення): ")

            if prod_choice.isdigit() and 1 <= int(prod_choice) <= len(products_in_cat):
                chosen_product = products_in_cat[int(prod_choice) - 1]

                if cart.add_item(chosen_product):
                    customer.shopping_list.append(chosen_product.name)
                    if chosen_product.category in customer.favorite_categories:
                        print(f"🌟 {customer.name} дуже радий(а) додати улюблений товар: {chosen_product.name}")
            elif prod_choice != "0":
                print("⚠️ Невірний вибір товару!")
        else:
            print("⚠️ Невідома категорія, спробуйте ще раз.")

    customer.cart = cart.items

    if not cart.items:
        print("\nКошик порожній. Покупець пішов додому без покупок.")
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

    cashier = Cashier(
        cashier_id=101,
        name="Марія",
        scan_speed=15.0,
        shift_hours=(8, 20)
    )
    register = CashRegister(register_id=1, cashier=cashier)

    simulation = SupermarketSimulation(name="Сільпо", working_hours=(8, 22))
    simulation.add_register(register)

    # Демонстрація поліморфізму для різних підкласів Person
    print("\n--- 👥 Учасники на касі  ---")
    for person in [cashier, customer]:
        print(person.get_role_info())

    register.add_to_queue(customer)

    print("\n--- Запуск кроку симуляції ---")
    simulation.run_simulation_step(current_hour=10)

    discount_system.add_loyalty_points(customer.person_id, discounted_total)
    simulation.print_summary()


if __name__ == "__main__":
    run_simulation()
