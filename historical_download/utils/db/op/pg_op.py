from typing import Optional

import sqlalchemy
from sqlalchemy.engine import Engine

from historical_download.config import DB_POOL_SIZE
from historical_download.utils.secret import Secret


class PgOp:

    _engine = None
    _engine_pool_size = DB_POOL_SIZE

    @classmethod
    def set_pool_size(cls, size: int) -> None:
        cls._engine_pool_size = size

    @classmethod
    def get_or_create_engine(
            cls,
            host: Optional[str] = None,
            port: Optional[int] = None,
            username: Optional[str] = None,
            password: Optional[str] = None,
            database: Optional[str] = None,
    ) -> Engine:
        """Create a sqlalchemy engine.

        Note: If the parameter is not provided, the function will get the
            default parameter from the system environment via class [Secret].
        """
        if cls._engine:
            return cls._engine

        host = host or Secret.pg_host
        port = port or int(Secret.pg_port)
        username = username or Secret.pg_username
        password = password or Secret.pg_password
        database = database or Secret.pg_database

        conn_url = sqlalchemy.URL.create(
            'postgresql+psycopg2',
            username=username,
            password=password,
            host=host,
            port=port,
            database=database,
        )

        cls._engine = sqlalchemy.create_engine(
            conn_url,
            pool_size=cls._engine_pool_size,
            connect_args={'connect_timeout': 3600 * 24}
        )
        return cls._engine

    @classmethod
    def set_engine(cls, engine: Engine) -> None:
        cls._engine = engine
