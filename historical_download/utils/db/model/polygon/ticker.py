from historical_download.utils.db.model.my_base import MyBase
from historical_download.utils.secret import Secret

from sqlalchemy import Column
from sqlalchemy.dialects.postgresql import BIGINT, TEXT, JSONB


class Ticker(MyBase):

    __tablename__ = Secret.table_name_polygon_ticker
    __table_args__ = ({'schema': Secret.schema_name_polygon})

    id = Column(BIGINT, primary_key=True, nullable=False, autoincrement=True)
    symbol = Column(TEXT, nullable=False)
    description = Column(JSONB)
    market = Column(TEXT)
    type = Column(TEXT)
