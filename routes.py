from flask import Blueprint, jsonify, request
from service import UserService

user_bp = Blueprint("user_bp", __name__)

service = UserService()


@user_bp.route("/")
def home():
    return jsonify({
        "message": "Hello World!"
    })


@user_bp.route("/about")
def about():
    return jsonify({
        "name": "Sreeja",
        "track": "Backend Engineering",
        "college": "Haldia Institute of Technology"
    })


@user_bp.route("/users", methods=["GET"])
def get_users():
    return jsonify(service.get_users())


@user_bp.route("/users", methods=["POST"])
def add_user():

    data = request.get_json()

    service.create_user(
        data["name"],
        data["email"]
    )

    return jsonify({
        "message": "User added successfully"
    }), 201