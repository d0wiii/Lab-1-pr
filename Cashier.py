from Person import Person


class Cashier(Person):
    """Клас, що описує працівника каси (успадковується від Person)."""

    def __init__(self, cashier_id: int, name: str, scan_speed: float, shift_hours: tuple[int, int]):
        super().__init__(person_id=cashier_id, name=name)  # виклик конструктора батька
        self.__scan_speed = scan_speed  # приватний атрибут (private)
        self._shift_hours = shift_hours
        self.__served_customers_count = 0

    @property
    def scan_speed(self) -> float:
        return self.__scan_speed

    @scan_speed.setter
    def scan_speed(self, value: float) -> None:
        if value <= 0:
            raise ValueError("Швидкість сканування має бути більшою за 0!")
        self.__scan_speed = value

    @property
    def served_customers_count(self) -> int:
        return self.__served_customers_count

    def is_on_shift(self, current_hour: int) -> bool:
        """Перевіряє, чи працює касир у поточну годину."""
        start, end = self._shift_hours
        return start <= current_hour < end

    def calculate_scan_time(self, item_count: int) -> float:
        """Розраховує час обслуговування (в хвилинах)."""
        return item_count / self.__scan_speed

    def register_served_customer(self) -> None:
        """Фіксує обслуговування покупця."""
        self.__served_customers_count += 1
        print(f"👤 Касир {self.name} обслугував(ла) покупця. Всього: {self.__served_customers_count}")

    # Поліморфізм: перевизначення методу батьківського класу
    def get_role_info(self) -> str:
        return f"Касир {self.name} (ID: {self.person_id}) | Швидкість: {self.__scan_speed} тов/хв | Обслуговано: {self.__served_customers_count}"
