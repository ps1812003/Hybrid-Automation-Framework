import logging
import os

def setup_logger():

    if not os.path.exists("logs"):
        os.makedirs("logs")

    logger = logging.getLogger("Hybrid_Framework")
    logger.setLevel(logging.INFO)

    file_handler = logging.FileHandler(
        "logs/test_log.log"
    )

    formatter = logging.Formatter(
        '%(asctime)s - %(levelname)s - %(message)s'
    )

    file_handler.setFormatter(formatter)

    if not logger.handlers:
        logger.addHandler(file_handler)

    return logger