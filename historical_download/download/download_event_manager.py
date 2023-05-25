from concurrent.futures import ThreadPoolExecutor, wait
from typing import Optional

from historical_download.config import DB_POOL_SIZE, \
    DOWNLOAD_WORKER_POOL_SIZE
from historical_download.download.download_event_worker import \
    DownloadEventWorker
from historical_download.download.download_event_iterator import \
    DownloadEventIterator
from historical_download.utils.db.op.pg_op import PgOp
from historical_download.utils.logger import Loggable


class DownloadEventManager:
    def __init__(
        self,
        download_event_iterator: DownloadEventIterator,
        db_pool_size: Optional[int] = DB_POOL_SIZE,
        worker_pool_size: Optional[int] =
            DOWNLOAD_WORKER_POOL_SIZE,
    ):
        """
        Args:
            download_event_iterator: ...
            db_pool_size: max amount of connections to the DB.
            worker_pool_size: max amount of workers, of which each runs in a
                thread and handles one download event at a time. This decides
                the max amount of requests sent to the server.
        """
        self._logger = \
            Loggable(f'{self.__module__}.{self.__class__.__name__}') \
            .get_logger()

        self.download_event_iterator = download_event_iterator

        self.db_pool_size = db_pool_size
        if not db_pool_size or db_pool_size < 0:
            self.db_pool_size = DB_POOL_SIZE

        if not worker_pool_size or worker_pool_size < 0:
            worker_pool_size = DOWNLOAD_WORKER_POOL_SIZE
        self.worker_pool_size = min(
            worker_pool_size,
            self.download_event_iterator.estimated_size
        )

        PgOp.set_pool_size(self.db_pool_size)
        self.db_engine = PgOp.get_or_create_engine()

    def handle_events(self) -> None:
        if self.download_event_iterator.estimated_size <= 0:
            return

        with ThreadPoolExecutor(
            max_workers=self.worker_pool_size
        ) as executor:
            futures = []
            for _ in range(self.worker_pool_size):
                consumer = DownloadEventWorker(self.download_event_iterator)
                future = executor.submit(consumer.download)
                futures.append(future)

            wait(futures)
