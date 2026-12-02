from flask import Flask
import config
from app.models.database import Database
def create_app():
    # STEP 1: Create the Flask application
    app = Flask(__name__)
    app.secret_key = config.SECRET_KEY

    # STEP 2: Initialize database tables
    with app.app_context():
        Database.create_tables()

    return app