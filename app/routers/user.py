from fastapi import APIRouter, Depends, HTTPException
from app.database import get_db
from sqlalchemy.orm import Session
from sqlalchemy import select
from app.models.user import User
from app.schemas.user import UserCreate, UserResponse


router = APIRouter(tags=["user"])

@router.get("/health")
def user_check():
    return {"message": "'/user' works"}

#get all users from the db
@router.get("/")
def get_users(db: Session = Depends(get_db)):
    return db.scalars(select(User)).all()

#get user by id
@router.get("/{user_id}", response_model=UserResponse, response_model_exclude_none=True)
def get_user_by_id(user_id: int, db: Session = Depends(get_db)):
    user = db.get(User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

#create new user
@router.post("/", response_model=UserResponse, response_model_exclude_none=True)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    username_taken = db.scalars(select(User).where(User.name == user.name)).first()
    if username_taken:
        raise HTTPException(status_code=400, detail="Username already taken")
    new_user = User(**user.model_dump())
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

#delete user by id
@router.delete("/{user_id}")
def delete_user_by_id(user_id: int, db: Session = Depends(get_db)):
    user = db.get(User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    db.delete(user)
    db.commit()
    return {"message": "User deleted successfully"}     
    return {"message": f"Delete by id {element_id} works!"}

#update element by id
@router.put("/{element_id}")
def update_by_id(element_id: int):
    return {"message": f"Update by id {element_id} works!"}