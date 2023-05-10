from historical_download.utils.event.base import Event
from historical_download.utils.event_state.download_event_state import \
    DownloadEventState, DownloadEventStateProcessing


class DownloadEvent(Event):

    def __init__(self, state: DownloadEventState) -> None:
        self.state = state

    def download(self) -> None:
        assert isinstance(self.state, DownloadEventStateProcessing)
        self.state.download()

    def change_state(self, state: DownloadEventState) -> None:
        self.state = state
        state.update_state_in_db()
