from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.dependence import get_db, get_cur_user
from app.models import User
from app.schemas import UserRequests, UserResponse
from app.service import users as users_service

router = APIRouter()


@router.post("/users", response_model = UserResponse)
def create_user(payload: UserRequests, db: Session = Depends(get_db)):
    return users_service.create_user(db, payload.login)

@router.get("/users/me", response_model = UserResponse)
def get_current_user(current_user: User = Depends(get_cur_user)):
    return UserResponse.model_validate(current_user)


