import logging
import os

from logging_middleware.config import LOG_FILE, LOG_FORMAT


os.makedirs("logs", exist_ok=True)


class RequestFormatter(logging.Formatter):
    def format(self, record):
        if not hasattr(record, "method"):
            record.method = "N/A"

        if not hasattr(record, "path"):
            record.path = "N/A"

        return super().format(record)


logger = logging.getLogger("affordmed_logger")

logger.setLevel(logging.INFO)

file_handler = logging.FileHandler(LOG_FILE)

formatter = RequestFormatter(LOG_FORMAT)

file_handler.setFormatter(formatter)

logger.addHandler(file_handler)