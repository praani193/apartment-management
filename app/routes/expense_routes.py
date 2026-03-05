from flask import Blueprint, request, jsonify
from ..models.expense import add_expense
from ..models.invoice import generate_invoice

expense_bp = Blueprint("expense", __name__)


@expense_bp.route("/add_expense", methods=["POST"])
def add_new_expense():
    data = request.json
    apartment_id = str(data['apartment_id'])
    payer_email = data['payer_email']
    total_amount = data['total_amount']
    description = data['description']
    participants = data['participants']  # list of emails

    expense_id = add_expense(apartment_id, payer_email, total_amount, description, participants)

    # Generate invoices
    invoice_paths = []
    for p in participants:
        invoice_paths.append(generate_invoice(expense_id, p, total_amount / len(participants), description))

    return jsonify({"status": "success", "expense_id": expense_id, "invoices": invoice_paths})