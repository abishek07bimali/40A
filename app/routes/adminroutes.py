from flask import Blueprint
from app.controllers.usercontroller import UserController
from app.controllers.admincontroller import AdminControlelr

class AdminRoutes:
    def __init__(self):
        """Create the blueprint and controller objects."""
        self.bp = Blueprint("admin", __name__)
        self.controller = UserController()
        self.admincontroller = AdminControlelr()

    def registerBlueprint(self):
        self.bp.route("/login")(self.admincontroller.login)
        return self.bp
