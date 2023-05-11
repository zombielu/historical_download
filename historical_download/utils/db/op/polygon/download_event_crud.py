from historical_download.utils.db.model.polygon.download_event import \
    DownloadEvent
from historical_download.utils.db.op.base_crud import BaseCRUD


class DownloadEventCRUD(BaseCRUD):

    model_class = DownloadEvent
