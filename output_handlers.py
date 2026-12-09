import json
import os
from interfaces import IOutputHandler, ICustomerStorage


class FileOutputHandler(IOutputHandler):
    """Реалізація виведення даних у текстовий файл."""

    def __init__(self, filename: str = "simulation_report.txt"):
        self._filename = filename
        with open(self._filename, "w", encoding="utf-8") as f:
            f.write("=== ЗВІТ РОБОТИ СУПЕРМАРКЕТУ ===\n\n")

    def write(self, message: str) -> None:
        with open(self._filename, "a", encoding="utf-8") as f:
            f.write(message + "\n")


class MemoryOutputHandler(IOutputHandler):
    """Реалізація для юніт-тестів (зберігає повідомлення у список)."""

    def __init__(self):
        self.messages: list[str] = []

    def write(self, message: str) -> None:
        self.messages.append(message)


class FileCustomerStorage(ICustomerStorage):
    """Зберігає та зчитує дані покупців (VIP-статус і баланс) у JSON-файлі."""

    def __init__(self, filename: str = "customers_db.json"):
        self._filename = filename

    def _load_all(self) -> dict:
        if not os.path.exists(self._filename):
            return {}
        try:
            with open(self._filename, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, OSError):
            return {}

    def get_customer_data(self, name: str) -> dict | None:
        db = self._load_all()
        return db.get(name.strip().lower())

    def save_customer_data(self, name: str, is_vip: bool, budget: float) -> None:
        db = self._load_all()
        db[name.strip().lower()] = {
            "name": name.strip(),
            "is_vip": is_vip,
            "budget": round(budget, 2)
        }
        with open(self._filename, "w", encoding="utf-8") as f:
            json.dump(db, f, ensure_ascii=False, indent=4)


class MemoryCustomerStorage(ICustomerStorage):
    """Сховище покупців у пам'яті для юніт-тестів (без створення файлів на диску)."""

    def __init__(self):
        self._db: dict = {}

    def get_customer_data(self, name: str) -> dict | None:
        return self._db.get(name.strip().lower())

    def save_customer_data(self, name: str, is_vip: bool, budget: float) -> None:
        self._db[name.strip().lower()] = {
            "name": name.strip(),
            "is_vip": is_vip,
            "budget": round(budget, 2)
        }
class WebOutputHandler(IOutputHandler):
    """Реалізація виведення повідомлень для веб-інтерфейсу (HTML)."""

    def __init__(self):
        self.logs: list[str] = []

    def write(self, message: str) -> None:
        self.logs.append(message)

    def clear(self) -> None:
        self.logs.clear()