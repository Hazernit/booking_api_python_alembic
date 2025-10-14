from sqlalchemy.orm import Session
from domain.models.user import User
from application.schemas.user_schema import UserCreate

class UserRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_user(self, user_id: int) -> User | None:
        return self.db.query(User).filter(User.id == user_id).first()

    def create_user(self, user_data: UserCreate) -> User:
        user = User(name=user_data.name, email=user_data.email)
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        return user




    def list_users(self) -> list[User]:
        return self.db.query(User).all()

    def delete_user(self, user_id: int) -> bool:
        user = self.get_user(user_id)
        if user:
            self.db.delete(user)
            self.db.commit()
            return True
        return False

