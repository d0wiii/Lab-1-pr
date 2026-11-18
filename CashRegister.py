import logging
from interfaces import IOutputHandler, IPayable

logger = logging.getLogger("SupermarketLogger")


class CashRegister:
    """Клас, що відповідає за розрахунок покупців."""

    def __init__(self, register_id: int, output: IOutputHandler, cashier=None):
        self._register_id = register_id
        self.cashier = cashier
        self._queue = []
        self.__total_money = 0.0
        self.is_open = True
        self._output = output  # Dependency Injection

    @property
    def register_id(self) -> int:
        return self._register_id

    @property
    def total_money(self) -> float:
        return self.__total_money

    def add_to_queue(self, customer) -> None:
        if self.is_open:
            self._queue.append(customer)
            self._output.write(f"➕ Покупець {getattr(customer, 'name', 'Гість')} став у чергу до каси №{self._register_id}")
            logger.info(f"Покупець {getattr(customer, 'name', 'Гість')} доданий у чергу каси №{self._register_id}")
        else:
            self._output.write(f"⛔️ Каса №{self._register_id} зачинена!")
            logger.warning(f"Спроба стати в чергу до зачиненої каси №{self._register_id}")

    def process_checkout(self) -> dict:
        if not self._queue:
            self._output.write(f"📭 Черга до каси №{self._register_id} порожня.")
            return {}

        customer = self._queue.pop(0)
        items = getattr(customer, 'cart', [])
        total_sum = sum(getattr(item, 'price', 0.0) for item in items)

        if isinstance(customer, IPayable) and customer.pay(total_sum):
            self.__total_money += total_sum
            if self.cashier and hasattr(self.cashier, 'register_served_customer'):
                self.cashier.register_served_customer()

            receipt = {
                "register_id": self._register_id,
                "customer": getattr(customer, 'name', 'Гість'),
                "total": total_sum,
                "items_count": len(items)
            }
            self._output.write(f"🧾 Чек видано: {receipt}")
            logger.info(f"Транзакція завершена на касі №{self._register_id}: сума {total_sum:.2f} грн")
            return receipt
        else:
            self._output.write(f"❌ Транзакція скасована для {getattr(customer, 'name', 'Гість')}")
            logger.error(f"Транзакція скасована на касі №{self._register_id}")
            return {}
