from pydantic import BaseModel

class RoomCreate(BaseModel):
    name: str
    room_class: str
    price: float
    description: str | None = None

class RoomRead(RoomCreate):
    id: int

    class Config:
        from_attributes = True
