import logging
from typing import Optional

from historical_download.config import PRJ_CODE_ROOT_FOLDER_NAME, \
    LOG_LEVEL

log_levels = {
    'NOTSET': logging.NOTSET,
    'INFO': logging.INFO,
    'DEBUG': logging.DEBUG,
    'WARNING': logging.WARNING,
    'ERROR': logging.ERROR,
    'CRITICAL': logging.CRITICAL
}


def get_default_handler() -> logging.Handler:
    log_format = "%(asctime)s [%(name)s] [%(levelname)s] %(message)s"
    formatter = logging.Formatter(log_format)

    stream_handler = logging.StreamHandler()
    stream_handler.setFormatter(formatter)

    return stream_handler


def get_logger(name: Optional[str] = None):
    name = name or __name__
    logger = logging.getLogger(name)
    logger.setLevel(log_levels.get(LOG_LEVEL, logging.INFO))
    if not logger.handlers:
        handler = get_default_handler()
        logger.addHandler(handler)
    return logger


class Loggable:
    def __init__(self, name: Optional[str] = None,
                 level: Optional[str] = None):
        name = name or \
            __file__.split(f'{PRJ_CODE_ROOT_FOLDER_NAME}', 1)[-1][1:]
        level = level or LOG_LEVEL
        self._logger = logging.getLogger(name)
        self._logger.setLevel(log_levels.get(level, logging.INFO))
        self._set_handler()

    def _set_handler(self) -> None:
        if not self._logger.handlers:
            handler = get_default_handler()
            self._logger.addHandler(handler)

    def get_logger(self) -> logging.Logger:
        return self._logger
