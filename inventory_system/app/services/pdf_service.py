"""
// SERVICE TO GENERATE PDF REPORT FROM THE RECIEVED DATA
"""
import tempfile
from datetime import datetime
from fastapi import HTTPException
from sqlalchemy.orm import Session
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
from app.models.item import Item
from app.models.transaction import Transaction
from app.schemas.report import DeliveryNoteRequest
from app.utils.logo import add_logo_to_pdf

class PDFService:
    @staticmethod
    def generate_delivery_note_pdf(db: Session, request: DeliveryNoteRequest, username: str) -> str:
        filter_data = request.filter_data
        query = db.query(Transaction).filter(Transaction.action_type == "Issue")
        
        if filter_data.branch:
            query = query.filter(Transaction.branch == filter_data.branch)
        if filter_data.start_date:
            query = query.filter(Transaction.date >= filter_data.start_date)
        if filter_data.end_date:
            query = query.filter(Transaction.date <= f"{filter_data.end_date}T23:59:59")
        
        transactions = query.order_by(Transaction.date.desc()).all()
        if not transactions:
            raise HTTPException(status_code=404, detail="No issued items found for the selected criteria")

        temp = tempfile.NamedTemporaryFile(delete=False, suffix=".pdf")
        filename = temp.name

        doc = SimpleDocTemplate(filename, pagesize=letter)
        styles = getSampleStyleSheet()
        elements = []

        add_logo_to_pdf(elements)

        elements.append(Paragraph("<b>DELIVERY NOTE</b>", styles["Title"]))
        elements.append(Spacer(1, 12))
        elements.append(Paragraph(f"<b>Prepared by:</b> {username}", styles["Normal"]))
        if filter_data.branch:
            elements.append(Paragraph(f"<b>Delivery Location:</b> {filter_data.branch}", styles["Normal"]))
        elements.append(Paragraph(f"<b>Date:</b> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", styles["Normal"]))
        
        data = [["Item ID", "Item Name", "Quantity", "Issued To", "Branch", "Date"]]
        total_items = 0
        for txn in transactions:
            item = db.query(Item).filter(Item.item_id == txn.item_id).first()
            data.append([txn.item_id, item.item_name if item else "Unknown Item", str(txn.quantity), txn.issued_to or "", txn.branch or "", txn.date.split("T")[0] if "T" in txn.date else txn.date])
            total_items += txn.quantity

        data.append(["TOTAL No.", "", f"{total_items}", "", "", ""])
        table = Table(data, repeatRows=1)
        table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.grey), ("TEXTCOLOR", (0, 0), (-1, 0), colors.whitesmoke),
            ("ALIGN", (0, 0), (-1, -1), "CENTER"), ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("GRID", (0, 0), (-1, -1), 1, colors.black), ("BACKGROUND", (0, 1), (-1, -2), colors.beige),
            ("BACKGROUND", (0, -1), (-1, -1), colors.lightgrey), ("FONTNAME", (0, -1), (-1, -1), "Helvetica-Bold")
        ]))
        elements.append(table)
        elements.append(Spacer(1, 30))

        signature_table_data = [
            ["", ""], ["_" * 30, "_" * 30], [f"Issuer: {username}", "Receiver:"],
            ["", ""], ["_" * 30, "_" * 30], ["Date", "Date"],
        ]
        sig_table = Table(signature_table_data, colWidths=[3*inch, 3*inch])
        sig_table.setStyle(TableStyle([("ALIGN", (0, 0), (-1, -1), "CENTER"), ("FONTNAME", (0, 2), (-1, 2), "Helvetica-Bold")]))
        elements.append(sig_table)
        
        doc.build(elements)
        return filename

    @staticmethod
    def generate_filtered_inventory_pdf(db: Session, username: str, item_id: str = None, low_stock_only: bool = False, include_transactions: bool = True, transaction_limit: int = 50) -> str:
        items_query = db.query(Item).order_by(Item.item_id)
        if item_id: items_query = items_query.filter(Item.item_id == item_id)
        if low_stock_only: items_query = items_query.filter(Item.quantity_in_stock <= Item.min_stock)
        items = items_query.all()

        transactions_query = db.query(Transaction).order_by(Transaction.date.desc())
        if item_id: transactions_query = transactions_query.filter(Transaction.item_id == item_id)
        transactions = transactions_query.limit(transaction_limit).all()

        temp = tempfile.NamedTemporaryFile(delete=False, suffix=".pdf")
        filename = temp.name

        doc = SimpleDocTemplate(filename, pagesize=letter)
        styles = getSampleStyleSheet()
        elems = []

        add_logo_to_pdf(elems)
        
        report_title = "BIMTECH INVENTORY REPORT"
        if item_id: report_title = f"ITEM REPORT - {item_id}"
        elif low_stock_only: report_title = "LOW STOCK ALERT REPORT"

        elems.append(Paragraph(f"<b>{report_title}</b>", styles["Title"]))
        elems.append(Spacer(1, 12))
        elems.append(Paragraph(f"Generated by: {username}", styles["Normal"]))
        
        if items:
            data = [["Item ID", "Item Name", "Qty", "Unit Cost", "Total Value", "Min Stock", "Status"]]
            table_style = [("BACKGROUND", (0, 0), (-1, 0), colors.grey), ("TEXTCOLOR", (0, 0), (-1, 0), colors.whitesmoke), ("GRID", (0, 0), (-1, -1), 0.5, colors.black), ("ALIGN", (0, 0), (-1, -1), "CENTER")]
            for i, it in enumerate(items, start=1):
                status = "LOW STOCK" if it.quantity_in_stock <= it.min_stock else "OK"
                data.append([it.item_id, it.item_name, str(it.quantity_in_stock), f"{it.unit_cost:.2f}", f"{(it.unit_cost or 0)*it.quantity_in_stock:.2f}", str(it.min_stock), status])
                if status == "LOW STOCK":
                    table_style.append(("BACKGROUND", (0, i), (-1, i), colors.orange))
            table = Table(data, repeatRows=1)
            table.setStyle(TableStyle(table_style))
            elems.append(table)
            
        if include_transactions and transactions:
            elems.append(Spacer(1, 16))
            elems.append(Paragraph("Recent Transactions", styles["Heading2"]))
            tdata = [["Date", "Item ID", "Action", "Qty", "Issued To", "Branch", "By", "Note"]]
            for t in transactions:
                tdata.append([t.date.split("T")[0] if "T" in t.date else t.date, t.item_id, t.action_type, str(t.quantity), t.issued_to or "", t.branch or "", t.created_by or "", t.note or ""])
            ttable = Table(tdata, repeatRows=1)
            ttable.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.3, colors.black), ("BACKGROUND", (0, 0), (-1, 0), colors.grey), ("TEXTCOLOR", (0, 0), (-1, 0), colors.whitesmoke)]))
            elems.append(ttable)

        doc.build(elems)
        return filename
