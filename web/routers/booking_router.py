from fastapi import APIRouter, Depends, HTTPException, Body
from sqlalchemy.orm import Session
from infrastructure.db import SessionLocal
from application.schemas.booking_schema import BookingCreate, BookingRead
from application.services.booking_service import BookingService

router = APIRouter(prefix="/bookings", tags=["Bookings"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=BookingRead)
def create_booking(booking: BookingCreate, db: Session = Depends(get_db)):
    service = BookingService(db)
    try:
        return service.create_booking(booking)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/{booking_id}", response_model=BookingRead)
def get_booking(booking_id: int, db: Session = Depends(get_db)):
    service = BookingService(db)
    booking = service.get_booking(booking_id)
    if not booking:
        raise HTTPException(status_code=404, detail="Бронирование не найдено")
    return booking


@router.get("/", response_model=list[BookingRead])
def list_bookings(db: Session = Depends(get_db)):
    service = BookingService(db)
    return service.list_bookings()

@router.delete("/{booking_id}", response_model=dict)
def delete_booking(booking_id: int, db: Session = Depends(get_db)):
    service = BookingService(db)
    booking = service.get_booking(booking_id)
    if not booking:
        raise HTTPException(status_code=404, detail="Бронирование не найдено")
    service.booking_repo.db.delete(booking)
    service.booking_repo.db.commit()
    return {"detail": f"Бронирование {booking_id} удалено"}





@router.patch("/{booking_id}", response_model=BookingRead)
def update_booking(booking_id: int, booking_data: BookingCreate = Body(...), db: Session = Depends(get_db)):
    service = BookingService(db)
    booking = service.get_booking(booking_id)
    if not booking:
        raise HTTPException(status_code=404, detail=f"Бронирование с id={booking_id} не найдено")

    # Проверка существования комнаты и пользователя, и свободна ли комната
    try:
        booking.user_id = booking_data.user_id
        booking.room_id = booking_data.room_id
        db.commit()
        db.refresh(booking)
        return booking
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
