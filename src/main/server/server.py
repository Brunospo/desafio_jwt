from flask import Flask
from src.models.settings.connection import db_connection_handler
from src.main.routes.user_routes import user_routes_bp

db_connection_handler.connect_to_db()

app = Flask(__name__)

app.register_blueprint(user_routes_bp)
