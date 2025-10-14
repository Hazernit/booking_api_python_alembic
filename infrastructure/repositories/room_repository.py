from sqlalchemy.orm import Session
from domain.models.room import Room
from application.schemas.room_schema import RoomCreate

class RoomRepository:
    def __init__(self, db: Session):
        self.db = db

    def create_room(self, room_data: RoomCreate) -> Room:
        room = Room(
            name=room_data.name,
            room_class=room_data.room_class,
            price=room_data.price,
            description=room_data.description
        )
        self.db.add(room)
        self.db.commit()
        self.db.refresh(room)
        return room

    def get_room(self, room_id: int) -> Room | None:
        return self.db.query(Room).filter(Room.id == room_id).first()

    def list_rooms(self) -> list[Room]:
        return self.db.query(Room).all()

    def delete_room(self, room_id: int) -> bool:
        room = self.get_room(room_id)
        if room:
            self.db.delete(room)
            self.db.commit()
            return True
        return False
