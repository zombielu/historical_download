from historical_download.utils.event_state.download_event_state import (
    DownloadEventStateSuccessful,
    DownloadEventStateFailed,
    DownloadEventStateProcessing,
    DownloadEventStateQueuing,
    DownloadEventStatePending,
    DownloadEventStateSkipped,
)


class YahooDownloadEventStatePending(DownloadEventStatePending):

    pass


class YahooDownloadEventStateQueuing(DownloadEventStateQueuing):

    pass


class YahooDownloadEventStateProcessing(DownloadEventStateProcessing):

    def download(self) -> None:
        pass


class YahooDownloadEventStateSuccessful(DownloadEventStateSuccessful):

    pass


class YahooDownloadEventStateFailed(DownloadEventStateFailed):

    pass


class YahooDownloadEventStateSkipped(DownloadEventStateSkipped):

    pass
