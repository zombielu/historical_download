import queue
from typing import Optional, Literal, List

from sqlalchemy.orm import Session

from historical_download.utils.db.model.polygon.download_event import \
    DownloadEvent
from historical_download.utils.db.op.pg_op import PgOp
from historical_download.utils.event.data_download_event import \
    DataDownloadEvent
from historical_download.utils.event.polygon_download_event import \
    PolygonDownloadEvent
from historical_download.utils.event.yahoo_download_event import \
    YahooDownloadEvent
from historical_download.utils.singleton import SingletonMeta


class DownloadEventIterator(metaclass=SingletonMeta):

    def __init__(
            self,
            source: Literal['yahoo', 'polygon']
    ):
        self.source = source
        self.counter = 0

        self.event_queue = queue.Queue()
        for event in self.get_pending_events_from_db():
            self.event_queue.put(event)

    def rec_obj_to_event(self, rec_obj: DownloadEvent) -> DataDownloadEvent:
        if self.source == 'yahoo':
            event_class = YahooDownloadEvent
        elif self.source == 'polygon':
            event_class = PolygonDownloadEvent
        else:
            raise ValueError(f'Unknown source: [{self.source}]')

        return event_class(
            event_id=rec_obj.id,
            ticker_id=rec_obj.ticker_id,
            multiplier=rec_obj.multiplier,
            timespan=rec_obj.timespan,
            from_date=rec_obj.from_date,
            to_date=rec_obj.to_date,
        )

    def get_pending_events_from_db(self) -> List[DataDownloadEvent]:
        engine = PgOp.get_or_create_engine()
        with Session(engine) as session:
            events = [
                self.rec_obj_to_event(rec)
                for rec in session.query(DownloadEvent)
                .filter(
                    DownloadEvent.source == self.source,
                    DownloadEvent.state == 'pending',
                )
                .all()
            ]
        return events

    def __iter__(self):
        return self

    def __next__(self) -> Optional[DataDownloadEvent]:
        if self.event_queue.empty():
            raise StopIteration()
        return self.event_queue.get()
