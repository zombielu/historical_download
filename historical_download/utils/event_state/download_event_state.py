from historical_download.utils.event.base import Event
from historical_download.utils.event_state.base import EventState


class DownloadEventState(EventState):

    STATE = ''

    def __init__(self, event: Event) -> None:
        self.event = event

    def update_state_in_db(self) -> None:
        raise NotImplementedError


class DownloadEventStatePending(DownloadEventState):

    STATE = 'pending'


class DownloadEventStateQueuing(DownloadEventState):

    STATE = 'queuing'


class DownloadEventStateProcessing(DownloadEventState):

    STATE = 'processing'

    def download(self) -> None:
        pass


class DownloadEventStateSuccessful(DownloadEventState):

    STATE = 'successful'


class DownloadEventStateFailed(DownloadEventState):

    STATE = 'failed'
