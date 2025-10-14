from pydantic import BaseModel, EmailStr

class UserCreate(BaseModel):
    name: str
    email: str

class UserRead(UserCreate):
    id: int

    class Config:
        from_attributes = True
