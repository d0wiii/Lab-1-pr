class CashRegister:
    """Клас, що відповідає за розрахунок покупців."""

    def __init__(self, register_id: int, cashier=None):
        # 5 властивостей
        self.register_id = register_id
        self.cashier = cashier
        self.queue = []  # List покупців
        self.total_money = 0.0
        self.is_open = True

    def add_to_queue(self, customer) -> None:
        """Додає покупця в чергу."""
        if self.is_open:  # conditional (if)
            self.queue.append(customer)
            print(f"➕ Покупець {getattr(customer, 'name', 'Гість')} встати у чергу до каси №{self.register_id}")
        else:
            print(f"⛔️ Каса №{self.register_id} зачинена!")

    def process_checkout(self) -> dict:
        """Обслуговує першого покупця в черзі та друкує чек."""
        if not self.queue:  # conditional (if)
            print(f"📭 Черга до каси №{self.register_id} порожня.")
            return {}

        customer = self.queue.pop(0)
        items = getattr(customer, 'cart', [])
        total_sum = 0.0

        # Цикл (for) для підрахунку суми
        for item in items:
            total_sum += getattr(item, 'price', 0.0)

        # Оплата
        if hasattr(customer, 'pay') and customer.pay(total_sum):
            self.total_money += total_sum
            receipt = {
                "register_id": self.register_id,
                "customer": getattr(customer, 'name', 'Гість'),
                "total": total_sum,
                "items_count": len(items)
            }
            print(f"🧾 Чек видано: {receipt}")
            return receipt
        else:
            print(f"❌ Транзакція скасована для {getattr(customer, 'name', 'Гість')}")
            return {}

if __name__ == "__main__":
    reg = CashRegister(register_id=1)
    print(f"Каса №{reg.register_id} готова до роботи.")