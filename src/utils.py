import logging


def logger_factory(class_name: str) -> logging.Logger:
    """
    클래스 이름을 기준으로 INFO 레벨 logger를 생성합니다.

    Args:
        class_name (str): logger 이름으로 사용할 클래스명 또는 식별자입니다.

    Returns:
        logging.Logger: INFO 레벨로 설정된 Python logger 객체입니다.
    """
    logger = logging.getLogger(class_name)
    logger.setLevel(logging.INFO)
    return logger
