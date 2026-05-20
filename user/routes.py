from app.user import bp 
from flask import render_template,request,redirect,url_for,session
from app.backend.user import User 
from app.forms import userforms
from werkzeug.security import generate_password_hash,check_password_hash 

@bp.route("/register",methods=["GET","POST"])
def register_user():
    if request.method=="GET":
        form = userforms.UserRegister() 
        return render_template("./users/register.html",title="Register",PageData=form)
    else:
        #Create Userclass 
        #Fetch data from form
        form = userforms.UserRegister(request.form)
        hash=generate_password_hash(form.password.data,"scrypt",32) 
        print("Hash: %s" % hash)
        user=User(form.username.data,form.displayName.data,hash)
        if user.register_user():
            return redirect("/")
        else:
            return redirect("/register") 
@bp.route("/user/settings",methods=["GET","POST"])
def user_settings():
    print("User settings not implemented!")
    
@bp.route("/logout") 
def user_logout():
    session.clear()
    return redirect("/") 
@bp.route("/login",methods=["GET","POST"])
def user_login():
    form = userforms.UserLogin()
    
    if request.method=="GET":
        
        return render_template("./users/user_login.html",PageData=form)
    else:
        if form.validate_on_submit():
            user = User() 
            from app.models.userStructure import UserRole
            if user.user_login(form.username.data,form.password.data):
                    #Handle login data
                
            else:
                return redirect("/login") 
            


