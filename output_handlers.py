from interfaces import IOutputHandler


class FileOutputHandler(IOutputHandler):
    """Реалізація виведення даних у текстовий файл."""

    def __init__(self, filename: str = "simulation_report.txt"):
        self._filename = filename
        # Очищаємо файл при старті нової симуляції
        with open(self._filename, "w", encoding="utf-8") as f:
            f.write("=== ЗВІТ РОБОТИ СУПЕРМАРКЕТУ ===\n\n")

    def write(self, message: str) -> None:
        with open(self._filename, "a", encoding="utf-8") as f:
            f.write(message + "\n")


class MemoryOutputHandler(IOutputHandler):
    """Реалізація для юніт-тестів (зберігає повідомлення у список без створення файлів)."""

    def __init__(self):
        self.messages: list[str] = []

    def write(self, message: str) -> None:
        self.messages.append(message)
