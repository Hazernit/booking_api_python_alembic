from fastapi import APIRouter, Depends, HTTPException, Body
from sqlalchemy.orm import Session
from infrastructure.db import SessionLocal
from application.schemas.user_schema import UserCreate, UserRead
from infrastructure.repositories.user_repository import UserRepository

router = APIRouter(prefix="/users", tags=["Users"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=UserRead)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    repo = UserRepository(db)
    return repo.create_user(user)

@router.get("/{user_id}", response_model=UserRead)
def get_user(user_id: int, db: Session = Depends(get_db)):
    repo = UserRepository(db)
    user = repo.get_user(user_id)
    if not user:
        raise HTTPException(status_code=404, detail=f"Пользователь с id={user_id} не найден")
    return user
#____________________________________



@router.post("/", response_model=UserRead)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    return UserRepository(db).create_user(user)

@router.get("/", response_model=list[UserRead])
def list_users(db: Session = Depends(get_db)):
    return UserRepository(db).list_users()

@router.get("/{user_id}", response_model=UserRead)
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = UserRepository(db).get_user(user_id)
    if not user:
        raise HTTPException(status_code=404, detail=f"Пользователь с id={user_id} не найден")
    return user

@router.delete("/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    success = UserRepository(db).delete_user(user_id)
    if not success:
        raise HTTPException(status_code=404, detail=f"Пользователь с id={user_id} не найден")
    return {"detail": f"Пользователь {user_id} удалён"}





@router.patch("/{user_id}", response_model=UserRead)
def update_user(user_id: int, user_data: UserCreate = Body(...), db: Session = Depends(get_db)):
    repo = UserRepository(db)
    user = repo.get_user(user_id)
    if not user:
        raise HTTPException(status_code=404, detail=f"Пользователь с id={user_id} не найден")

    # Обновление полей
    user.name = user_data.name
    user.email = user_data.email
    db.commit()
    db.refresh(user)
    return user

