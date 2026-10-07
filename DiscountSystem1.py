class DiscountSystem:
    """Клас для керування програмою лояльності та акціями."""

    def __init__(self):
        # 3 властивості
        self.promo_codes = {"SUMMER2026": 10.0, "WELCOME": 5.0}  # Dict
        self.promotional_categories = {"Молочні продукти", "Фрукти"}  # Set
        self.loyalty_points = {}  # Dict: {customer_id: points}

    def apply_promo_code(self, code: str, current_total: float) -> float:
        """Застосовує промокод до суми чеку."""
        if code in self.promo_codes:  # conditional (if)
            discount_percent = self.promo_codes[code]
            discount = current_total * (discount_percent / 100)
            print(f"🎉 Застосовано промокод '{code}' (-{discount_percent}%)")
            return current_total - discount
        
        print("⚠️ Промокод недійсний!")
        return current_total

    def add_loyalty_points(self, customer_id: int, total_spent: float) -> int:
        """Нараховує бонуси за покупку (1 бонус за кожні 10 грн)."""
        points = int(total_spent // 10)
        if customer_id in self.loyalty_points:  # conditional (if)
            self.loyalty_points[customer_id] += points
        else:
            self.loyalty_points[customer_id] = points
            
        print(f"⭐️ Нараховано {points} бонусів для покупця ID:{customer_id}")
        return self.loyalty_points[customer_id]


if __name__ == "__main__":
    ds = DiscountSystem()
    print("Доступні промокоди:", list(ds.promo_codes.keys()))
