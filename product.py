import logging
from interfaces import IOutputHandler

logger = logging.getLogger("SupermarketLogger")


class Product:
    """Клас, що описує товар у супермаркеті."""

    def __init__(self, barcode: str, name: str, price: float, category: str,
                 dimensions: tuple[float, float, float], nutritional_info: dict[str, float]):
        if price < 0:
            raise ValueError("Ціна товару не може бути від'ємною!")
        self._barcode = barcode
        self.name = name
        self.__price = price
        self.category = category
        self.dimensions = dimensions
        self.nutritional_info = nutritional_info

    @property
    def barcode(self) -> str:
        return self._barcode

    @property
    def price(self) -> float:
        return self.__price

    @price.setter
    def price(self, value: float) -> None:
        if value < 0:
            raise ValueError("Ціна товару не може бути від'ємною!")
        self.__price = value

    def apply_discount(self, percent: float, output: IOutputHandler | None = None) -> float:
        if 0 < percent <= 100:
            discount_amount = self.__price * (percent / 100)
            self.__price -= discount_amount
            msg = f"🏷️ На товар '{self.name}' застосовано знижку {percent}%. Нова ціна: {self.__price:.2f} грн"
            if output:
                output.write(msg)
            logger.info(f"Знижка {percent}% на {self.name}. Нова ціна: {self.__price:.2f}")
        else:
            logger.warning(f"Спроба застосувати некоректну знижку {percent}% на {self.name}")
        return self.__price

    def get_total_nutrients(self) -> float:
        return sum(
            amount for nutrient, amount in self.nutritional_info.items()
            if nutrient.lower() in ["proteins", "fats", "carbs"]
        )

    def get_formatted_info(self) -> str:
        w, h, d = self.dimensions
        return f"[{self._barcode}] {self.name} ({self.category}) — {self.__price:.2f} грн | Розміри: {w}x{h}x{d} см"


class PerishableProduct(Product):
    """Товар, що швидко псується."""

    def __init__(self, barcode: str, name: str, price: float, category: str,
                 dimensions: tuple[float, float, float], nutritional_info: dict[str, float],
                 days_until_expiry: int):
        super().__init__(barcode, name, price, category, dimensions, nutritional_info)
        self.days_until_expiry = days_until_expiry

    def get_formatted_info(self) -> str:
        base_info = super().get_formatted_info()
        return f"{base_info} | ⏳ Термін придатності: {self.days_until_expiry} дн."
