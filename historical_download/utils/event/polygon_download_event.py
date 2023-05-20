from historical_download.utils.event.data_download_event import \
    DataDownloadEvent
from historical_download.utils.event_state.\
    polygon_download_event_state import (
        PolygonDownloadEventStatePending,
        PolygonDownloadEventStateQueuing,
        PolygonDownloadEventStateProcessing,
        PolygonDownloadEventStateSuccessful,
        PolygonDownloadEventStateFailed,
        PolygonDownloadEventStateSkipped,
    )


class PolygonDownloadEvent(DataDownloadEvent):

    def set_pending_state(self) -> None:
        state = PolygonDownloadEventStatePending(self)
        self.set_state(state)

    def set_queuing_state(self) -> None:
        state = PolygonDownloadEventStateQueuing(self)
        self.set_state(state)

    def set_processing_state(self) -> None:
        state = PolygonDownloadEventStateProcessing(self)
        self.set_state(state)

    def set_successful_state(self) -> None:
        state = PolygonDownloadEventStateSuccessful(self)
        self.set_state(state)

    def set_failed_state(self) -> None:
        state = PolygonDownloadEventStateFailed(self)
        self.set_state(state)

    def set_skipped_state(self) -> None:
        state = PolygonDownloadEventStateSkipped(self)
        self.set_state(state)
