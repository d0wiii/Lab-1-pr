import logging
from Person import Person
from product import Product
from interfaces import IOutputHandler, IPayable

logger = logging.getLogger("SupermarketLogger")


class Customer(Person, IPayable):
    """Клас, що описує звичайного покупця."""

    def __init__(self, customer_id: int, name: str, budget: float,
                 shopping_list: list[str], favorite_categories: set[str],
                 output: IOutputHandler):
        super().__init__(person_id=customer_id, name=name)
        self.__budget = budget
        self.shopping_list = shopping_list
        self.favorite_categories = favorite_categories
        self.cart = []
        self._output = output  # Dependency Injection

    @property
    def budget(self) -> float:
        return self.__budget

    def add_funds(self, amount: float) -> None:
        if amount > 0:
            self.__budget += amount
            msg = f"💵 {self.name} поповнив(ла) бюджет на {amount:.2f} грн. Поточний баланс: {self.__budget:.2f} грн"
            self._output.write(msg)
            logger.info(f"Поповнення балансу {self.name} на {amount:.2f} грн")

    def add_to_cart(self, product: Product) -> None:
        self.cart.append(product)
        if product.category in self.favorite_categories:
            self._output.write(f"🌟 {self.name} дуже радий(а) додати улюблений товар: {product.name}")
        else:
            self._output.write(f"🛒 {self.name} додав(ла) у кошик: {product.name}")

    def remove_from_cart(self, product_name: str) -> bool:
        for product in self.cart:
            if product.name == product_name:
                self.cart.remove(product)
                self._output.write(f"❌ {self.name} прибрав(ла) з кошика: {product_name}")
                return True
        self._output.write(f"⚠️ Товар '{product_name}' не знайдено в кошику.")
        return False

    def get_cart_total(self) -> float:
        return sum(product.price for product in self.cart)

    def pay(self, amount: float) -> bool:
        if self.__budget >= amount:
            self.__budget -= amount
            self._output.write(f"💳 {self.name} успішно сплатив(ла) {amount:.2f} грн. Залишок: {self.__budget:.2f} грн")
            logger.info(f"Успішна оплата від {self.name}: {amount:.2f} грн")
            return True
        else:
            self._output.write(f"⛔ У {self.name} недостатньо коштів! Потрібно: {amount:.2f} грн, є: {self.__budget:.2f} грн")
            logger.warning(f"Відмова в оплаті для {self.name}: потрібно {amount:.2f}, є {self.__budget:.2f}")
            return False

    def get_role_info(self) -> str:
        return f"Покупець {self.name} (ID: {self.person_id}) | Бюджет: {self.__budget:.2f} грн"


class VIPCustomer(Customer):
    """Клас VIP-покупця з кешбеком."""

    def __init__(self, customer_id: int, name: str, budget: float,
                 shopping_list: list[str], favorite_categories: set[str],
                 output: IOutputHandler, cashback_percent: float = 5.0):
        super().__init__(customer_id, name, budget, shopping_list, favorite_categories, output)
        self.__cashback_percent = cashback_percent

    def pay(self, amount: float) -> bool:
        success = super().pay(amount)
        if success:
            cashback = amount * (self.__cashback_percent / 100)
            self.add_funds(cashback)
            self._output.write(f"👑 VIP-бонус: повернено {cashback:.2f} грн ({self.__cashback_percent}% кешбеку)!")
            logger.info(f"Нараховано VIP-кешбек {cashback:.2f} грн для {self.name}")
        return success

    def get_role_info(self) -> str:
        return f"👑 VIP-Покупець {self.name} (ID: {self.person_id}) | Бюджет: {self.budget:.2f} грн | Кешбек: {self.__cashback_percent}%"
