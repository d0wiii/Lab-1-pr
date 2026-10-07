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

    
    apple = Product(name="Яблуко", price=15.0)
    bread = Product(name="Хліб", price=25.0)

    
    customer = Customer(name="Олексій", money=500)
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