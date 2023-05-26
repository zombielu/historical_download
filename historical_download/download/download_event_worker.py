from historical_download.download.download_event_iterator import \
    DownloadEventIterator
from historical_download.utils.logger import Loggable


class DownloadEventWorker:
    """Handle download events from an iterator iteratively."""

    def __init__(
            self,
            event_iter: DownloadEventIterator,
    ) -> None:
        self._logger = \
            Loggable(f'{self.__module__}.{self.__class__.__name__}') \
            .get_logger()

        self.event_iter = event_iter

    def download(self) -> None:
        for event in self.event_iter:
            try:
                event.set_processing_state()
                event.download()
                event.set_successful_state()
            except Exception as e:
                self._logger.error(f'Failed to handled event with ID '
                                   f'[{event.event_id}], '
                                   f'the following is the exception: {e}')
                event.set_failed_state()
