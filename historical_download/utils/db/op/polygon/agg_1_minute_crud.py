from historical_download.utils.db.model.polygon.agg_1_minute import Agg1Minute
from historical_download.utils.db.op.base_crud import BaseCRUD


class Agg1MinuteCRUD(BaseCRUD):

    model_class = Agg1Minute
