""" SEARCH INVENTORY ITEM ENDPOINTS """
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.item import Item
from app.models.user import User
from app.dependencies.auth import get_current_user

router = APIRouter(tags=["Search Engine"])

"""SEARCH PARTICULAR ITEM ENDPOINT"""
@router.get("/search")
def search(q: str, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    rows = db.query(Item).filter((Item.item_id == q) | (Item.item_name.ilike(f"%{q}%"))).all()
    return [{"item_id": r.item_id, "item_name": r.item_name, "quantity_in_stock": r.quantity_in_stock, "min_stock": r.min_stock, "unit_cost": r.unit_cost, "date_received": r.date_received} for r in rows]

"""RETRURN ITEMS/INVENTORIES IN LOW STOCK"""
@router.get("/low_stock")
def low_stock(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    rows = db.query(Item).filter(Item.quantity_in_stock <= Item.min_stock).order_by(Item.item_id).all()
    return [{"item_id": r.item_id, "item_name": r.item_name, "quantity_in_stock": r.quantity_in_stock, "min_stock": r.min_stock} for r in rows]
