"""
// TRANSACTION DATABASE MODEL
"""
from sqlalchemy import Column, Integer, String, ForeignKey, Text
from sqlalchemy.orm import relationship
from app.core.database import Base

class Transaction(Base):
    __tablename__ = "transactions"
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    item_id = Column(String, ForeignKey("items.item_id"), nullable=False)
    action_type = Column(String, nullable=False)  # "Receive" or "Issue"
    quantity = Column(Integer, nullable=False)
    issued_to = Column(String, nullable=True)
    branch = Column(String, nullable=True)
    from_location = Column(String, nullable=True)
    note = Column(Text, nullable=True)
    created_by = Column(String, ForeignKey("users.username"), nullable=True)
    date = Column(String, nullable=False)  # ISO timestamp

    item = relationship("Item", backref="transactions")
    user = relationship("User", foreign_keys=[created_by])
