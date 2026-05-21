"""
// ITEM RELATED SERVICES
// 1. CREATE ITEM
// 2. UPDATE ITEM
// 3. DELETE ITEM
"""
from datetime import datetime
from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.models.item import Item
from app.models.transaction import Transaction
from app.schemas.item import ItemCreate, ItemUpdate

class ItemService:
    """ CREATE OR RECIEVE AN ITEM"""
    @staticmethod
    def create_or_receive_item(db: Session, item_in: ItemCreate, username: str):
        existing = db.query(Item).filter(Item.item_id == item_in.item_id).first()
        if existing:
            existing.item_name = item_in.item_name or existing.item_name
            existing.unit_cost = item_in.unit_cost or existing.unit_cost
            existing.min_stock = item_in.min_stock or existing.min_stock
            existing.date_received = item_in.date_received or existing.date_received
            existing.quantity_in_stock += int(item_in.quantity)
            db.add(existing)
            db.commit()

            txn = Transaction(
                item_id=item_in.item_id, action_type="Receive", quantity=int(item_in.quantity),
                created_by=username, date=item_in.date_received or datetime.utcnow().isoformat(),
                note="Auto-receive via POST /items"
            )
            db.add(txn)
            db.commit()
            return existing

        new_item = Item(
            item_id=item_in.item_id, item_name=item_in.item_name, unit_cost=float(item_in.unit_cost),
            quantity_in_stock=int(item_in.quantity), min_stock=int(item_in.min_stock),
            date_received=item_in.date_received
        )
        db.add(new_item)
        db.commit()

        txn = Transaction(
            item_id=item_in.item_id, action_type="Receive", quantity=int(item_in.quantity),
            created_by=username, date=item_in.date_received or datetime.utcnow().isoformat(),
            note="Initial create"
        )
        db.add(txn)
        db.commit()
        return new_item
    
    """UPDATE A PARTICULAR ITEM DETAILS"""
    @staticmethod
    def update_item(db: Session, item_id: str, payload: ItemUpdate):
        it = db.query(Item).filter(Item.item_id == item_id).first()
        if not it:
            raise HTTPException(status_code=404, detail="Item not found")
        if payload.item_name is not None: it.item_name = payload.item_name
        if payload.unit_cost is not None: it.unit_cost = float(payload.unit_cost)
        if payload.quantity is not None: it.quantity_in_stock = int(payload.quantity)
        if payload.min_stock is not None: it.min_stock = int(payload.min_stock)
        if payload.date_received is not None: it.date_received = payload.date_received
        db.add(it)
        db.commit()
        return it
    
    """ DELETE A PARTICULAR ITEM"""
    @staticmethod
    def delete_item(db: Session, item_id: str):
        it = db.query(Item).filter(Item.item_id == item_id).first()
        if not it:
            raise HTTPException(status_code=404, detail="Item not found")
        
        txns = db.query(Transaction).filter(Transaction.item_id == item_id).first()
        if txns:
            txn_count = db.query(Transaction).filter(Transaction.item_id == item_id).count()
            raise HTTPException(
                status_code=400, 
                detail=f"Cannot delete item with {txn_count} existing transactions. Delete transactions first."
            )
        db.delete(it)
        db.commit()
