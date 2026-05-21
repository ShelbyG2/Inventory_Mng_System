"""
// ITEMS DATABASE MODEL
"""
from sqlalchemy import Column, String, Float, Integer
from app.core.database import Base

class Item(Base):
    __tablename__ = "items"
    item_id = Column(String, primary_key=True, index=True)  # e.g., SP001
    item_name = Column(String, nullable=False)
    unit_cost = Column(Float, nullable=False, default=0.0)
    quantity_in_stock = Column(Integer, nullable=False, default=0)
    min_stock = Column(Integer, nullable=False, default=0)
    date_received = Column(String, nullable=True)  # YYYY-MM-DD
