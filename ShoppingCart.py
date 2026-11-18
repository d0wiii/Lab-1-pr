import logging
from interfaces import IOutputHandler

logger = logging.getLogger("SupermarketLogger")


class ShoppingCart:
    """Клас, що відповідає за кошик у супермаркеті."""

    def __init__(self, output: IOutputHandler, capacity: int = 20):
        self._capacity = capacity
        self.__items = []
        self.__item_counts = {}
        self._is_full = False
        self._output = output  # Dependency Injection

    @property
    def items(self) -> list:
        return self.__items

    def add_item(self, product) -> bool:
        if len(self.__items) >= self._capacity:
            self._is_full = True
            self._output.write("⚠️ Кошик переповнений!")
            logger.warning("Спроба додати товар у переповнений кошик")
            return False

        self.__items.append(product)
        product_name = getattr(product, 'name', 'Товар')
        self.__item_counts[product_name] = self.__item_counts.get(product_name, 0) + 1
        self._output.write(f"🛒 Додано в кошик: {product_name}")
        return True

    def calculate_total(self) -> float:
        return sum(getattr(item, 'price', 0.0) for item in self.__items)

    def clear(self) -> None:
        self.__items.clear()
        self.__item_counts.clear()
        self._is_full = False
        self._output.write("🗑 Кошик очищено.")
