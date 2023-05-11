from historical_download.utils.db.model.my_base import MyBase
from historical_download.utils.secret import Secret

from sqlalchemy import Column
from sqlalchemy.dialects.postgresql import BIGINT,DATE, TIMESTAMP, INTEGER, \
    TEXT

class DownloadEvent(MyBase):

    __tablename__ = Secret.table_name_polygon_download_event
    __table_args__ = ({'schema': Secret.schema_name_polygon})

    id = Column(BIGINT, primary_key=True, nullable=False, autoincrement=True)
    ticker_id = Column(INTEGER, nullable=True)
    multiplier = Column(INTEGER, nullable=False, default=1)
    timespan = Column(TEXT, nullable=False)
    from = Column(DATE, nullable=False)
    to = Column(DATE, nullable=False)
    status  = Column(INTEGER, nullable=False, default='pending')
    updated_at = Column(TIMESTAMP)

