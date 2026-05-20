import logging

from core.config import LOG_FOLDER

LOG_FOLDER.mkdir(exist_ok=True)

LOG_FILE = LOG_FOLDER / "app.log"


def setup_logger():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        handlers=[
            logging.FileHandler(LOG_FILE),
            logging.StreamHandler()
        ]
    )

    return logging.getLogger(__name__)