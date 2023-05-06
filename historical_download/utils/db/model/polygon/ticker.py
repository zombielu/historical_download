from historical_download.utils.db.model.my_base import MyBase
from historical_download.utils.secret import Secret


class Ticker(MyBase):

    __tablename__ = Secret.table_name_polygon_ticker
    __table_args__ = ({'schema': Secret.schema_name_polygon})
