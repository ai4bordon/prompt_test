"""Структурированное логирование для системы.
"""
import logging
import sys


def setup_logger(name: str = "prompt_test") -> logging.Logger:
    """Создать настроенный логгер.

    Логгер пишет в stdout в формате:
    LEVEL | name | message
    """

    logger = logging.getLogger(name)
    if logger.handlers:
        return logger

    logger.setLevel(logging.INFO)
    handler = logging.StreamHandler(sys.stdout)
    formatter = logging.Formatter("%(levelname)s | %(name)s | %(message)s")
    handler.setFormatter(formatter)
    logger.addHandler(handler)
    return logger


logger = setup_logger()
