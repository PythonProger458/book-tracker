from sqlalchemy import select
from sqlalchemy.orm import Session

from models.task import TrackerORM


class TrackerRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def get_all(self) -> list[TrackerORM]:
        return self.db.scalars(select(TrackerORM)).all()

    def get_by_id(self, tracker_id: str) -> TrackerORM:
        return self.db.get(TrackerORM, tracker_id)

    def create(self, title: str, genry: str) -> TrackerORM:
        new_tracker = TrackerORM(title=title, genry=genry)
        self.db.add(new_tracker)
        return new_tracker

    def delete(self, tracker_orm: TrackerORM) -> None:
        self.db.delete(tracker_orm)
    