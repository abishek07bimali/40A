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
