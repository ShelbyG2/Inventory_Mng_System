from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.item import Item
from app.models.user import User
from app.schemas.item import ItemCreate, ItemOut, ItemUpdate
from app.dependencies.auth import get_current_user
from app.services.item_service import ItemService

router = APIRouter(tags=["Items"])

@router.post("/items", response_model=ItemOut)
def add_item_endpoint(item: ItemCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return ItemService.create_or_receive_item(db, item, current_user.username)

@router.get("/items", response_model=List[ItemOut])
def list_items(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return db.query(Item).order_by(Item.item_id).all()

@router.get("/items/{item_id}", response_model=ItemOut)
def get_item_endpoint(item_id: str, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    it = db.query(Item).filter(Item.item_id == item_id).first()
    if not it:
        raise HTTPException(status_code=404, detail="Item not found")
    return it

@router.put("/items/{item_id}", response_model=ItemOut)
def update_item_endpoint(item_id: str, payload: ItemUpdate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return ItemService.update_item(db, item_id, payload)

@router.delete("/items/{item_id}")
def delete_item_endpoint(item_id: str, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    if current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Only admin can delete items")
    ItemService.delete_item(db, item_id)
    return {"detail": f"Item {item_id} deleted successfully"}