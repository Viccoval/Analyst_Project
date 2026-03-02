import logging
import os


def setup_logger():
    """
    Настраивает логи для всего проекта.
    Логи сохраняются в файл logs/app.log и выводятся в консоль.
    """
    # Создаём папку logs если её нет
    os.makedirs("../logs", exist_ok=True)

    logger = logging.getLogger("habr_project")
    logger.setLevel(logging.INFO)
    # Формат логов
    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
    )

    # Логирование в файл
    file_handler = logging.FileHandler("../logs/app.log", encoding="utf-8")
    file_handler.setFormatter(formatter)

    # Логирование в консоль
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    # Добавляем обработчики
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger