from typing import Dict, Any

from sqlalchemy.orm import declarative_base
from sqlalchemy import inspect

Base = declarative_base()


class MyBase(Base):

    def as_dict(self) -> Dict[str, Any]:
        return {c.key: getattr(self, c.key)
                for c in inspect(self).mapper.column_attrs}
