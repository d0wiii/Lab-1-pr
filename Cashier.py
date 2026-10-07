class Cashier:
    """Клас, що описує працівника каси."""

    def __init__(self, cashier_id: int, name: str, scan_speed: float, shift_hours: tuple[int, int]):
        # 5 властивостей
        self.cashier_id = cashier_id
        self.name = name
        self.scan_speed = scan_speed  # товарів за хвилину
        self.shift_hours = shift_hours  # Tuple: (година_початку, година_кінця)
        self.served_customers_count = 0

    def is_on_shift(self, current_hour: int) -> bool:
        """Перевіряє, чи працює касир у поточну годину."""
        start, end = self.shift_hours
        if start <= current_hour < end:  # conditional (if)
            return True
        return False

    def calculate_scan_time(self, item_count: int) -> float:
        """Розраховує час обслуговування (в хвилинах)."""
        if self.scan_speed <= 0:
            return 0.0
        return item_count / self.scan_speed

    def register_served_customer() -> None:
        """Фіксує обслуговування покупця."""
        self.served_customers_count += 1
        print(f"👤 Касир {self.name} обслугував(ла) покупця. Всього: {self.served_customers_count}")


if __name__ == "__main__":
    cashier = Cashier(cashier_id=101, name="Марія", scan_speed=15.0, shift_hours=(8, 16))
    print(f"Касир {cashier.name} працює о 10:00? {cashier.is_on_shift(10)}")
