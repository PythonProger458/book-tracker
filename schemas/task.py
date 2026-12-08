from pydantic import BaseModel, ConfigDict


class TrackerSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    title: str
    genre: str


class TrackerCreateSchema(BaseModel):
    title: str
    genre: str