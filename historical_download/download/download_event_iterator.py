import threading
from typing import Literal

from sqlalchemy import select, func, and_
from sqlalchemy.orm import Session

from historical_download.utils.db.model.event.download_event import \
    DownloadEvent
from historical_download.utils.db.op.pg_op import PgOp
from historical_download.utils.event.data_download_event import \
    DataDownloadEvent
from historical_download.utils.event.polygon_download_event import \
    PolygonDownloadEvent
from historical_download.utils.event.yahoo_download_event import \
    YahooDownloadEvent
from historical_download.utils.logger import Loggable
from historical_download.utils.singleton import SingletonMeta


class DownloadEventIterator(metaclass=SingletonMeta):
    """This is an iterator of download event.

    This iterator iterates specific event records from a table that stores
    download events in a streaming way on the one hand. On the other hand,
    it transforms the event records into instance of class [DataDownloadEvent]
    and return to them iteratively.

    This is a singleton.
    """

    def __init__(
            self,
            source: Literal['yahoo', 'polygon'],
            state: Literal['pending', 'queuing', 'processing', 'successful',
                           'failed', 'skipped'] = 'pending',
            page_size: int = 1000,
    ):
        """
        Args:
            source: The name of the data source.
            state: Event state.
            page_size: The amount of records to buffer when retrieving the
                event records in a streaming way.
        """
        self._logger = \
            Loggable(f'{self.__module__}.{self.__class__.__name__}') \
            .get_logger()

        self._page_size = page_size

        if source == 'yahoo':
            self._event_class = YahooDownloadEvent
        elif source == 'polygon':
            self._event_class = PolygonDownloadEvent
        else:
            raise ValueError(f'Unknown source: [{source}]')

        self._iterated_event_count = 0

        self._event_stmt = \
            select(DownloadEvent)\
            .where(
                and_(
                    DownloadEvent.source == source,
                    DownloadEvent.state == state
                )
            )

        self.estimated_size = self._get_event_amount()
        self._logger.debug(f'Estimated event count: [{self.estimated_size}]')

        self._lock = threading.Lock()

        self._event_rec_obj_iter = self._get_event_rec_obj_iter()

    def __iter__(self):
        return self

    def __del__(self):
        self._logger.debug(f'A total of [{self._iterated_event_count}] '
                           f'events are iterated.')

    def __next__(self) -> DataDownloadEvent:
        with self._lock:
            event_rec_obj = next(self._event_rec_obj_iter)
            self._iterated_event_count += 1

            return self._event_class(
                event_id=event_rec_obj.id,
                ticker_id=event_rec_obj.ticker_id,
                multiplier=event_rec_obj.multiplier,
                timespan=event_rec_obj.timespan,
                from_date=event_rec_obj.from_date,
                to_date=event_rec_obj.to_date,
            )

    def _get_event_rec_obj_iter(self):
        engine = PgOp.get_or_create_engine()
        stmt = self._event_stmt.order_by(DownloadEvent.id)\
            .execution_options(yield_per=self._page_size)

        return Session(engine).scalars(stmt)

    def _get_event_amount(self) -> int:
        engine = PgOp.get_or_create_engine()
        stmt = select(func.count()).select_from(self._event_stmt.subquery())

        return Session(engine).execute(stmt).scalar_one()
