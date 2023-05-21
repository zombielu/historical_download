from concurrent.futures import ThreadPoolExecutor, wait
from typing import Optional

from historical_download.config import DB_POOL_SIZE, \
    DOWNLOAD_CONSUMER_POOL_SIZE
from historical_download.download.download_event_consumer import \
    DownloadEventConsumer
from historical_download.download.download_event_iterator import \
    DownloadEventIterator
from historical_download.utils.db.op.pg_op import PgOp
from historical_download.utils.logger import Loggable


class DownloadEventManager:
    def __init__(
        self,
        download_event_iterator: DownloadEventIterator,
        db_pool_size: Optional[int] = DB_POOL_SIZE,
        download_consumer_pool_size: Optional[int] =
            DOWNLOAD_CONSUMER_POOL_SIZE,
    ):
        self._logger = \
            Loggable(f'{self.__module__}.{self.__class__.__name__}') \
            .get_logger()

        self.download_event_iterator = download_event_iterator

        self.db_pool_size = db_pool_size
        if not db_pool_size or db_pool_size < 0:
            self.db_pool_size = DB_POOL_SIZE

        self.download_consumer_pool_size = download_consumer_pool_size
        if not download_consumer_pool_size or download_consumer_pool_size < 0:
            self.download_consumer_pool_size = DOWNLOAD_CONSUMER_POOL_SIZE
        self.download_consumer_pool_size = min(
            self.download_consumer_pool_size,
            self.download_event_iterator.size
        )

        PgOp.set_pool_size(self.db_pool_size)
        self.db_engine = PgOp.get_or_create_engine()

    def handle_events(self) -> None:
        if self.download_event_iterator.size <= 0:
            return

        with ThreadPoolExecutor(
            max_workers=self.download_consumer_pool_size
        ) as executor:
            futures = []
            for _ in range(self.download_consumer_pool_size):
                consumer = DownloadEventConsumer(self.download_event_iterator)
                future = executor.submit(consumer.download)
                futures.append(future)

            wait(futures)
