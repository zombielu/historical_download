from historical_download.utils.logger import Loggable


class DownloadEventProducer:

    def __init__(self) -> None:
        self._logger = \
            Loggable(f'{self.__module__}.{self.__class__.__name__}') \
            .get_logger()
