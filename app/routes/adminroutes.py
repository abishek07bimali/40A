from flask import Blueprint
from app.controllers.admincontroller import AdminControlelr

class AdminRoutes:
    def __init__(self):
        """Create the blueprint and controller objects."""
        self.bp = Blueprint("admin", __name__)
        self.admincontroller = AdminControlelr()

    def registerBlueprint(self):
        self.bp.route("/login")(self.admincontroller.login)
        return self.bp
