from historical_download.utils.db.op.event.download_event_crud import \
    DownloadEventCRUD
from historical_download.utils.event.base import Event
from historical_download.utils.event_state.base import EventState
from historical_download.utils.logger import Loggable


class DownloadEventState(EventState):

    STATE = ''

    def __init__(self, event: Event) -> None:
        self.event = event
        self._logger = \
            Loggable(f'{self.__module__}.{self.__class__.__name__}') \
            .get_logger()

    def update_state_in_db(self) -> None:
        DownloadEventCRUD.update_one(
            rec_id=self.event.event_id,
            col_to_val={'state': self.STATE}
        )


class DownloadEventStatePending(DownloadEventState):

    STATE = 'pending'


class DownloadEventStateQueuing(DownloadEventState):

    STATE = 'queuing'


class DownloadEventStateProcessing(DownloadEventState):

    STATE = 'processing'

    def download(self) -> None:
        raise NotImplementedError


class DownloadEventStateSuccessful(DownloadEventState):

    STATE = 'successful'


class DownloadEventStateFailed(DownloadEventState):

    STATE = 'failed'


class DownloadEventStateSkipped(DownloadEventState):

    STATE = 'skipped'
