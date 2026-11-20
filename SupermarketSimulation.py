import logging
from interfaces import IOutputHandler

logger = logging.getLogger("SupermarketLogger")


class SupermarketSimulation:
    """Головний клас, який запускає симуляцію роботи супермаркету."""

    def __init__(self, name: str, working_hours: tuple[int, int], output: IOutputHandler):
        self.name = name
        self._working_hours = working_hours
        self.__customers_processed = 0
        self.__registers = []
        self.__total_revenue = 0.0
        self._output = output  # Dependency Injection

    def add_register(self, register) -> None:
        self.__registers.append(register)

    def run_simulation_step(self, current_hour: int) -> None:
        open_hour, close_hour = self._working_hours

        if not (open_hour <= current_hour < close_hour):
            self._output.write(f"🌙 Супермаркет '{self.name}' зачинено (поточна година: {current_hour}:00).")
            logger.info(f"Спроба запуску симуляції в неробочий час: {current_hour}:00")
            return

        self._output.write(f"⏰ Симуляція: {current_hour}:00 — Супермаркет працює!")
        logger.info(f"Крок симуляції о {current_hour}:00")

        for reg in self.__registers:
            if hasattr(reg, 'process_checkout'):
                receipt = reg.process_checkout()
                if receipt:
                    self.__customers_processed += 1
                    self.__total_revenue += receipt.get('total', 0.0)

    def print_summary(self) -> None:
        self._output.write("\n--- 📊 ЗВІТ СИМУЛЯЦІЇ ---")
        self._output.write(f"Магазин: {self.name}")
        self._output.write(f"Обслуговувано покупців: {self.__customers_processed}")
        self._output.write(f"Загальний виторг: {self.__total_revenue:.2f} грн")
        logger.info(f"Підсумок симуляції: покупців={self.__customers_processed}, виторг={self.__total_revenue:.2f}")
        print("\n--- 📊 ЗВІТ СИМУЛЯЦІЇ ---")
        print(f"Магазин: {self.name}")
        print(f"Обслуговувано покупців: {self.__customers_processed}")
        print(f"Загальний виторг: {self.__total_revenue:.2f} грн")
