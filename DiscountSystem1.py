import logging
from interfaces import IOutputHandler

logger = logging.getLogger("SupermarketLogger")


class DiscountSystem:
    """Клас для керування програмою лояльності та акціями."""

    def __init__(self, output: IOutputHandler):
        self.__promo_codes = {"SUMMER2026": 10.0, "WELCOME": 5.0}
        self.promotional_categories = {"Молочні продукти", "Фрукти"}
        self.__loyalty_points = {}
        self._output = output

    @property
    def promo_codes(self) -> dict[str, float]:
        return self.__promo_codes.copy()

    def get_customer_points(self, customer_id: int) -> int:
        return self.__loyalty_points.get(customer_id, 0)

    def apply_promo_code(self, code: str, current_total: float) -> float:
        if code in self.__promo_codes:
            discount_percent = self.__promo_codes[code]
            discount = current_total * (discount_percent / 100)
            self._output.write(f"🎉 Застосовано промокод '{code}' (-{discount_percent}%)")
            logger.info(f"Застосовано промокод {code}")
            return current_total - discount

        self._output.write("⚠️ Промокод недійсний!")
        logger.warning(f"Введено недійсний промокод: {code}")
        return current_total

    def add_loyalty_points(self, customer_id: int, total_spent: float) -> int:
        points = int(total_spent // 10)
        self.__loyalty_points[customer_id] = self.__loyalty_points.get(customer_id, 0) + points
        self._output.write(f"⭐️ Нараховано {points} бонусів для покупця ID:{customer_id}. Всього: {self.__loyalty_points[customer_id]}")
        return self.__loyalty_points[customer_id]
