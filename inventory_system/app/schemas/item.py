"""
// ITEM SCHEMA
"""
from typing import Optional
from pydantic import BaseModel

""" CREATE ITEM SCHEMA """
class ItemCreate(BaseModel):
    item_id: str
    item_name: str
    unit_cost: float
    quantity: int = 0
    min_stock: int = 0
    date_received: Optional[str] = None

""" UPDATE ITEM SCHEMA """
class ItemUpdate(BaseModel):
    item_name: Optional[str] = None
    unit_cost: Optional[float] = None
    quantity: Optional[int] = None
    min_stock: Optional[int] = None
    date_received: Optional[str] = None

""" DELETE ITEM SCHEMA """
class ItemOut(BaseModel):
    item_id: str
    item_name: str
    unit_cost: float
    quantity_in_stock: int
    min_stock: int
    date_received: Optional[str] = None

    class Config:
        orm_mode = True
