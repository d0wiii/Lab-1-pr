import logging
from interfaces import IOutputHandler

logger = logging.getLogger("SupermarketLogger")


class Inventory:
    """Клас для обліку товарів на складі супермаркету."""

    def __init__(self, output: IOutputHandler, min_threshold: int = 5):
        self.__stock = {}
        self.__low_stock_alerts = set()
        self._min_threshold = min_threshold
        self._output = output

    def add_product_stock(self, product, quantity: int) -> None:
        barcode = getattr(product, 'barcode', '0000')
        if barcode in self.__stock:
            self.__stock[barcode]['quantity'] += quantity
        else:
            self.__stock[barcode] = {'product': product, 'quantity': quantity}

        if self.__stock[barcode]['quantity'] >= self._min_threshold and barcode in self.__low_stock_alerts:
            self.__low_stock_alerts.remove(barcode)

        self._output.write(f"📦 Склад: додано {quantity} шт. товару '{getattr(product, 'name', 'Товар')}'")
        logger.debug(f"Поповнено склад: {getattr(product, 'name', 'Товар')} +{quantity} шт.")

    def check_and_update_alerts(self) -> set:
        for barcode, data in self.__stock.items():
            if data['quantity'] < self._min_threshold:
                self.__low_stock_alerts.add(barcode)
        return self.__low_stock_alerts.copy()
