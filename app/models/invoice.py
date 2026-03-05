from fpdf import FPDF
import os
from ..config import INVOICE_FOLDER
from datetime import datetime


def generate_invoice(expense_id, recipient_email, amount, description):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", "B", 16)
    pdf.cell(200, 10, "Apartment Expense Invoice", ln=True, align="C")

    pdf.set_font("Arial", "", 12)
    pdf.ln(10)
    pdf.cell(200, 10, f"Expense ID: {expense_id}", ln=True)
    pdf.cell(200, 10, f"Recipient: {recipient_email}", ln=True)
    pdf.cell(200, 10, f"Amount: {amount}", ln=True)
    pdf.cell(200, 10, f"Description: {description}", ln=True)
    pdf.cell(200, 10, f"Date: {datetime.now().strftime('%Y-%m-%d')}", ln=True)

    if not os.path.exists(INVOICE_FOLDER):
        os.makedirs(INVOICE_FOLDER)

    path = os.path.join(INVOICE_FOLDER, f"invoice_{expense_id}_{recipient_email}.pdf")
    pdf.output(path)
    return path