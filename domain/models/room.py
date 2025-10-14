from sqlalchemy import Column, Integer, String, Float
from infrastructure.db import Base

class Room(Base):
    __tablename__ = "rooms"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    room_class = Column(String, nullable=False)
    price = Column(Float, nullable=False)
    description = Column(String)
