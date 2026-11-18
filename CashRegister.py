class CashRegister:
    """Клас, що відповідає за розрахунок покупців."""

    def __init__(self, register_id: int, cashier=None):
        self._register_id = register_id
        self.cashier = cashier
        self._queue = []
        self.__total_money = 0.0  # приватна каса
        self.is_open = True

    @property
    def register_id(self) -> int:
        return self._register_id

    @property
    def total_money(self) -> float:
        return self.__total_money

    def add_to_queue(self, customer) -> None:
        if self.is_open:
            self._queue.append(customer)
            print(f"➕ Покупець {getattr(customer, 'name', 'Гість')} став у чергу до каси №{self._register_id}")
        else:
            print(f"⛔️ Каса №{self._register_id} зачинена!")

    def process_checkout(self) -> dict:
        if not self._queue:
            print(f"📭 Черга до каси №{self._register_id} порожня.")
            return {}

        customer = self._queue.pop(0)
        items = getattr(customer, 'cart', [])
        total_sum = sum(getattr(item, 'price', 0.0) for item in items)

        # Поліморфний виклик customer.pay() — спрацює і для Customer, і для VIPCustomer
        if hasattr(customer, 'pay') and customer.pay(total_sum):
            self.__total_money += total_sum
            if self.cashier and hasattr(self.cashier, 'register_served_customer'):
                self.cashier.register_served_customer()

            receipt = {
                "register_id": self._register_id,
                "customer": getattr(customer, 'name', 'Гість'),
                "total": total_sum,
                "items_count": len(items)
            }
            print(f"🧾 Чек видано: {receipt}")
            return receipt
        else:
            print(f"❌ Транзакція скасована для {getattr(customer, 'name', 'Гість')}")
            return {}
