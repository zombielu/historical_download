from historical_download.utils.db.model.my_base import MyBase
from historical_download.utils.secret import Secret


class DownloadEvent(MyBase):

    __tablename__ = Secret.table_name_polygon_download_event
    __table_args__ = ({'schema': Secret.schema_name_polygon})
