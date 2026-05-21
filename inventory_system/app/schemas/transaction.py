"""
// TRANSACTION SCHEMA
"""
from typing import Optional
from pydantic import BaseModel

"""CREATE TRANSACTION SCHEMA"""
class TransactionCreate(BaseModel):
    item_id: str
    action_type: str  # "Receive" or "Issue"
    quantity: int
    issued_to: Optional[str] = None
    branch: Optional[str] = None
    from_location: Optional[str] = None
    note: Optional[str] = None
    date: Optional[str] = None

""" DELETE TRANSACTION SCHEMA """
class TransactionOut(BaseModel):
    id: int
    item_id: str
    action_type: str
    quantity: int
    issued_to: Optional[str] = None
    branch: Optional[str] = None
    from_location: Optional[str] = None
    note: Optional[str] = None
    created_by: Optional[str] = None
    date: str

    class Config:
        orm_mode = True
