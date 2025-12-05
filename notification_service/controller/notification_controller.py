from flask import Blueprint, request, jsonify
from service.notification_service import NotificationService

bp = Blueprint("notify", __name__, url_prefix="/notify")
svc = NotificationService()

@bp.get("/")
def list_all():
    notifications = svc.get_all_notifications()
    return jsonify([{
        "id": n.id,
        "user_id": n.user_id,
        "message": n.message,
        "created_at": n.created_at.isoformat() if n.created_at else None
    } for n in notifications]), 200

@bp.post("/")
def create():
    data = request.get_json()
    n = svc.notify(data["user_id"], data["message"])
    return jsonify(id=n.id, user_id=n.user_id, message=n.message,
                   created_at=n.created_at), 201