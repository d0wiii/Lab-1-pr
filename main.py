from customer import Customer
from product import Product
from ShoppingCart import ShoppingCart
from Cashier import Cashier
from DiscountSystem1 import DiscountSystem
from SupermarketSimulation import SupermarketSimulation
from CashRegister import CashRegister
from Inventory import Inventory 


def run_simulation():
    print("=== ЗАПУСК СИМУЛЯЦІЇ СУПЕРМАРКЕТУ ===\n")

    apple = Product(
        name="Яблуко",
        price=15.0,
        barcode="123456",
        category="Фрукти",
        dimensions="10x10x10",
        nutritional_info="52 ккал"
    )

    bread = Product(
        name="Хліб",
        price=25.0,
        barcode="654321",
        category="Випічка",
        dimensions="20x10x10",
        nutritional_info="250 ккал"
    )

    customer = Customer(
        customer_id=1,
        name="Олексій",
        budget=500,
        shopping_list=["Яблуко", "Хліб"],
        favorite_categories=["Фрукти", "Випічка"]
    )
    cart = ShoppingCart()

    
    cart.add_product(apple)
    cart.add_product(bread)

    discount = DiscountSystem()
    total_price = discount.apply_discount(cart.get_total_price())

    
    cashier = Cashier(cashier_id=101, name="Марія")
    cashier.process_payment(customer, total_price)

    print("\n=== СИМУЛЯЦІЮ УСПІШНО ЗАВЕРШЕНО ===")


if __name__ == "__main__":
    run_simulation()