""" TRANSACTION RELATED ROUTERS"""

from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.transaction import Transaction
from app.models.user import User
from app.schemas.transaction import TransactionCreate, TransactionOut
from app.dependencies.auth import get_current_user
from app.services.transaction_service import TransactionService

router = APIRouter(tags=["Transactions"])

"""CREATE A TRANSACTION"""
@router.post("/transactions", response_model=TransactionOut)
def create_transaction(payload: TransactionCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return TransactionService.create_transaction(db, payload, current_user.username)

"""RETRIEVE/LIST ALL TRANSACTIONS"""
@router.get("/transactions", response_model=List[TransactionOut])
def list_transactions(limit: Optional[int] = None, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    q = db.query(Transaction).order_by(Transaction.date.desc())
    if limit:
        q = q.limit(int(limit))
    return q.all()

"""RETRIEVE TRANSACTION OF A SINGLE ITEM"""
@router.get("/transactions/{item_id}", response_model=List[TransactionOut])
def transactions_for_item(item_id: str, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return db.query(Transaction).filter(Transaction.item_id == item_id).order_by(Transaction.date.desc()).all()

"""DELETE A TRANSACTION"""
@router.delete("/transactions/{transaction_id}")
def delete_transaction(transaction_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    if current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Only admin can delete transactions")
    TransactionService.delete_transaction(db, transaction_id)
    return {"detail": f"Transaction {transaction_id} deleted successfully. Stock updated."}
