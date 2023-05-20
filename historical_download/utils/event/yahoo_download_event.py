from historical_download.utils.event.data_download_event import \
    DataDownloadEvent
from historical_download.utils.event_state.yahoo_download_event_state \
    import (
        YahooDownloadEventStatePending,
        YahooDownloadEventStateQueuing,
        YahooDownloadEventStateProcessing,
        YahooDownloadEventStateSuccessful,
        YahooDownloadEventStateFailed,
        YahooDownloadEventStateSkipped,
    )


class YahooDownloadEvent(DataDownloadEvent):

    def set_pending_state(self) -> None:
        state = YahooDownloadEventStatePending(self)
        self.set_state(state)

    def set_queuing_state(self) -> None:
        state = YahooDownloadEventStateQueuing(self)
        self.set_state(state)

    def set_processing_state(self) -> None:
        state = YahooDownloadEventStateProcessing(self)
        self.set_state(state)

    def set_successful_state(self) -> None:
        state = YahooDownloadEventStateSuccessful(self)
        self.set_state(state)

    def set_failed_state(self) -> None:
        state = YahooDownloadEventStateFailed(self)
        self.set_state(state)

    def set_skipped_state(self) -> None:
        state = YahooDownloadEventStateSkipped(self)
        self.set_state(state)
