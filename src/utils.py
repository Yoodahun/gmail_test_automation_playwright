import logging


def logger_factory(class_name: str) -> logging.Logger:
    logger = logging.getLogger(class_name)
    logger.setLevel(logging.INFO)
    return logger
