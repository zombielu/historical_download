import datetime
from typing import Dict, List, Tuple

import polygon
import pytz
from polygon import RESTClient
from polygon.rest.models import Agg

from historical_download.config import MAX_BACKOFF_SECONDS, \
    MAX_RETRY_ATTEMPT_ON_DOWNLOAD_FAILURE, \
    TIMESPAN_LIST
from historical_download.utils.db.op.info.ticker_crud import TickerCRUD
from historical_download.utils.db.op.polygon.agg_1_minute_crud import \
    Agg1MinuteCRUD
from historical_download.utils.retry import retry_if_fail
from historical_download.utils.secret import Secret
from historical_download.utils.db.op.event.download_event_crud import \
    DownloadEventCRUD

from historical_download.utils.event_state.download_event_state import (
    DownloadEventStateSuccessful,
    DownloadEventStateFailed,
    DownloadEventStateProcessing,
    DownloadEventStateQueuing,
    DownloadEventStatePending,
    DownloadEventStateSkipped,
)


class PolygonDownloadEventStatePending(DownloadEventStatePending):

    pass


class PolygonDownloadEventStateQueuing(DownloadEventStateQueuing):

    pass


class PolygonDownloadEventStateProcessing(DownloadEventStateProcessing):

    @retry_if_fail(
        retry_attempts=MAX_RETRY_ATTEMPT_ON_DOWNLOAD_FAILURE,
        max_backoff_seconds=MAX_BACKOFF_SECONDS,
        exceptions=[polygon.exceptions.BadResponse])
    def download(self) -> None:
        """Download data via Polygon API and store the data in the DB."""
        polygon_key = Secret.polygon_api_key
        rest_client = RESTClient(api_key=polygon_key)

        event_record = DownloadEventCRUD.read_one(rec_id=self.event.event_id)\
            .as_dict()
        # is_valid_event = self.check_event(event_record)
        # if is_valid_event:
        ticker_id, aggs = self.download_data(rest_client, self.event.event_id)
        col_to_val_list = self.get_insert_data_list(ticker_id, aggs)
        Agg1MinuteCRUD.create_many(col_to_val_list)
        # else:
        #     event_record['state'] = 'failed'
        #     DownloadEventCRUD.update_one(rec_id=self.event.event_id,
        #                                  col_to_val=event_record)

    def check_event(self, event_record: Dict) -> bool:
        try:
            assert event_record['from_date'] <= event_record['to_date']
            assert event_record['to_date'] <= datetime.datetime.now().date()
            assert event_record['timespan'] in TIMESPAN_LIST
            assert event_record['multiplier'] > 0
            return True
        except:
            return False

    def download_data(
            self,
            rest_client: RESTClient,
            record_id
    ) -> Tuple[int, List[Agg]]:
        event_record = DownloadEventCRUD.read_one(rec_id=record_id) \
            .as_dict()
        ticker_id = event_record['ticker_id']
        ticker_info = TickerCRUD.read_one(rec_id=ticker_id).as_dict()
        ticker_symbol = ticker_info['symbol']

        from_date_str = event_record['from_date'].strftime("%Y-%m-%d")
        to_date_str = event_record['to_date'].strftime("%Y-%m-%d")

        aggs = []
        for a in rest_client.list_aggs(ticker=ticker_symbol,
                                       multiplier=event_record['multiplier'],
                                       timespan=event_record['timespan'],
                                       from_=from_date_str,
                                       to=to_date_str):
            aggs.append(a)
        return ticker_id, aggs

    def get_insert_data_list(
            self,
            ticker_id: int,
            aggs: List[Agg]
    ) -> List[Dict]:
        col_to_val_list = []
        for record in aggs:
            record_dict = record.__dict__
            window_start_time = datetime.datetime.fromtimestamp(
                record_dict['timestamp'] / 1000)
            timezone = pytz.timezone('America/New_York')
            window_start_time_with_timezone = timezone.localize(
                window_start_time)
            col_to_val = {'ticker_id': ticker_id,
                          'window_start_at': window_start_time_with_timezone,
                          'open': record_dict['open'],
                          'high': record_dict['high'],
                          'low': record_dict['low'],
                          'close': record_dict['close'],
                          'volume': record_dict['volume']
                          }
            col_to_val_list.append(col_to_val)
        return col_to_val_list


class PolygonDownloadEventStateSuccessful(DownloadEventStateSuccessful):

    pass


class PolygonDownloadEventStateFailed(DownloadEventStateFailed):

    pass


class PolygonDownloadEventStateSkipped(DownloadEventStateSkipped):

    pass
