from sqlalchemy.orm import Session
from app.repository.user_repository import UserRepository

# ServiceImpl 层，负责处理业务逻辑，调用Repository层进行数据操作
class UserService:

    @staticmethod
    def get_user(db: Session, user_id: int):
        return UserRepository.get_user_by_id(db, user_id)