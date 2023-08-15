from historical_download.download.download_event_iterator import \
    DownloadEventIterator
from historical_download.download.download_event_manager import \
    DownloadEventManager

if __name__ == '__main__':
    manager = DownloadEventManager(
        download_event_iterator=DownloadEventIterator(source='polygon')
    )

    manager.handle_events()
