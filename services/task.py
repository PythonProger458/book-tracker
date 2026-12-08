from sqlalchemy.orm import Session

from core.config import get_settings
from cache.redis import RedisCacheBackend
from repositories.task import TrackerRepository
from schemas.task import TrackerSchema, TrackerCreateSchema


settings = get_settings()


class TrackerNotFound(Exception):
    """Tracker not found"""


class TrackerServise:
    def __init__(self,
        db: Session,
    ) -> None:
        self.db = db
        self.tracker_repository = TrackerRepository(db)
        self.cache = RedisCacheBackend(settings.redis_url, settings.cache_ttl_second)

    def list_tracker(self) -> list[TrackerSchema]:
        cache_tracker = self.cache.get(settings.cache_ttl_second)
        if cache_tracker is not None:
            print('Получение списка задач по кешу')
            return cache_tracker

        tracker_orm = self.tracker_repository.get_all()


        tracker_read = [TrackerSchema.model_validate(tracker) for tracker in tracker_orm]
        tracker_for_cache = [tracker.model_dump() for tracker in tracker_orm]
        self.cache.set(settings.cache_tracker_key, tracker_for_cache)

        return tracker_read

    def create_tracker(self, tracker_create: TrackerCreateSchema) -> TrackerSchema:

        self.cache.delete(settings.cache_tracker_key)

        tracker_orm = self.tracker_repository.create(title=tracker_create.title, genry=tracker_create.genry)
        self.db.commit()
        return TrackerSchema.model_validate(tracker_orm)

    def delete_movie(self, tracker_id: str) -> TrackerSchema:

        self.cache.delete(settings.cache_tracker_key)

        tracker_for_delete = self.tracker_repository.get_by_id(tracker_id=tracker_id)
        if not tracker_for_delete:
            raise TrackerNotFound('TrackerNotFound')

        self.tracker_repository.delete(tracker_for_delete)
        self.db.commit()

        return TrackerSchema.model_validate(tracker_for_delete)