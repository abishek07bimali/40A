from flask import render_template
class UserController:
    def __init__(self):
        pass
    def createUsers(self):
        #  all business login here
        # data control garne user register garne code yaha aauxa 
        # yo main login center ho!
        # yo sanga database connect hunxa ani sabai function kam garxa!
        return render_template("about.html")
    def login(self):
        return "login"


    def adminchnages(self):
        return "changes"