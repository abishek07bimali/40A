from flask import Blueprint
from app.controllers.admincontroller import AdminControlelr
from app.auth import admin_required
class AdminRoutes:
    def __init__(self):
        """Create the blueprint and controller objects."""
        self.bp = Blueprint("admin", __name__)
        self.admincontroller = AdminControlelr()

    def registerBlueprint(self):
        self.bp.route("/dashboards")(admin_required(self.admincontroller.dashboard))
        self.bp.route("/users/edit/<int:userid>", methods=["GET", "POST"])(admin_required(self.admincontroller.edit_user))  # NEW

        return self.bp
