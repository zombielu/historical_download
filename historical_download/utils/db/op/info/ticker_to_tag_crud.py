from historical_download.utils.db.model.info.ticker_to_tag import TickerToTag
from historical_download.utils.db.op.base_crud import BaseCRUD


class TickerToTagCRUD(BaseCRUD):

    model_class = TickerToTag
