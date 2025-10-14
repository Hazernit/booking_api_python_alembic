from fastapi import FastAPI
# from web.routers import room_router, booking_router
from infrastructure.db import Base, engine
from domain.models.user import User
from web.routers import room_router, booking_router, user_router



# Создание таблиц (для теста, позже через Alembic)
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Booking API")

app.include_router(room_router.router)
app.include_router(booking_router.router)

app.include_router(user_router.router)
