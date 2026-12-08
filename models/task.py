from sqlalchemy.orm import Mapped

from .base import Base


class TrackerORM(Base):
    __tablename__ = 'book_tracker_table'

    title: Mapped[str]
    genre: Mapped[str]
