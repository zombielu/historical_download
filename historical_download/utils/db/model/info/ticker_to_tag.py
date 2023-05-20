from sqlalchemy.orm import declarative_base

from historical_download.utils.db.model.my_base import MyBase
from historical_download.utils.secret import Secret

from sqlalchemy import Column, ForeignKey
from sqlalchemy.dialects.postgresql import INTEGER, TEXT

Base = declarative_base()


class TickerToTag(Base, MyBase):

    __tablename__ = Secret.table_name_info_ticker_to_tag
    __table_args__ = ({'schema': Secret.schema_name_info})

    ticker_id = Column(INTEGER, primary_key=True, nullable=False)
    tag = Column(TEXT, primary_key=True, nullable=False)
