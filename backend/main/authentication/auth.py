from flask import Blueprint, request, jsonify
from flask_jwt_extended import (
    create_access_token, 
    create_refresh_token,
    jwt_required, 
    get_jwt_identity
)
from app import database, bcrypt
from ..schema import User  

auth = Blueprint('auth', __name__)

@auth.route("/Register", methods=["POST"])
def register():
    data = request.get_json()

    username = data.get("username")
    password = data.get("password")
    email = data.get("email")

    if not username or not password or not email:
        return jsonify({
            "status": "error"
            "message": "all fields must be filled."
        }), 400
    
    