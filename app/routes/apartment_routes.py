from flask import Blueprint, request, jsonify
from ..models.user import add_user
from ..models.apartment import check_apartment_exists

apartment_bp = Blueprint("apartment", __name__)


@apartment_bp.route("/join_apartment", methods=["POST"])
def join_apartment():
    data = request.json
    email = data['email']
    name = data['name']
    apartment_id = str(data['apartment_id'])

    if not check_apartment_exists(apartment_id):
        return jsonify({"status": "error", "message": "Apartment ID not found"}), 404

    add_user(email, name, apartment_id)
    return jsonify({"status": "success", "message": f"User {email} joined apartment {apartment_id}."})