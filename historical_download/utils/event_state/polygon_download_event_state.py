import time

from historical_download.utils.event_state.download_event_state import (
    DownloadEventStateSuccessful,
    DownloadEventStateFailed,
    DownloadEventStateProcessing,
    DownloadEventStateQueuing,
    DownloadEventStatePending,
    DownloadEventStateSkipped,
)


class PolygonDownloadEventStatePending(DownloadEventStatePending):

    pass


class PolygonDownloadEventStateQueuing(DownloadEventStateQueuing):

    pass


class PolygonDownloadEventStateProcessing(DownloadEventStateProcessing):

    def download(self) -> None:
        self._logger.info('hahaha...##############################')
        self._logger.info(self.event.__dict__)
        time.sleep(1)


class PolygonDownloadEventStateSuccessful(DownloadEventStateSuccessful):

    pass


class PolygonDownloadEventStateFailed(DownloadEventStateFailed):

    pass


class PolygonDownloadEventStateSkipped(DownloadEventStateSkipped):

    pass
