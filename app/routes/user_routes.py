from flask import Blueprint, request, jsonify
from ..models.user import get_user_by_email
from ..models.expense import get_user_expenses
from ..models.invoice import get_user_invoices

user_bp = Blueprint("user", __name__)


# Get all apartments a user belongs to
@user_bp.route("/user/apartments", methods=["GET"])
def list_user_apartments():
    email = request.args.get("email")
    user = get_user_by_email(email)
    if user.empty:
        return jsonify({"status": "error", "message": "User not found"}), 404

    apartments = user.iloc[0]['apartments'].split(',') if user.iloc[0]['apartments'] else []
    return jsonify({"status": "success", "apartments": apartments})


# Get all expenses for a user
@user_bp.route("/user/expenses", methods=["GET"])
def list_user_expenses():
    email = request.args.get("email")
    expenses = get_user_expenses(email)  # Returns list of dicts
    return jsonify({"status": "success", "expenses": expenses})


# Get all invoices for a user
@user_bp.route("/user/invoices", methods=["GET"])
def list_user_invoices():
    email = request.args.get("email")
    invoices = get_user_invoices(email)
    return jsonify({"status": "success", "invoices": invoices})