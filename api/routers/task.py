from fastapi import APIRouter, Depends, status, HTTPException

from api.dependencies import get_tracker_services
from schemas.task import TrackerSchema, TrackerCreateSchema
from services.task import TrackerServise, TrackerNotFound


router = APIRouter(prefix='/tracker')


@router.get('')
def read_tracker(tracker_service: TrackerServise = Depends(get_tracker_services)) -> list[TrackerSchema]:
    return tracker_service.list_tracker()


@router.post('', status_code=status.HTTP_201_CREATED)
def create_tracker(
    payload: TrackerCreateSchema,
    tracker_service: TrackerServise = Depends(get_tracker_services),
) -> TrackerSchema:
    return tracker_service.create_tracker(tracker_create=payload)


@router.delete('/{tracker_id}', status_code=status.HTTP_204_NO_CONTENT)
def delete_tracker(tracker_id: str, tracker_service: TrackerServise = Depends(get_tracker_services)) -> None:
    try:
        tracker_service.delete_tracker(tracker_id=tracker_id)
    except TrackerNotFound:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
