class WebOutputHandler(IOutputHandler):
    «»»Реалізація виведення повідомлень для веб-інтерфейсу (HTML).»»»

    def __init__(self):
        self.logs: list[str] = []

    def write(self, message: str) -> None:
        self.logs.append(message)

    def clear(self) -> None:
        self.logs.clear()
        }
