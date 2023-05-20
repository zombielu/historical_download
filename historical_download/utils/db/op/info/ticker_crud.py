from historical_download.utils.db.model.info.ticker import Ticker
from historical_download.utils.db.op.base_crud import BaseCRUD


class TickerCRUD(BaseCRUD):

    model_class = Ticker
