from flask import render_template, redirect, url_for,session,request,flash
from app.controllers.basecontroller import BaseController
from app.models.usermodels import User

class AdminControlelr(BaseController):

    def __init__(self):
        """
        Create the User model object.
        The controller USES the model — this is called Composition.
        (One object contains another object.)

        """
        self.user_model=User()
        
    def dashboard(self):
        if not self.is_logged_in():
                return redirect(url_for("user.login"))
        findall=self.user_model.find_all()
        counts=self.user_model.count_all()
        return render_template('dashboard.html',findall=findall,counts=counts)

    def edit_user(self, userid):
        if request.method == "POST":
            name, email, role = self.get_form_data("name", "email", "role")
            password = request.form.get("password", "")

            if not name or not email:
                flash("Name and email are required.", "danger")
                user_data = self.user_model.find_by_id(userid)
                return render_template("edit_user.html", user=user_data)

            if role not in ("user", "admin"):
                flash("Invalid role.", "danger")
                user_data = self.user_model.find_by_id(userid)
                return render_template("edit_user.html", user=user_data)

            # Create User object and update
            user_obj = User(name=name, email=email, role=role)
            update_password = False
            if password:
                user_obj.set_password(password)
                update_password = True

            user_obj.update(userid, update_password=update_password)
            return self.flash_and_redirect(
                "User updated successfully!", "success", "admin.dashboard"
            )

        user_data = self.user_model.find_by_id(userid)
        print(user_data)
        if not user_data:
            return self.flash_and_redirect(
                "User not found.", "danger", "admin.dashboard"
            )
        return render_template("edituser.html", user=user_data)