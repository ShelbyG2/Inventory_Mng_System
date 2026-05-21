"""
// GENERATE REPORTING INSTRUMENTS ENDPOINTS
"""
from datetime import datetime
from typing import Optional
from fastapi import APIRouter, Depends
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.user import User
from app.models.transaction import Transaction
from app.schemas.report import DeliveryNoteRequest
from app.dependencies.auth import get_current_user
from app.services.report_service import ReportService
from app.services.pdf_service import PDFService

router = APIRouter(prefix="/report", tags=["Reporting & PDF Export"])

"""GENERATE DELIVERY NOTE ENDPOINT """
@router.post("/delivery-note")
def generate_delivery_note(request: DeliveryNoteRequest, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    filename = PDFService.generate_delivery_note_pdf(db, request, current_user.username)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    location_suffix = f"_{request.filter_data.branch}" if request.filter_data.branch else ""
    return FileResponse(filename, media_type="application/pdf", filename=f"Delivery_Note{location_suffix}_{timestamp}.pdf")

""" LOCATE THE REPORT ENDPOINT """
@router.get("/locations")
def get_locations(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    branches = db.query(Transaction.branch).filter(Transaction.branch.isnot(None), Transaction.action_type == "Issue").distinct().all()
    return {"branches": [b[0] for b in branches if b[0]]}

""" GENERATE INVENTORY ENDPOINT """
@router.post("/inventory")
def generate_inventory_report(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return ReportService.legacy_inventory_report(db)

""" EXPORT INVENTORY ENDPOINT TO PDF """
@router.get("/export/pdf", include_in_schema=False) # Supporting programmatic access via flat schema route structure mapping
@router.get("/../export/pdf") 
def export_pdf(db: Session = Depends(get_db), current_user: User = Depends(get_current_user), item_id: Optional[str] = None, low_stock_only: bool = False, include_transactions: bool = True, transaction_limit: int = 50):
    filename = PDFService.generate_filtered_inventory_pdf(db, current_user.username, item_id, low_stock_only, include_transactions, transaction_limit)
    report_date = datetime.now().strftime('%Y-%m-%d')
    
    if item_id: filename_with_date = f"Item_Report_{item_id}_{report_date}.pdf"
    elif low_stock_only: filename_with_date = f"Low_Stock_Report_{report_date}.pdf"
    else: filename_with_date = f"Full_Inventory_Report_{report_date}.pdf"
        
    return FileResponse(filename, media_type="application/pdf", filename=filename_with_date)
