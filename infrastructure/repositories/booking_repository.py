from sqlalchemy.orm import Session
from domain.models.booking import Booking
from application.schemas.booking_schema import BookingCreate

class BookingRepository:
    def __init__(self, db: Session):
        self.db = db

    def create_booking(self, booking_data: BookingCreate) -> Booking:
        booking = Booking(
            user_id=booking_data.user_id,
            room_id=booking_data.room_id
        )
        self.db.add(booking)
        self.db.commit()
        self.db.refresh(booking)
        return booking

    def get_booking_by_room(self, room_id: int) -> Booking | None:
        return self.db.query(Booking).filter(Booking.room_id == room_id).first()

    def get_booking(self, booking_id: int) -> Booking | None:
        return self.db.query(Booking).filter(Booking.id == booking_id).first()

    def list_bookings(self) -> list[Booking]:
        return self.db.query(Booking).all()
