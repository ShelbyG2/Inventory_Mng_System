"""
// SERVICE TO AUTHENTICATE USERS
"""

from sqlalchemy.orm import Session
from app.models.user import User
from app.core.security import verify_password

class AuthService:
    @staticmethod
    def get_user(db: Session, username: str) -> User:
        return db.query(User).filter(User.username == username).first()

    @staticmethod
    def authenticate_user(db: Session, username: str, password: str) -> User:
        user = AuthService.get_user(db, username)
        if not user or not verify_password(password, user.hashed_password):
            return None
        return user
