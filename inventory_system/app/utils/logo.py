"""
// INSERT LOGO UTILS TO THE REPORT INSTRUMENTS
"""
import os
from PIL import Image as PILImage
from reportlab.platypus import Image as ReportLabImage, Spacer

def add_logo_to_pdf(elements):
    """Try to find and add logo to PDF using the same method as Streamlit"""
    try:
        logo_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "bimtech-logo.jpeg"))
        
        if os.path.exists(logo_path):
            PILImage.open(logo_path)  # Validation check
            logo = ReportLabImage(logo_path, width=500, height=80)
            elements.append(logo)
            elements.append(Spacer(1, 12))
            return True
    except Exception as e:
        print(f"Logo not found or invalid: {e}")
    return False
