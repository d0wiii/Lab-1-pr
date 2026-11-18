from Person import Person
from product import Product


class Customer(Person):
    """Клас, що описує звичайного покупця."""

    def __init__(self, customer_id: int, name: str, budget: float,
                 shopping_list: list[str], favorite_categories: set[str]):
        super().__init__(person_id=customer_id, name=name)
        self.__budget = budget  
        self.shopping_list = shopping_list
        self.favorite_categories = favorite_categories
        self.cart = []

    @property
    def budget(self) -> float:
        return self.__budget

    def add_funds(self, amount: float) -> None:
        """Безпечне поповнення бюджету (інкапсуляція)."""
        if amount > 0:
            self.__budget += amount
            print(f"💵 {self.name} поповнив(ла) бюджет на {amount:.2f} грн. Поточний баланс: {self.__budget:.2f} грн")

    def add_to_cart(self, product: Product) -> None:
        self.cart.append(product)
        if product.category in self.favorite_categories:
            print(f"🌟 {self.name} дуже радий(а) додати улюблений товар: {product.name}")
        else:
            print(f"🛒 {self.name} додав(ла) у кошик: {product.name}")

    def remove_from_cart(self, product_name: str) -> bool:
        for product in self.cart:
            if product.name == product_name:
                self.cart.remove(product)
                print(f"❌ {self.name} прибрав(ла) з кошика: {product_name}")
                return True
        print(f"⚠️ Товар '{product_name}' не знайдено в кошику.")
        return False

    def get_cart_total(self) -> float:
        return sum(product.price for product in self.cart)

    def pay(self, amount: float) -> bool:
        """Здійснює оплату з перевіркою балансу."""
        if self.__budget >= amount:
            self.__budget -= amount
            print(f"💳 {self.name} успішно сплатив(ла) {amount:.2f} грн. Залишок: {self.__budget:.2f} грн")
            return True
        else:
            print(f"⛔ У {self.name} недостатньо коштів! Потрібно: {amount:.2f} грн, є: {self.__budget:.2f} грн")
            return False

   
    def get_role_info(self) -> str:
        return f"Покупець {self.name} (ID: {self.person_id}) | Бюджет: {self.__budget:.2f} грн"

    def __repr__(self) -> str:
        return f"Customer(id={self.person_id}, name='{self.name}', budget={self.__budget})"


class VIPCustomer(Customer):
    """Клас VIP-покупця з кешбеком (наслідування від Customer + поліморфізм оплати)."""

    def __init__(self, customer_id: int, name: str, budget: float,
                 shopping_list: list[str], favorite_categories: set[str], cashback_percent: float = 5.0):
        super().__init__(customer_id, name, budget, shopping_list, favorite_categories)
        self.__cashback_percent = cashback_percent

   
    def pay(self, amount: float) -> bool:
        success = super().pay(amount)
        if success:
            cashback = amount * (self.__cashback_percent / 100)
            self.add_funds(cashback)
            print(f"👑 VIP-бонус: повернено {cashback:.2f} грн ({self.__cashback_percent}% кешбеку)!")
        return success

    def get_role_info(self) -> str:
        return f"👑 VIP-Покупець {self.name} (ID: {self.person_id}) | Бюджет: {self.budget:.2f} грн | Кешбек: {self.__cashback_percent}%"
