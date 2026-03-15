from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.service.user_service import UserService
from fastapi import APIRouter
from app.common.response import Result
from app.common.exception import BusinessException

router = APIRouter(prefix="/users", tags=["User"])



@router.get("/{id}")
def get_user(id: int, db: Session = Depends(get_db)):
    if id != 1:
        raise BusinessException("用户不存在")
    user = UserService.get_user(db, id)
    return Result.success(user)