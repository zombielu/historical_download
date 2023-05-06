import datetime

from sqlalchemy.dialects.postgresql import BIGINT, BOOLEAN, VARCHAR, \
    TIMESTAMP, INTEGER, TEXT, JSONB, ARRAY
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column

from data_hub_v3.config import PG_DEFAULT_SCHEMA_NAME_V3, \
    TABLE_NAME_HUB_META_V3

Base = declarative_base()


class HubMetaV3(Base):

    __tablename__ = TABLE_NAME_HUB_META_V3
    __table_args__ = ({'schema': PG_DEFAULT_SCHEMA_NAME_V3})

    id = Column(BIGINT, primary_key=True, nullable=False, autoincrement=True)
    stage = Column(TEXT, nullable=False, default='dev')
    whitelabel = Column(INTEGER, nullable=False)
    customer = Column(INTEGER, nullable=False)
    type = Column(TEXT, nullable=False)
    sub_type = Column(TEXT)
    name = Column(VARCHAR(128), nullable=False)
    tags = Column(JSONB)
    auth = Column(JSONB)
    config = Column(JSONB)
    deprecated_configs = Column(JSONB)
    set_id = Column(BIGINT)
    is_auth_encrypted = Column(BOOLEAN, default=False)
    is_eq_data = Column(BOOLEAN, nullable=False, default=False)
    is_ql_readable = Column(BOOLEAN, nullable=False, default=False)
    is_read_only = Column(BOOLEAN, nullable=False, default=False)
    is_ready = Column(BOOLEAN, nullable=False, default=False)
    is_locked = Column(BOOLEAN, nullable=False, default=False)
    allow_read_whitelabels = Column(ARRAY(INTEGER))
    allow_read_customers = Column(ARRAY(INTEGER))
    created_at = Column(TIMESTAMP, default=datetime.datetime.utcnow())
    updated_at = Column(TIMESTAMP)
    deprecated_at = Column(TIMESTAMP)
    last_synced_at = Column(TIMESTAMP)
    is_deprecated = Column(BOOLEAN, default=False)
    info = Column(JSONB)
