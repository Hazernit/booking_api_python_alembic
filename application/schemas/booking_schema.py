from pydantic import BaseModel

class BookingCreate(BaseModel):
    user_id: int
    room_id: int

class BookingRead(BookingCreate):
    id: int

    class Config:
        from_attributes = True
