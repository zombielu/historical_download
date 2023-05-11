from historical_download.utils.db.model.polygon.ticker import Ticker
from historical_download.utils.db.op.base_crud import BaseCRUD


class TickerCRUD(BaseCRUD):

    model_class = Ticker
