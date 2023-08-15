from __future__ import annotations
from typing import Optional, Any, Dict, List

from sqlalchemy.orm import Session, declarative_base

from historical_download.utils.db.op.pg_op import PgOp

Base = declarative_base()


class BaseCRUD:

    model_class = Base

    @classmethod
    def create_one(
            cls,
            col_to_val: Dict[str, Any],
            session: Optional[Session] = None
    ) -> Base:
        is_session_provided = session is not None

        # Some columns are not supposed to be manually modified
        cols_to_ignore = {'created_at', 'updated_at', 'deprecated_at', 'id'}
        new_col_to_val = {
            k: v for k, v in col_to_val.items() if k not in cols_to_ignore
        }

        if not is_session_provided:
            engine = PgOp.get_or_create_engine()
            session = Session(engine)

        try:
            rec_obj = cls.model_class(**new_col_to_val)
            session.add(rec_obj)

            # flush to generate the record ID
            session.flush()
            session.refresh(rec_obj)

            if not is_session_provided:
                if rec_obj is not None:
                    session.expunge(rec_obj)
                session.commit()

            return rec_obj
        finally:
            if not is_session_provided:
                session.close()

    @classmethod
    def create_many(
            cls,
            col_to_val_list: List[Dict[str, Any]],
            session: Optional[Session] = None
    ) -> List[Base]:
        if not col_to_val_list:
            return []

        is_session_provided = session is not None
        if not is_session_provided:
            engine = PgOp.get_or_create_engine()
            session = Session(engine)

        rec_objs = []

        try:
            for col_to_val in col_to_val_list:
                rec_obj = cls.create_one(col_to_val, session)
                rec_objs.append(rec_obj)

            if not is_session_provided:
                if rec_objs:
                    for rec_obj in rec_objs:
                        session.expunge(rec_obj)
                session.commit()
            return rec_objs
        finally:
            if not is_session_provided:
                session.close()

    @classmethod
    def read_one(
            cls,
            rec_id: int,
            session: Optional[Session] = None,
            is_expunge: bool = True,
    ) -> Optional[BaseCRUD.model_class]:
        is_session_provided = session is not None
        if not is_session_provided:
            engine = PgOp.get_or_create_engine()
            session = Session(engine)
        try:
            rec = session.query(cls.model_class) \
                .filter(cls.model_class.id == rec_id).limit(1).one_or_none()
            # if rec is not None and is_expunge:
            #     session.expunge(rec)
            return rec
        finally:
            if not is_session_provided:
                session.close()

    @classmethod
    def read_many(
            cls,
            rec_ids: List[int],
            session: Optional[Session] = None,
            is_expunge: bool = True,
    ) -> Optional[BaseCRUD.model_class]:
        is_session_provided = session is not None
        if not is_session_provided:
            engine = PgOp.get_or_create_engine()
            session = Session(engine)
        try:
            recs = session.query(cls.model_class) \
                .filter(cls.model_class.id.in_(rec_ids)) \
                .all()
            # if recs and is_expunge:
            #     for rec in recs:
            #         session.expunge(rec)
            return recs
        finally:
            if not is_session_provided:
                session.close()

    @classmethod
    def update_one(
            cls,
            rec_id: int,
            col_to_val: Dict[str, Any],
            session: Optional[Session] = None
    ) -> None:
        is_session_provided = session is not None

        # Some columns are not supposed to be manually modified
        cols_to_ignore = {'created_at', 'updated_at', 'deprecated_at', 'id'}
        new_col_to_val = {
            k: v for k, v in col_to_val.items() if k not in cols_to_ignore
        }

        if not is_session_provided:
            engine = PgOp.get_or_create_engine()
            session = Session(engine)
        try:
            session.query(cls.model_class) \
                .filter(cls.model_class.id == rec_id) \
                .update(new_col_to_val)
        finally:
            if not is_session_provided:
                session.commit()
                session.close()

    @classmethod
    def update_many(
            cls,
            rec_ids: List[int],
            col_to_val_list: List[Dict[str, Any]],
            session: Optional[Session] = None
    ) -> None:
        """
        Args:
            rec_ids: Record IDs.
            col_to_val_list: A list of column-to-value dict that represents
                the column and value to update. Each dict corresponds to
                a record ID in [rec_ids] with the same index.
            session: SQLAlchemy session.

        Returns:
            None.
        """
        if not rec_ids:
            return

        assert len(rec_ids) == len(col_to_val_list)

        is_session_provided = session is not None

        if not is_session_provided:
            engine = PgOp.get_or_create_engine()
            session = Session(engine)
        try:
            for rec_id, col_to_val in zip(rec_ids, col_to_val_list):
                cls.update_one(rec_id, col_to_val, session)
        finally:
            if not is_session_provided:
                session.commit()
                session.close()

    @classmethod
    def delete_one(
            cls,
            rec_id: int,
            session: Optional[Session] = None,
    ) -> None:
        is_session_provided = session is not None
        if not is_session_provided:
            engine = PgOp.get_or_create_engine()
            session = Session(engine)
        try:
            session.query(cls.model_class) \
                .filter(cls.model_class.id == rec_id).delete()
        finally:
            if not is_session_provided:
                session.commit()
                session.close()

    @classmethod
    def delete_many(
            cls,
            rec_ids: List[int],
            session: Optional[Session] = None,
    ) -> None:
        is_session_provided = session is not None
        if not is_session_provided:
            engine = PgOp.get_or_create_engine()
            session = Session(engine)
        try:
            session.query(cls.model_class) \
                .filter(cls.model_class.id.in_(rec_ids)) \
                .delete()
        finally:
            if not is_session_provided:
                session.commit()
                session.close()
