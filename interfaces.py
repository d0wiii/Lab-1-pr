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

class ICustomerStorage(ABC):
    """Інтерфейс для збереження та зчитування профілів покупців."""

    @abstractmethod
    def get_customer_data(self, name: str) -> dict | None:
        pass

    @abstractmethod
    def save_customer_data(self, name: str, is_vip: bool, budget: float) -> None:
        pass