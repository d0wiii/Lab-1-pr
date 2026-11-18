class DiscountSystem:
    """Клас для керування програмою лояльності та акціями."""

    def __init__(self):
        self.__promo_codes = {"SUMMER2026": 10.0, "WELCOME": 5.0}  # приватний словник промокодів
        self.promotional_categories = {"Молочні продукти", "Фрукти"}
        self.__loyalty_points = {}

    @property
    def promo_codes(self) -> dict[str, float]:
        return self.__promo_codes.copy()  # повертаємо копію, щоб ззовні не змінили напряму

    def get_customer_points(self, customer_id: int) -> int:
        return self.__loyalty_points.get(customer_id, 0)

    def apply_promo_code(self, code: str, current_total: float) -> float:
        if code in self.__promo_codes:
            discount_percent = self.__promo_codes[code]
            discount = current_total * (discount_percent / 100)
            print(f"🎉 Застосовано промокод '{code}' (-{discount_percent}%)")
            return current_total - discount

        print("⚠️ Промокод недійсний!")
        return current_total

    def add_loyalty_points(self, customer_id: int, total_spent: float) -> int:
        points = int(total_spent // 10)
        self.__loyalty_points[customer_id] = self.__loyalty_points.get(customer_id, 0) + points
        print(f"⭐️ Нараховано {points} бонусів для покупця ID:{customer_id}. Всього бонусів: {self.__loyalty_points[customer_id]}")
        return self.__loyalty_points[customer_id]
