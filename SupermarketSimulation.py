class SupermarketSimulation:
    """Головний клас, який запускає симуляцію роботи супермаркету."""

    def __init__(self, name: str, working_hours: tuple[int, int]):
        # 5 властивостей
        self.name = name
        self.working_hours = working_hours  # Tuple: (година_відкриття, година_закриття)
        self.customers_processed = 0
        self.registers = []  # List кас
        self.total_revenue = 0.0

    def add_register(self, register) -> None:
        """Додає нову касу в систему."""
        self.registers.append(register)

    def run_simulation_step(self, current_hour: int) -> None:
        """Проводить один крок (годину) симуляції."""
        open_hour, close_hour = self.working_hours
        
        if not (open_hour <= current_hour < close_hour):  # conditional (if)
            print(f"🌙 Супермаркет '{self.name}' зачинено (поточна година: {current_hour}:00).")
            return

        print(f"⏰ Симуляція: {current_hour}:00 — Супермаркет працює!")

        # Цикл (for) по касах
        for reg in self.registers:
            if hasattr(reg, 'process_checkout'):
                receipt = reg.process_checkout()
                if receipt:  # conditional (if)
                    self.customers_processed += 1
                    self.total_revenue += receipt.get('total', 0.0)

    def print_summary(self) -> None:
        """Виводить підсумковий звіт за день."""
        print("\n--- 📊 ЗВІТ СИМУЛЯЦІЇ ---")
        print(f"Магазин: {self.name}")
        print(f"Обслуговувано покупців: {self.customers_processed}")
        print(f"Загальний виторг: {self.total_revenue:.2f} грн")


if __name__ == "__main__":
    sim = SupermarketSimulation("Сільпо", (8, 22))
    sim.run_simulation_step(10)
    sim.print_summary()

