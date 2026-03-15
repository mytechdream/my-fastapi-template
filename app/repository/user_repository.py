from sqlalchemy.orm import Session
from app.models.user_model import User

# 类似Mapper层，负责与数据库进行交互，执行CRUD操作
class UserRepository:

    @staticmethod
    def get_user_by_id(db: Session, user_id: int):
        return db.query(User).filter(User.id == user_id).first()