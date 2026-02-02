from datetime import timedelta
from flask import Flask
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt
from flask_jwt_extended import JWTManager

database = SQLAlchemy()
database_name = "local.db"

bcrypt = Bcrypt()
jwt = JWTManager()

def create_app():
    app = Flask(__name__)

    app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{database_name}"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["JWT_SECRET_KEY"] = "super-secret-key"  # Change this in production!
    app.config["JWT_ACCESS_TOKEN_EXPIRES"] = timedelta(hours=1)  # Increased from 15 mins
    app.config["JWT_REFRESH_TOKEN_EXPIRES"] = timedelta(days=7)
    app.config['JWT_VERIFY_SUB'] = False
    
    jwt.init_app(app)
    database.init_app(app)
    bcrypt.init_app(app)

    from main.authentication.auth import auth

    app.register_blueprint(auth, url_prefix="/api")

    CORS(
        app,
        supports_credentials=True,
        resources={r"/api/*": {"origins": "http://localhost:3000"}},
        allow_headers=["Content-Type", "Authorization"],
        methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"]
    )

    return app