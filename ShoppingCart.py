class ShoppingCart:
    """Клас, що відповідає за кошик або візок у супермаркеті."""

    def __init__(self, capacity: int = 20):
        self.capacity = capacity
        self.items = []  
        self.item_counts = {}  
        self.is_full = False

    def add_item(self, product) -> bool:
        """Додає товар у кошик."""
        if len(self.items) >= self.capacity: 
            self.is_full = True
            print("⚠️ Кошик переповнений!")
            return False

        self.items.append(product)
        product_name = getattr(product, 'name', 'Товар')
        

        if product_name in self.item_counts:
            self.item_counts[product_name] += 1
        else:
            self.item_counts[product_name] = 1

        print(f"🛒 Додано в кошик: {product_name}")
        return True

    def calculate_total(self) -> float:
        """Обчислює загальну вартість товарів у кошику."""
        total = 0.0
        for item in self.items:
            total += getattr(item, 'price', 0.0)
        return total

    def clear(self) -> None:
        """Очищає кошик."""
        self.items.clear()
        self.item_counts.clear()
        self.is_full = False
        print("🗑 Кошик очищено.")


if __name__ == "__main__":
    cart = ShoppingCart(capacity=5)
    print("Кошик створено з місткістю:", cart.capacity)
