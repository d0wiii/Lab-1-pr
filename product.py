class Product:
    """Клас, що описує товар у супермаркеті."""

    def __init__(self, barcode: str, name: str, price: float, category: str,
                 dimensions: tuple[float, float, float], nutritional_info: dict[str, float]):
        self._barcode = barcode
        self.name = name
        self.__price = price  # приватна ціна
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

    def apply_discount(self, percent: float) -> float:
        """Застосовує знижку до ціни товару."""
        if 0 < percent <= 100:
            discount_amount = self.__price * (percent / 100)
            self.__price -= discount_amount
            print(f"🏷️ На товар '{self.name}' застосовано знижку {percent}%. Нова ціна: {self.__price:.2f} грн")
        else:
            print("⚠️ Некоректний відсоток знижки!")
        return self.__price

    def get_total_nutrients(self) -> float:
        return sum(
            amount for nutrient, amount in self.nutritional_info.items()
            if nutrient.lower() in ["proteins", "fats", "carbs"]
        )

    def get_formatted_info(self) -> str:
        """Повертає відформатовану інформацію про товар."""
        w, h, d = self.dimensions
        return f"[{self._barcode}] {self.name} ({self.category}) — {self.__price:.2f} грн | Розміри: {w}x{h}x{d} см"

    def __repr__(self) -> str:
        return f"Product(name='{self.name}', price={self.__price})"


class PerishableProduct(Product):
    """Товар, що швидко псується (наслідування від Product + поліморфізм)."""

    def __init__(self, barcode: str, name: str, price: float, category: str,
                 dimensions: tuple[float, float, float], nutritional_info: dict[str, float],
                 days_until_expiry: int):
        super().__init__(barcode, name, price, category, dimensions, nutritional_info)
        self.days_until_expiry = days_until_expiry

    
    def get_formatted_info(self) -> str:
        base_info = super().get_formatted_info()
        return f"{base_info} | ⏳ Термін придатності: {self.days_until_expiry} дн."
