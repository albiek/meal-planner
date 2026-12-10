"""SQLAlchemy models.

Phase 1 keeps only the pieces needed for the foundation: a small key/value
setting store used for the household password and login throttling.
Later phases extend this module with household members, ingredients,
recipes, plan slots and so on.
"""
from datetime import datetime, timezone

from sqlalchemy import DateTime, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app import Base


class Setting(Base):
    __tablename__ = "settings"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    key: Mapped[str] = mapped_column(String(128), unique=True, nullable=False)
    value: Mapped[str] = mapped_column(Text, nullable=False, default="")
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, default=lambda: datetime.now(timezone.utc)
    )

    def __repr__(self) -> str:
        return f"<Setting {self.key!r}>"


def get_setting(session, key, default=None):
    row = session.query(Setting).filter_by(key=key).one_or_none()
    return row.value if row is not None else default


def set_setting(session, key, value):
    row = session.query(Setting).filter_by(key=key).one_or_none()
    if row is None:
        row = Setting(key=key, value=str(value))
        session.add(row)
    else:
        row.value = str(value)
        row.updated_at = datetime.now(timezone.utc)
    session.commit()
    return row
