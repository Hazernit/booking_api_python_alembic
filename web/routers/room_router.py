from fastapi import APIRouter, Depends, Body
from sqlalchemy.orm import Session
from infrastructure.db import SessionLocal
from application.schemas.room_schema import RoomCreate, RoomRead
from infrastructure.repositories.room_repository import RoomRepository

router = APIRouter(prefix="/rooms", tags=["Rooms"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=RoomRead)
def create_room(room: RoomCreate, db: Session = Depends(get_db)):
    return RoomRepository(db).create_room(room)



@router.get("/", response_model=list[RoomRead])
def list_rooms(db: Session = Depends(get_db)):
    return RoomRepository(db).list_rooms()


@router.delete("/{room_id}", response_model=dict)
def delete_room(room_id: int, db: Session = Depends(get_db)):
    repo = RoomRepository(db)
    if repo.delete_room(room_id):
        return {"detail": f"Комната {room_id} удалена"}
    raise HTTPException(status_code=404, detail=f"Комната с id={room_id} не найдена")



@router.get("/{room_id}", response_model=RoomRead)
def get_room(room_id: int, db: Session = Depends(get_db)):
    room = RoomRepository(db).get_room(room_id)
    if not room:
        raise HTTPException(status_code=404, detail=f"Комната с id={room_id} не найдена")
    return room




@router.patch("/{room_id}", response_model=RoomRead)
def update_room(room_id: int, room_data: RoomCreate = Body(...), db: Session = Depends(get_db)):
    repo = RoomRepository(db)
    room = repo.get_room(room_id)
    if not room:
        raise HTTPException(status_code=404, detail=f"Комната с id={room_id} не найдена")

    room.name = room_data.name
    room.room_class = room_data.room_class
    room.price = room_data.price
    room.description = room_data.description
    db.commit()
    db.refresh(room)
    return room

