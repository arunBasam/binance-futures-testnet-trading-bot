import logging
import uuid
from pathlib import Path

LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)

def generate_correlation_id() -> str:
    return uuid.uuid4().hex[:8]

def get_logger(name: str, correlation_id: str):
    logger = logging.getLogger(f"{name}.{correlation_id}")
    logger.setLevel(logging.INFO)

    file_handler = logging.FileHandler(LOG_DIR / "trading_bot.log")
    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | CID=%(name)s | %(message)s"
    )
    file_handler.setFormatter(formatter)

    if not logger.handlers:
        logger.addHandler(file_handler)

    return logger
