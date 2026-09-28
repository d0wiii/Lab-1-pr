class Customer:
    """Клас, що описує покупця."""

    def __init__(self, customer_id: int, name: str, budget: float, 
                 shopping_list: list[str], favorite_categories: set[str]):
        # 6 властивостей
        self.customer_id = customer_id
        self.name = name
        self.budget = budget
        self.shopping_list = shopping_list  # Список бажаних товарів — Структура даних: List
        self.favorite_categories = favorite_categories  # Улюблені категорії — Структура даних: Set
        self.cart = []  # Товари в кошику — Структура даних: List

    def add_to_cart(self, product: Product) -> None:
        """Метод 1: Додає товар у кошик."""
        self.cart.append(product)
        
        # Перевірка (if) чи товар з улюбленої категорії (set)
        if product.category in self.favorite_categories:
            print(f"🌟 {self.name} дуже радий(а) додати улюблений товар: {product.name}")
        else:
            print(f"🛒 {self.name} додав(ла) у кошик: {product.name}")

    def remove_from_cart(self, product_name: str) -> bool:
        """Метод 2: Видаляє товар з кошика за назвою."""
        # Цикл (for) для пошуку товару у кошику
        for product in self.cart:
            if product.name == product_name:  # Умова (if)
                self.cart.remove(product)
                print(f"❌ {self.name} прибрав(ла) з кошика: {product_name}")
                return True
        print(f"⚠️ Товар '{product_name}' не знайдено в кошику.")
        return False

    def get_cart_total(self) -> float:
        """Метод 3: Підраховує загальну вартість товарів у кошику."""
        total = 0.0
        # Цикл (for) по списку (list)
        for product in self.cart:
            total += product.price
        return total

    def pay(self, amount: float) -> bool:
        """Метод 4: Здійснює оплату."""
        if self.budget >= amount:  # Умова (if)
            self.budget -= amount
            print(f"💳 {self.name} успішно сплатив(ла) {amount:.2f} грн. Залишок: {self.budget:.2f} грн")
            return True
        else:
            print(f"⛔ У {self.name} недостатньо коштів! Потрібно: {amount:.2f} грн, є: {self.budget:.2f} грн")
            return False

    def __repr__(self) -> str:
        return f"Customer(id={self.customer_id}, name='{self.name}', budget={self.budget})"

if __name__ == "__main__":
    # Усі ці рядки повинні мати відступ 4 пробіли!
    test_customer = Customer(
        customer_id=1, 
        name="Олексій", 
        budget=500.0, 
        shopping_list=["Молоко", "Хліб"], 
        favorite_categories={"Молочні продукти", "Випічка"}
    )
    
    print("Створено покупця:", test_customer)
    print("Список покупок:", test_customer.shopping_list)
    print("Улюблені категорії:", test_customer.favorite_categories)