"""
=============================================================
  OOP Concept: INHERITANCE & POLYMORPHISM (Auth Controller)
=============================================================
  - AuthController INHERITS from BaseController.
  - It gets all helper methods (get_form_data, is_logged_in)
    from the parent FOR FREE — no need to rewrite them!
  - Each method in this class handles one authentication task.
=============================================================
"""

from flask import render_template, redirect, url_for,session
from app.controllers.basecontroller import BaseController
from app.models.usermodels import User


class UserController(BaseController):
    """
    Handles authentication: login, register, logout, dashboard, profile.

    Inherits from BaseController:
      - get_form_data()
      - is_logged_in()
      - get_current_user_id()
      - flash_and_redirect()
    """

    def __init__(self):
        """
        Create the User model object.
        The controller USES the model — this is called Composition.
        (One object contains another object.)
        """
        self.user_model = User()

    # ── Home: Redirect to login ─────────────────────────────

    def home(self):
        return render_template('home.html')

    # ── Login ───────────────────────────────────────────────

    def login(self):
        return render_template("login.html")

    def dashboard(self):
        findall=self.user_model.find_all()
        counts=self.user_model.count_all()
        return render_template('dashboard.html',findall=findall,counts=counts)