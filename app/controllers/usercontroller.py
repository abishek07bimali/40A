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

from flask import render_template, redirect, url_for,session,request,flash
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
        if self.is_logged_in():
            if session.get("role") == "admin":
                return redirect(url_for("admin.dashboard"))
            return redirect(url_for("user.dashboard"))

        if request.method == "POST":
            email, password = self.get_form_data("email", "password")
            password = request.form.get("password", "")

            if not email or not password:
                flash("Email and password are required.", "danger")
                return render_template("login.html")

            # Find user by email
            user_data = self.user_model.find_by("email", email)

            if user_data:
                user = User.from_db(user_data)

                if user.check_password(password):

                    # Store user information in session
                    session["user_id"] = user_data["id"]
                    session["user_name"] = user_data["name"]
                    session["role"] = user_data["role"]

                    # Redirect according to role
                    if user_data["role"] == "admin":
                        return self.flash_and_redirect(
                            "Admin login successful!",
                            "success",
                            "admin.dashboard"
                        )

                    elif user_data["role"] == "user":
                        return self.flash_and_redirect(
                            "Login successful!",
                            "success",
                            "user.dashboard"
                        )

                    else:
                        session.clear()
                        flash("Invalid user role.", "danger")

            flash("Invalid email or password.", "danger")

        return render_template("login.html")

    def dashboard(self):
        if not self.is_logged_in():
                return redirect(url_for("user.login"))
        counts=self.user_model.count_all()
        return render_template('userdashboard.html',counts=counts)

    def logout(self):
        session.clear()
        return redirect(url_for("user.login"))

    def profile(self):
        return("this is profile page")