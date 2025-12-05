from flask import Blueprint, request, jsonify
from service.user_service import UserService

bp = Blueprint("users", __name__, url_prefix="/users")
svc = UserService()

@bp.get("/")
def list_all():
    users = svc.get_all_users()
    return jsonify([{"id": u.id, "name": u.name, "email": u.email} for u in users]), 200

@bp.post("/")
def create():
    data = request.get_json()
    user = svc.create_user(data["name"], data["email"])
    return jsonify(id=user.id, name=user.name, email=user.email), 201