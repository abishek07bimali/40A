from flask import Blueprint
from app.controllers.usercontroller import UserController
from app.auth import login_required,admin_required
class UserRoutes:
    def __init__(self):
        """Create the blueprint and controller objects."""
        self.bp = Blueprint("user", __name__)
        self.controller = UserController()

    def registerBlueprint(self):
        self.bp.route("/")(self.controller.home)
        self.bp.route("/login",methods=['POST','GET'])(self.controller.login)
        self.bp.route("/logout")(self.controller.logout)
        self.bp.route("/dashboard")(login_required(self.controller.dashboard))
        self.bp.route("/profile")(login_required(self.controller.profile))
        return self.bp
