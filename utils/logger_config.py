import logging
from datetime import datetime
from pathlib import Path

logger1 = logging.getLogger()

# DEBUG < INFO < WARNING < ERROR < CRITICAL
def configure_logger():
    logs_dir = Path(__file__).resolve().parents[1] / "logs"
    logs_dir.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    log_path = logs_dir / f"test_{timestamp}.log"

    logger1.setLevel(logging.DEBUG)

    logging.getLogger("selenium").setLevel(logging.WARNING)

    formatter = logging.Formatter(
        "%(asctime)s - %(levelname)s - %(name)s - %(message)s"
    )

    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(formatter)

    file_handler = logging.FileHandler(
        log_path,
        mode="w",
        encoding="utf-8",
    )
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(formatter)

    logger1.handlers.clear()
    logger1.addHandler(console_handler)
    logger1.addHandler(file_handler)
