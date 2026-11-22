import unittest
from output_handlers import MemoryOutputHandler
from product import Product, PerishableProduct
from customer import Customer, VIPCustomer
from Cashier import Cashier
from CashRegister import CashRegister
from ShoppingCart import ShoppingCart
from DiscountSystem1 import DiscountSystem


class TestSupermarketOOP(unittest.TestCase):

    def setUp(self):
        """Виконується перед кожним тестом: створюємо ізольований вивід у пам'ять."""
        self.mock_output = MemoryOutputHandler()
        self.apple = PerishableProduct(
            "111", "Яблуко", 20.0, "Фрукти", (5, 5, 5), {"carbs": 14.0}, days_until_expiry=10
        )
        self.pepsi = Product(
            "222", "Pepsi", 50.0, "Напої", (10, 20, 10), {"carbs": 11.0}
        )

    def test_product_encapsulation_negative_price(self):
        """Перевірка інкапсуляції: заборона від'ємної ціни товару."""
        with self.assertRaises(ValueError):
            self.apple.price = -15.0

    def test_product_discount(self):
        """Перевірка розрахунку знижки на товар."""
        self.pepsi.apply_discount(10.0, output=self.mock_output)
        self.assertEqual(self.pepsi.price, 45.0)
        self.assertTrue(any("45.00 грн" in msg for msg in self.mock_output.messages))

    def test_regular_customer_payment_success(self):
        """Перевірка успішної оплати звичайним покупцем."""
        customer = Customer(1, "Іван", 100.0, [], {"Фрукти"}, output=self.mock_output)
        result = customer.pay(40.0)
        self.assertTrue(result)
        self.assertEqual(customer.budget, 60.0)

    def test_regular_customer_insufficient_funds(self):
        """Перевірка відмови в оплаті при нестачі коштів."""
        customer = Customer(1, "Іван", 30.0, [], {"Фрукти"}, output=self.mock_output)
        result = customer.pay(50.0)
        self.assertFalse(result)
        self.assertEqual(customer.budget, 30.0)

    def test_vip_customer_polymorphism_cashback(self):
        """Перевірка поліморфізму: VIP-покупець отримує 5% кешбеку після оплати."""
        vip = VIPCustomer(2, "Олена", 200.0, [], {"Фрукти"}, output=self.mock_output, cashback_percent=5.0)
        result = vip.pay(100.0)
        self.assertTrue(result)
        # 200 - 100 + 5 (кешбек) = 105.0
        self.assertEqual(vip.budget, 105.0)

    def test_cash_register_checkout_with_di(self):
        """Перевірка роботи каси, черги та підрахунку обслуговуваних клієнтів касиром."""
        cashier = Cashier(101, "Марія", 15.0, (8, 20), output=self.mock_output)
        register = CashRegister(1, output=self.mock_output, cashier=cashier)
        customer = Customer(1, "Тарас", 150.0, [], set(), output=self.mock_output)
        customer.cart = [self.apple, self.pepsi]  # 20 + 50 = 70 грн

        register.add_to_queue(customer)
        receipt = register.process_checkout()

        self.assertEqual(receipt["total"], 70.0)
        self.assertEqual(register.total_money, 70.0)
        self.assertEqual(cashier.served_customers_count, 1)

    def test_shopping_cart_capacity(self):
        """Перевірка обмеження місткості кошика."""
        cart = ShoppingCart(output=self.mock_output, capacity=1)
        self.assertTrue(cart.add_item(self.apple))
        self.assertFalse(cart.add_item(self.pepsi))
        self.assertEqual(len(cart.items), 1)

    def test_discount_system_promo_code(self):
        """Перевірка застосування промокоду."""
        ds = DiscountSystem(output=self.mock_output)
        new_total = ds.apply_promo_code("SUMMER2026", 200.0)
        self.assertEqual(new_total, 180.0)
    def test_customer_storage_remembers_vip(self):
        """Перевірка збереження та розпізнавання VIP-статусу покупця."""
        from output_handlers import MemoryCustomerStorage
        storage = MemoryCustomerStorage()

        # Спочатку покупця немає в базі
        self.assertIsNone(storage.get_customer_data("Влад"))

        # Зберігаємо як VIP
        storage.save_customer_data("Влад", is_vip=True, budget=500.0)

        # Повторний вхід (навіть у нижньому регістрі)
        profile = storage.get_customer_data("влад")
        self.assertIsNotNone(profile)
        self.assertTrue(profile["is_vip"])
        self.assertEqual(profile["budget"], 500.0)

if __name__ == "__main__":
    unittest.main(verbosity=2)
