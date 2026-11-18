class SupermarketSimulation:
    """Головний клас, який запускає симуляцію роботи супермаркету."""

    def __init__(self, name: str, working_hours: tuple[int, int]):
        self.name = name
        self._working_hours = working_hours
        self.__customers_processed = 0
        self.__registers = []
        self.__total_revenue = 0.0

    def add_register(self, register) -> None:
        self.__registers.append(register)

    def run_simulation_step(self, current_hour: int) -> None:
        open_hour, close_hour = self._working_hours

        if not (open_hour <= current_hour < close_hour):
            print(f"🌙 Супермаркет '{self.name}' зачинено (поточна година: {current_hour}:00).")
            return

        print(f"⏰ Симуляція: {current_hour}:00 — Супермаркет працює!")

        for reg in self.__registers:
            if hasattr(reg, 'process_checkout'):
                receipt = reg.process_checkout()
                if receipt:
                    self.__customers_processed += 1
                    self.__total_revenue += receipt.get('total', 0.0)

    def print_summary(self) -> None:
        print("\n--- 📊 ЗВІТ СИМУЛЯЦІЇ ---")
        print(f"Магазин: {self.name}")
        print(f"Обслуговувано покупців: {self.__customers_processed}")
        print(f"Загальний виторг: {self.__total_revenue:.2f} грн")
