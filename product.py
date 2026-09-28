class Product:
    """Клас, що описує товар у супермаркеті."""

    def __init__(self, barcode: str, name: str, price: float, category: str, 
                 dimensions: tuple[float, float, float], nutritional_info: dict[str, float]):
        # 6 властивостей
        self.barcode = barcode
        self.name = name
        self.price = price
        self.category = category
        self.dimensions = dimensions  
        self.nutritional_info = nutritional_info  

    def apply_discount(self, percent: float) -> float:
        """Метод 1: Застосовує знижку до ціни товару."""
        if 0 < percent <= 100:  # Умова (if)
            discount_amount = self.price * (percent / 100)
            self.price -= discount_amount
            print(f"🏷️ На товар '{self.name}' застосовано знижку {percent}%. Нова ціна: {self.price:.2f} грн")
        else:
            print("⚠️ Некоректний відсоток знижки!")
        return self.price

    def get_total_nutrients(self) -> float:
        """Метод 2: Підраховує загальну масу поживних речовин."""
        total = 0.0
        for nutrient, amount in self.nutritional_info.items():
            if nutrient.lower() in ["proteins", "fats", "carbs"]:  # Умова (if)
                total += amount
        return total

    def get_formatted_info(self) -> str:
        """Метод 3: Повертає відформатовану інформацію про товар."""
        w, h, d = self.dimensions
        return f"[{self.barcode}] {self.name} ({self.category}) — {self.price:.2f} грн | Розміри: {w}x{h}x{d} см"

    def __repr__(self) -> str:
        return f"Product(name='{self.name}', price={self.price})"


# test class
if __name__ == "__main__":
    test_product = Product(
        barcode="4820001234567",
        name="Молоко 2.5%",
        price=45.0,
        category="Молочні продукти",
        dimensions=(7.0, 20.0, 7.0),  # Tuple
        nutritional_info={"proteins": 2.8, "fats": 2.5, "carbs": 4.7}  # Dict
    )

    print(test_product.get_formatted_info())
    print("Загальна кількість поживних речовин:", test_product.get_total_nutrients(), "г")
    
    test_product.apply_discount(10)