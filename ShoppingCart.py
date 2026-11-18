class ShoppingCart:
    """Клас, що відповідає за кошик або візок у супермаркеті."""

    def __init__(self, capacity: int = 20):
        self._capacity = capacity
        self.__items = []
        self.__item_counts = {}
        self._is_full = False

    @property
    def items(self) -> list:
        return self.__items

    def add_item(self, product) -> bool:
        if len(self.__items) >= self._capacity:
            self._is_full = True
            print("⚠️ Кошик переповнений!")
            return False

        self.__items.append(product)
        product_name = getattr(product, 'name', 'Товар')
        self.__item_counts[product_name] = self.__item_counts.get(product_name, 0) + 1
        print(f"🛒 Додано в кошик: {product_name}")
        return True

    def calculate_total(self) -> float:
        return sum(getattr(item, 'price', 0.0) for item in self.__items)

    def clear(self) -> None:
        self.__items.clear()
        self.__item_counts.clear()
        self._is_full = False
        print("🗑 Кошик очищено.")
