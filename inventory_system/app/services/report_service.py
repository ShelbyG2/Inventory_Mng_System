"""
// SERVICE TO GENERATE INVENTORY REPORT ON QUERY
"""
import os
from datetime import datetime
from sqlalchemy.orm import Session
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from app.models.item import Item
from app.models.transaction import Transaction
from app.core.config import REPORTS_DIR

class ReportService:
    @staticmethod
    def legacy_inventory_report(db: Session):
        items = db.query(Item).order_by(Item.item_id).all()
        transactions = db.query(Transaction).order_by(Transaction.date.desc()).all()

        total_value = sum((it.unit_cost or 0.0) * (it.quantity_in_stock or 0) for it in items)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        pdf_path = os.path.abspath(os.path.join(REPORTS_DIR, f"inventory_report_{timestamp}.pdf"))

        doc = SimpleDocTemplate(pdf_path, pagesize=letter)
        styles = getSampleStyleSheet()
        elems = []
        elems.append(Paragraph("Inventory Report", styles["Title"]))
        elems.append(Spacer(1, 8))
        elems.append(Paragraph(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", styles["Normal"]))
        elems.append(Spacer(1, 8))
        elems.append(Paragraph(f"Total stock value: {total_value:.2f}", styles["Normal"]))
        elems.append(Spacer(1, 12))

        data = [["Item ID", "Name", "Qty", "Unit Cost", "Total Cost", "Min Stock", "Date Received"]]
        for it in items:
            data.append([it.item_id, it.item_name, str(it.quantity_in_stock), f"{it.unit_cost:.2f}", f"{(it.unit_cost or 0.0)*(it.quantity_in_stock or 0):.2f}", str(it.min_stock), it.date_received or ""])
        table = Table(data, repeatRows=1)
        table.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,0), colors.grey), ("TEXTCOLOR",(0,0),(-1,0),colors.whitesmoke), ("GRID",(0,0),(-1,-1),0.5,colors.black), ("BACKGROUND",(0,1),(-1,-1),colors.beige)]))
        elems.append(Paragraph("Full Inventory", styles["Heading2"]))
        elems.append(table)
        elems.append(Spacer(1,12))

        elems.append(Paragraph("Recent Transactions (descending)", styles["Heading2"]))
        tdata = [["Date","Item ID","Action","Qty","Issued To","Branch","By","Note"]]
        for t in transactions[:200]:
            tdata.append([t.date, t.item_id, t.action_type, str(t.quantity), t.issued_to or "", t.branch or "", t.created_by or "", t.note or ""])
        ttable = Table(tdata)
        ttable.setStyle(TableStyle([("GRID",(0,0),(-1,-1),0.3,colors.black)]))
        elems.append(ttable)

        doc.build(elems)
        return {"path": pdf_path}
