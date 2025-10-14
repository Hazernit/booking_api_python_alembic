from sqlalchemy.orm import Session
from infrastructure.repositories.booking_repository import BookingRepository
from infrastructure.repositories.room_repository import RoomRepository
from application.schemas.booking_schema import BookingCreate
from domain.models.booking import Booking
from infrastructure.repositories.user_repository import UserRepository

class BookingService:
    def __init__(self, db: Session):
        self.db = db
        self.booking_repo = BookingRepository(db)
        self.room_repo = RoomRepository(db)
        self.user_repo = UserRepository(db)  # добавляем репозиторий пользователей

    def create_booking(self, booking_data: BookingCreate) -> Booking:

        # Проверка существования комнаты
        room = self.room_repo.get_room(booking_data.room_id)
        if not room:
            raise ValueError(f"Комната с id={booking_data.room_id} не существует")

        # Проверка существования пользователя
        user = self.user_repo.get_user(booking_data.user_id)
        if not user:
            raise ValueError(f"Пользователь с id={booking_data.user_id} не существует")

        # Проверка, забронирована ли комната
        existing = self.booking_repo.get_booking_by_room(booking_data.room_id)
        if existing:
            raise ValueError(f"Комната с id={booking_data.room_id} уже забронирована")

        # # Проверка, забронирована ли комната
        # existing = self.booking_repo.get_booking_by_room(booking_data.room_id)
        # if existing:
        #     raise ValueError("Комната уже забронирована другим пользователем")

        # Создание брони
        return self.booking_repo.create_booking(booking_data)

    def get_booking(self, booking_id: int) -> Booking | None:
        return self.booking_repo.get_booking(booking_id)

    def list_bookings(self) -> list[Booking]:
        return self.booking_repo.list_bookings()
