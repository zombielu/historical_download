import datetime
from typing import Optional

from historical_download.utils.event.base import Event
from historical_download.utils.event_state.download_event_state import \
    DownloadEventState, DownloadEventStateProcessing


class DataDownloadEvent(Event):

    def __init__(
            self,
            event_id: int,
            ticker_id: int,
            multiplier: int,
            from_date: datetime.date,
            to_date: datetime.date,
            state: Optional[DownloadEventState] = None,
            **kwargs,
    ) -> None:
        super().__init__(event_id)
        self.state = state
        self.ticker_id = ticker_id
        self.multiplier = multiplier
        self.from_date = from_date
        self.to_date = to_date

    def download(self) -> None:
        assert isinstance(self.state, DownloadEventStateProcessing)
        self.state.download()

    def set_state(self, state: DownloadEventState) -> None:
        self.state = state
        state.update_state_in_db()

    def set_pending_state(self) -> None:
        raise NotImplementedError

    def set_queuing_state(self) -> None:
        raise NotImplementedError

    def set_processing_state(self) -> None:
        raise NotImplementedError

    def set_successful_state(self) -> None:
        raise NotImplementedError

    def set_failed_state(self) -> None:
        raise NotImplementedError

    def set_skipped_state(self) -> None:
        raise NotImplementedError
