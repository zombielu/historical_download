import queue
import threading
from typing import Optional, Literal, List, Iterator

from sqlalchemy import text, Connection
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
from historical_download.utils.secret import Secret
from historical_download.utils.singleton import SingletonMeta


class DownloadEventIterator2(metaclass=SingletonMeta):

    def __init__(
            self,
            source: Literal['yahoo', 'polygon'],
            state: Literal['pending', 'queuing', 'processing', 'successful',
                           'failed', 'skipped'] = 'pending',
            page_size: int = 1000,
    ):
        self._logger = \
            Loggable(f'{self.__module__}.{self.__class__.__name__}') \
            .get_logger()

        self.source = source
        self.state = state
        self.page_size = page_size

        if self.source == 'yahoo':
            self.event_class = YahooDownloadEvent
        elif self.source == 'polygon':
            self.event_class = PolygonDownloadEvent
        else:
            raise ValueError(f'Unknown source: [{self.source}]')

        self.full_table_name = f'{Secret.schema_name_event}.' \
                               f'{Secret.table_name_event_download_event}'

        # self.event_queue = queue.Queue()
        # events = self.get_events_from_db()
        # self.size = len(events)
        # for event in events:
        #     self.event_queue.put(event)

        engine = PgOp.get_or_create_engine()
        self.conn = engine.connect()
        self.partition_iter = self.get_partition_iterator(conn=self.conn)

        self.event_buffer_queue = queue.Queue()
        self.size = self.get_event_amount(conn=self.conn)

        self._lock = threading.Lock()
        self._has_event_from_db = True

    # def __del__(self):
    #     with self._lock:
    #         if self.conn and not self.conn.closed:
    #             self.conn.close()

    def __iter__(self):
        return self

    def __next__(self) -> Optional[DataDownloadEvent]:
        with self._lock:
            # Get event from the DB if the buffer queue is empty
            if self.event_buffer_queue.empty():
                if self._has_event_from_db:
                    self.fill_event_buffer_queue()

            try:
                return self.event_buffer_queue.get_nowait()
            except queue.Empty:
                raise StopIteration()

    def get_partition_iterator(self, conn: Connection) -> Iterator:
        raw_sql = text(f"""
            SELECT id, ticker_id, multiplier, timespan, from_date, to_date
            FROM {self.full_table_name}
            WHERE source='{self.source}'
            AND state='{self.state}'
            ORDER BY id
        """)
        result = conn.execution_options(yield_per=self.page_size)\
            .execute(raw_sql)
        return result.partitions()

    def fill_event_buffer_queue(self) -> None:
        event_count = 0
        try:
            self._logger.debug('Filling the iterator buffer queue by fetching'
                               ' records from the DB...')
            partition = next(self.partition_iter)
            for row in partition:
                event_count += 1
                event = self.event_class(
                    event_id=row.id,
                    ticker_id=row.ticker_id,
                    multiplier=row.multiplier,
                    timespan=row.timespan,
                    from_date=row.from_date,
                    to_date=row.to_date,
                )
                self.event_buffer_queue.put(event)
        except StopIteration:
            return
        finally:
            if event_count == 0:
                self._has_event_from_db = False
            self._logger.debug(f'Got [{event_count}] events from the DB and '
                               f'pushed to the buffer.')

    def get_event_amount(self, conn: Connection) -> int:
        raw_sql = text(f"""
            SELECT COUNT(*)
            FROM {self.full_table_name}
            WHERE source='{self.source}'
            AND state='{self.state}'
        """)
        return conn.execute(raw_sql).scalar_one()

    # def event_generator(self):
    #     raw_sql = text(f"""
    #         SELECT id, ticker_id, multiplier, timespan, from_date, to_date
    #         FROM {self.full_table_name}
    #         WHERE source='{self.source}'
    #         AND state='{self.state}'
    #     """)
    #     engine = PgOp.get_or_create_engine()
    #     with engine.connect() as conn:
    #         with conn.execution_options(yield_per=self.page_size)\
    #                 .execute(raw_sql) as result:
    #             for partition in result.partitions():
    #                 for row in partition:
    #                     yield self.event_class(
    #                         event_id=row.id,
    #                         ticker_id=row.ticker_id,
    #                         multiplier=row.multiplier,
    #                         timespan=row.timespan,
    #                         from_date=row.from_date,
    #                         to_date=row.to_date,
    #                     )

    # def __iter__(self) -> DataDownloadEvent:
    #     for event in self.event_generator():
    #         yield event

    # def rec_obj_to_event(self, rec_obj: DownloadEvent) -> DataDownloadEvent:
    #     if self.source == 'yahoo':
    #         event_class = YahooDownloadEvent
    #     elif self.source == 'polygon':
    #         event_class = PolygonDownloadEvent
    #     else:
    #         raise ValueError(f'Unknown source: [{self.source}]')
    #
    #     return event_class(
    #         event_id=rec_obj.id,
    #         ticker_id=rec_obj.ticker_id,
    #         multiplier=rec_obj.multiplier,
    #         timespan=rec_obj.timespan,
    #         from_date=rec_obj.from_date,
    #         to_date=rec_obj.to_date,
    #     )
    #
    # def get_events_from_db(self) -> List[DataDownloadEvent]:
    #     engine = PgOp.get_or_create_engine()
    #     with Session(engine) as session:
    #         events = [
    #             self.rec_obj_to_event(rec)
    #             for rec in session.query(DownloadEvent)
    #             .filter(
    #                 DownloadEvent.source == self.source,
    #                 DownloadEvent.state == self.state,
    #             )
    #             .all()
    #         ]
    #     return events

    # def __iter__(self):
    #     return self
    #
    # def __next__(self) -> Optional[DataDownloadEvent]:
    #     if self.event_queue.empty():
    #         raise StopIteration()
    #     return self.event_queue.get()


if __name__ == '__main__':
    iter = DownloadEventIterator2(
        source='polygon',
        state='successful',
    )
    import sqlalchemy
    # x  = sqlalchemy.engine.row.Row()
    # print(iter.size)
    count = 0
    for x in iter:
        count += 1
        print(x.__dict__)
        iter2 = DownloadEventIterator2(
            source='polygon',
            state='successful',
        )
        for y in iter2:
            print(y.__dict__)
            count += 1
            break

    print(count)
