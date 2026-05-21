"""
// REPORTIN INSTRUMENT SCHEMA'S
"""
from typing import Optional
from pydantic import BaseModel

""" DELIVERY NOTE FILTER """
class DeliveryNoteFilter(BaseModel):
    branch: Optional[str] = None
    start_date: Optional[str] = None
    end_date: Optional[str] = None

""" SIGNATURE DATA """
class SignatureData(BaseModel):
    receiver_name: Optional[str] = None

""" DELIVERY NOTE REQUEST """
class DeliveryNoteRequest(BaseModel):
    filter_data: DeliveryNoteFilter
    signature_data: SignatureData
