import logging


def setup_logger(log_file: str = "supermarket.log") -> logging.Logger:
    """Налаштовує логер для запису подій у файл."""
    logger = logging.getLogger("SupermarketLogger")
    logger.setLevel(logging.DEBUG)

    # Щоб не дублювати обробники при повторному імпорті
    if not logger.handlers:
        file_handler = logging.FileHandler(log_file, mode="w", encoding="utf-8")
        file_handler.setLevel(logging.DEBUG)

        formatter = logging.Formatter(
            "%(asctime)s | %(levelname)-8s | %(module)s:%(funcName)s | %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S"
        )
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    return logger
