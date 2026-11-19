import logging
from Person import Person
from interfaces import IOutputHandler

logger = logging.getLogger("SupermarketLogger")


class Cashier(Person):
    """Клас, що описує працівника каси."""

    def __init__(self, cashier_id: int, name: str, scan_speed: float,
                 shift_hours: tuple[int, int], output: IOutputHandler):
        super().__init__(person_id=cashier_id, name=name)
        if scan_speed <= 0:
            raise ValueError("Швидкість сканування має бути більшою за 0!")
        self.__scan_speed = scan_speed
        self._shift_hours = shift_hours
        self.__served_customers_count = 0
        self._output = output  # Dependency Injection

    @property
    def scan_speed(self) -> float:
        return self.__scan_speed

    @property
    def served_customers_count(self) -> int:
        return self.__served_customers_count

    def is_on_shift(self, current_hour: int) -> bool:
        start, end = self._shift_hours
        return start <= current_hour < end

    def calculate_scan_time(self, item_count: int) -> float:
        return item_count / self.__scan_speed

    def register_served_customer(self) -> None:
        self.__served_customers_count += 1
        msg = f"👤 Касир {self.name} обслугував(ла) покупця. Всього: {self.__served_customers_count}"
        self._output.write(msg)
        logger.info(f"Касир ID={self.person_id} ({self.name}) обслугував покупця #{self.__served_customers_count}")

    def get_role_info(self) -> str:
        return f"Касир {self.name} (ID: {self.person_id}) | Швидкість: {self.__scan_speed} тов/хв | Обслуговано: {self.__served_customers_count}"
