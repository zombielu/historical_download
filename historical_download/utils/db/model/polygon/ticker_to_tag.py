from historical_download.utils.db.model.my_base import MyBase
from historical_download.utils.secret import Secret

from sqlalchemy import Column, ForeignKey
from sqlalchemy.dialects.postgresql import INTEGER, TEXT


class Ticker(MyBase):

    __tablename__ = Secret.table_name_polygon_ticker
    __table_args__ = ({'schema': Secret.schema_name_polygon})

    ticker_id = Column(INTEGER,
                       ForeignKey(Secret.table_name_polygon_ticker.id),
                       primary_key=True, nullable=False)
    tag = Column(TEXT, primary_key=True, nullable=False)
