import os
import time
from typing import Callable, List, Optional

from historical_download.config import PRJ_NAME
from historical_download.utils.logger import get_logger


file_path_from_main_folder = __file__.split(PRJ_NAME)[-1][1:]
module_path = \
    os.path.normpath(file_path_from_main_folder[:-3]).replace(os.sep, '.')
logger = get_logger(module_path)


def retry_if_fail(
        retry_attempts: int = 4,
        max_backoff_seconds: int = 100,
        exceptions: Optional[List[type(Exception)]] = None,
) -> Callable:
    """A decorator that reruns the function when an exception is raised.

    Retry happens in an exponential-backoff way.

    Args:
        retry_attempts: The amount of retry before the first successful run.
            When [retry_attempts] < 1, no retry will be performed. Defaults
            to 4.
        max_backoff_seconds: Max amount of seconds to wait. Defaults to 100.
        exceptions: A list of exceptions that trigger the retry. If it's
            None or empty, the retry will be triggered no matter what
            exception is raised.
    """
    def outer_func(func: Callable):

        def inner_func(*args, **kwargs):
            if retry_attempts < 1:
                return func(*args, **kwargs)
            failure_count = 0
            sleep_seconds = 0.5
            exception_set = set(exceptions) if exceptions else {}
            while True:
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if exception_set and e.__class__ not in exception_set:
                        raise
                    exception = e
                    if failure_count >= retry_attempts:
                        break
                    sleep_seconds = min(2 * sleep_seconds, max_backoff_seconds)
                    failure_count += 1
                    logger.debug('Caught an exception: ' + str(e.__class__))
                    logger.debug(f'Try it again in [{sleep_seconds}] sec...')
                    time.sleep(sleep_seconds)
            raise exception

        return inner_func

    return outer_func


@retry_if_fail(
    retry_attempts=5, max_backoff_seconds=14, exceptions=[])
def haha():
    raise RuntimeError


if __name__ == '__main__':
    # x = retry_if_fail(
    #     retry_attempts=5,
    #     max_backoff_seconds=10,
    #     exceptions=[ValueError]
    # )(haha)
    #
    # x()
    haha()
