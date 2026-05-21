""" ALL USER RELATED TRANSACTIONS """
from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.security import get_password_hash
from app.models.user import User
from app.schemas.user import UserCreate, UserOut
from app.dependencies.auth import get_admin_user, get_current_user
from app.services.auth_service import AuthService

router = APIRouter(tags=["User Management"])

"""CREATE A USER ENDPOINT"""
@router.post("/users", response_model=UserOut)
def create_user(user_in: UserCreate, db: Session = Depends(get_db), admin: User = Depends(get_admin_user)):
    if AuthService.get_user(db, user_in.username):
        raise HTTPException(status_code=400, detail="User already exists")
    user = User(username=user_in.username, hashed_password=get_password_hash(user_in.password), role=user_in.role)
    db.add(user)
    db.commit()
    return user

""" LIST ALL CREATED USERS ENDPOINT """
@router.get("/users", response_model=List[UserOut])
def list_users(db: Session = Depends(get_db), admin: User = Depends(get_admin_user)):
    return db.query(User).order_by(User.username).all()

"""DELETE A PARTICULAR USER ENDPOINT"""
@router.delete("/users/{username}")
def delete_user(username: str, db: Session = Depends(get_db), admin: User = Depends(get_admin_user)):
    if username == admin.username:
        raise HTTPException(status_code=400, detail="Cannot delete your own account")
    user = db.query(User).filter(User.username == username).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    db.delete(user)
    db.commit()
    return {"detail": f"User {username} deleted successfully"}

""" UPDATE USER ROLES (ADMIN -> USER) OR (USER -> ADMIN) ENDPOINT"""
@router.put("/users/{username}/role")
def update_user_role(username: str, role_update: dict, db: Session = Depends(get_db), admin: User = Depends(get_admin_user)):
    if username == admin.username:
        raise HTTPException(status_code=400, detail="Cannot change your own role")
    user = db.query(User).filter(User.username == username).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    if role_update.get("role") not in ["admin", "user"]:
        raise HTTPException(status_code=400, detail="Role must be 'admin' or 'user'")
    user.role = role_update["role"]
    db.commit()
    return {"detail": f"User {username} role updated to {role_update['role']}"}

""" READ PROFILE DATA ENDPOINT"""
@router.get("/me", response_model=UserOut)
def read_me(current_user: User = Depends(get_current_user)):
    return current_user
