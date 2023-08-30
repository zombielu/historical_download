import os

from dotenv import load_dotenv

from historical_download.config import DOT_ENV_PATH, PRJ_NAME
from historical_download.utils.logger import get_logger


file_path_from_main_folder = __file__.split(PRJ_NAME)[-1][1:]
module_path = \
    os.path.normpath(file_path_from_main_folder[:-3]).replace(os.sep, '.')
logger = get_logger(module_path)


class SecretProperties(type):

    is_env_loaded = False

    def __load_dot_env(cls) -> None:
        if cls.is_env_loaded:
            return

        if DOT_ENV_PATH:
            load_dotenv(DOT_ENV_PATH)
            cls.is_env_loaded = True
            logger.info('Secret ENV variables are loaded from the env file.')
        else:
            logger.warning('No env file is found.')

    @property
    def pg_host(cls):
        cls.__load_dot_env()
        return os.getenv('PG_HOST')

    @property
    def pg_port(cls):
        cls.__load_dot_env()
        return os.getenv('PG_PORT')

    @property
    def pg_username(cls):
        cls.__load_dot_env()
        return os.getenv('PG_USERNAME')

    @property
    def pg_password(cls):
        cls.__load_dot_env()
        return os.getenv('PG_PASSWORD')

    @property
    def pg_database(cls):
        cls.__load_dot_env()
        return os.getenv('PG_DATABASE')

    @property
    def stage(cls):
        cls.__load_dot_env()
        return os.getenv('STAGE')

    @property
    def schema_name_polygon(cls):
        cls.__load_dot_env()
        return os.getenv('SCHEMA_NAME_POLYGON')

    @property
    def polygon_api_key(cls):
        cls.__load_dot_env()
        return os.getenv('POLYGON_API_KEY')

    @property
    def table_name_polygon_agg_1_minute(cls):
        cls.__load_dot_env()
        return os.getenv('TABLE_NAME_POLYGON_AGG_1_MINUTE')

    @property
    def schema_name_info(cls):
        cls.__load_dot_env()
        return os.getenv('SCHEMA_NAME_INFO')

    @property
    def schema_name_event(cls):
        cls.__load_dot_env()
        return os.getenv('SCHEMA_NAME_EVENT')

    @property
    def table_name_polygon_ticker_to_tag(cls):
        cls.__load_dot_env()
        return os.getenv('TABLE_NAME_POLYGON_TICKER_TO_TAG')

    @property
    def table_name_event_download_event(cls):
        cls.__load_dot_env()
        return os.getenv('TABLE_NAME_EVENT_DOWNLOAD_EVENT')

    @property
    def table_name_info_ticker(cls):
        cls.__load_dot_env()
        return os.getenv('TABLE_NAME_INFO_TICKER')

    @property
    def table_name_info_ticker_to_tag(cls):
        cls.__load_dot_env()
        return os.getenv('TABLE_NAME_INFO_TICKER_TO_TAG')

    @property
    def aws_access_key_id(cls):
        cls.__load_dot_env()
        return os.getenv('AWS_ACCESS_KEY_ID')

    @property
    def aws_secret_access_key(cls):
        cls.__load_dot_env()
        return os.getenv('AWS_SECRET_ACCESS_KEY')

    @property
    def aws_default_region(cls):
        cls.__load_dot_env()
        return os.getenv('AWS_DEFAULT_REGION')

    @property
    def s3_uri_zeeon_polygon_data(cls):
        cls.__load_dot_env()
        return os.getenv('S3_URI_ZEEON_POLYGON_DATA')


class Secret(metaclass=SecretProperties):
    """Environment variables are stored as static variables in this class."""
    pass


def property_generation_helper(env_var_name: str) -> str:
    """Generate a property function in class [SecretProperties]."""
    env_var_name_lower = env_var_name.lower()
    env_var_name_upper = env_var_name.upper()

    return f"""
        @property
        def {env_var_name_lower}(cls):
            cls.__load_dot_env()
            return os.getenv('{env_var_name_upper}')
    """


if __name__ == '__main__':
    x = property_generation_helper('S3_URI_ZEEON_POLYGON_DATA')
    print(x)
