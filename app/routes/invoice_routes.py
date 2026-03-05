from flask import Blueprint, request, jsonify
from ..models.invoice import generate_invoice
import smtplib
from email.message import EmailMessage

invoice_bp = Blueprint("invoice", __name__)


# Generate invoice PDF manually
@invoice_bp.route("/invoice/generate", methods=["POST"])
def generate_user_invoice():
    data = request.json
    expense_id = data['expense_id']
    recipient_email = data['recipient_email']
    amount = data['amount']
    description = data['description']

    path = generate_invoice(expense_id, recipient_email, amount, description)
    return jsonify({"status": "success", "pdf_path": path})


# Send invoice via email
@invoice_bp.route("/invoice/send", methods=["POST"])
def send_invoice_email():
    data = request.json
    recipient_email = data['recipient_email']
    pdf_path = data['pdf_path']

    # Configure your SMTP server here
    msg = EmailMessage()
    msg['Subject'] = 'Your Apartment Expense Invoice'
    msg['From'] = 'your_email@example.com'
    msg['To'] = recipient_email
    msg.set_content('Please find attached your invoice.')

    with open(pdf_path, 'rb') as f:
        file_data = f.read()
        file_name = pdf_path.split('/')[-1]
    msg.add_attachment(file_data, maintype='application', subtype='pdf', filename=file_name)

    # Send email
    with smtplib.SMTP('smtp.gmail.com', 587) as server:
        server.starttls()
        server.login('your_email@example.com', 'your_app_password')  # use app password for Gmail
        server.send_message(msg)

    return jsonify({"status": "success", "message": f"Invoice sent to {recipient_email}"})