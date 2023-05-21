from historical_download.utils.db.op.polygon.download_event_crud import \
    DownloadEventCRUD
from historical_download.utils.event.base import Event
from historical_download.utils.event_state.base import EventState


class DownloadEventState(EventState):

    STATE = ''

    def __init__(self, event: Event) -> None:
        self.event = event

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
