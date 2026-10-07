class Inventory:
    """Клас для обліку товарів на складі супермаркету."""

    def __init__(self):
        self.stock = {}  # Dict: {barcode: {'product': Product, 'quantity': int}}
        self.low_stock_alerts = set()  
        self.min_threshold = 5

    def add_product_stock(self, product, quantity: int) -> None:
        """Додає товар на склад або поповнює його кількість."""
        barcode = getattr(product, 'barcode', '0000')
        if barcode in self.stock:  
            self.stock[barcode]['quantity'] += quantity
        else:
            self.stock[barcode] = {'product': product, 'quantity': quantity}
        
       
        if self.stock[barcode]['quantity'] >= self.min_threshold and barcode in self.low_stock_alerts:
            self.low_stock_alerts.remove(barcode)

        print(f"📦 Склад: додано {quantity} шт. товару '{getattr(product, 'name', 'Товар')}'")

    def check_and_update_alerts() -> set:
        """Перевіряє за залишки товарів і наповнює set сповіщень."""
       
        for barcode, data in self.stock.items():
            if data['quantity'] < self.min_threshold:  
                self.low_stock_alerts.add(barcode)
        return self.low_stock_alerts


if __name__ == "__main__":
    inv = Inventory()
    print("Облік складу ініціалізовано. Порогове значення:", inv.min_threshold)
