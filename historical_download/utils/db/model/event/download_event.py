from sqlalchemy.orm import declarative_base

from historical_download.utils.db.model.my_base import MyBase
from historical_download.utils.secret import Secret

from sqlalchemy import Column, ForeignKey
from sqlalchemy.dialects.postgresql import BIGINT, DATE, TIMESTAMP, INTEGER, \
    TEXT

Base = declarative_base()


class DownloadEvent(Base, MyBase):

    __tablename__ = Secret.table_name_event_download_event
    __table_args__ = ({'schema': Secret.schema_name_event})

    id = Column(BIGINT, primary_key=True, nullable=False, autoincrement=True)
    ticker_id = Column(INTEGER, nullable=False)
    source = Column(TEXT, nullable=False)
    multiplier = Column(INTEGER, nullable=False, default=1)
    timespan = Column(TEXT, nullable=False)
    from_date = Column(DATE, nullable=False)
    to_date = Column(DATE, nullable=False)
    status = Column(TEXT, nullable=False, default='pending')
    updated_at = Column(TIMESTAMP)
