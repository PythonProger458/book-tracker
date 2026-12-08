from fastapi import Depends
from sqlalchemy.orm import Session
from db.session import get_db
from services.task import TrackerServise


def get_tracker_services(db: Session = Depends(get_db)):
    return TrackerServise(db)