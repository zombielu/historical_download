from historical_download.utils.db.model.my_base import MyBase
from historical_download.utils.secret import Secret

from sqlalchemy import Column, ForeignKey
from sqlalchemy.dialects.postgresql import TIMESTAMP, INTEGER, FLOAT


class Agg1Minute(MyBase):

    __tablename__ = Secret.table_name_polygon_agg_1_minute
    __table_args__ = ({'schema': Secret.schema_name_polygon})

    ticker_id = Column(INTEGER,
                       ForeignKey(Secret.table_name_polygon_ticker.id),
                       primary_key=True, nullable=False)
    window_start_at = Column(TIMESTAMP(timezone=True), primary_key=True,
                             nullable=False)
    open = Column(FLOAT, nullable=False)
    high = Column(FLOAT, nullable=False)
    low = Column(FLOAT, nullable=False)
    close = Column(FLOAT, nullable=False)
    volume = Column(INTEGER, nullable=False)
