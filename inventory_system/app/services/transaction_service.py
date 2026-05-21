""" 
// TRANSACTION RELATED SERIVICES
// 1. CREATE TRANSACTION
// 2. DELETE TRANSACTION
"""
from datetime import datetime
from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.models.item import Item
from app.models.transaction import Transaction
from app.schemas.transaction import TransactionCreate

class TransactionService:
    @staticmethod
    def create_transaction(db: Session, payload: TransactionCreate, username: str):
        if payload.action_type not in ("Receive", "Issue"):
            raise HTTPException(status_code=400, detail="action_type must be 'Receive' or 'Issue'")
        
        it = db.query(Item).filter(Item.item_id == payload.item_id).first()
        if not it:
            raise HTTPException(status_code=404, detail="Item not found")
            
        if payload.action_type == "Receive":
            it.quantity_in_stock += int(payload.quantity)
        else:
            if it.quantity_in_stock < int(payload.quantity):
                raise HTTPException(status_code=400, detail=f"Not enough stock: have {it.quantity_in_stock}")
            it.quantity_in_stock -= int(payload.quantity)
            
        db.add(it)
        db.commit()

        txn = Transaction(
            item_id=payload.item_id,
            action_type=payload.action_type,
            quantity=int(payload.quantity),
            issued_to=payload.issued_to,
            branch=payload.branch,
            from_location=payload.from_location,
            note=payload.note,
            created_by=username,
            date=payload.date or datetime.utcnow().isoformat()
        )
        db.add(txn)
        db.commit()
        return txn

    @staticmethod
    def delete_transaction(db: Session, transaction_id: int):
        txn = db.query(Transaction).filter(Transaction.id == transaction_id).first()
        if not txn:
            raise HTTPException(status_code=404, detail="Transaction not found")
        
        item = db.query(Item).filter(Item.item_id == txn.item_id).first()
        if not item:
            raise HTTPException(status_code=404, detail="Related item not found")
        
        if txn.action_type == "Receive":
            item.quantity_in_stock = max(0, item.quantity_in_stock - txn.quantity)
        elif txn.action_type == "Issue":
            item.quantity_in_stock += txn.quantity
            
        db.add(item)
        db.delete(txn)
        db.commit()
