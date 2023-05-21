from typing import Dict, Any

from sqlalchemy import inspect


class MyBase:

    def as_dict(self) -> Dict[str, Any]:
        return {c.key: getattr(self, c.key)
                for c in inspect(self).mapper.column_attrs}
