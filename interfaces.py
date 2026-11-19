from abc import ABC, abstractmethod


class IOutputHandler(ABC):
    """Інтерфейс для виведення повідомлень (у файл, консоль або пам'ять)."""

    @abstractmethod
    def write(self, message: str) -> None:
        pass


class IPayable(ABC):
    """Інтерфейс для сутностей, які можуть здійснювати оплату."""

    @abstractmethod
    def pay(self, amount: float) -> bool:
        pass
