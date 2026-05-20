from flask import Flask,render_template,session
from flask_wtf import CSRFProtect 

from config import Config
from flask_bootstrap import Bootstrap 
from config import Config

from app.extensions import db,sess,principal,PermissionNeed
from app.models import userStructure

from flask_sqlalchemy import SQLAlchemy
from flask_session import Session 

from flask_principal import Principal, Identity, AnonymousIdentity
from flask_principal import identity_changed, identity_loaded
from flask_principal import RoleNeed,UserNeed,Permission


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)
    #Intialize helpers
    
     
    
  
    #Initialize flask extensions
    app.config['SECRET_KEY']='<SECRET_KEY>'
    csrf = CSRFProtect(app) 
    

    db.init_app(app)
    print("Initializing database...")
    sess.init_app(app)
    print("Initializing session store") 
    principal.init_app(app)
    from app.user import bp as users_bp
    app.register_blueprint(users_bp)
    print("Loaded routes for users...")

    
    @app.route("/")
    def flask_main():
        return render_template("index.html")
    
    @identity_loaded.connect_via(app)
    def on_identity_loaded(sender, identity):

        if not identity:
            return
        #user = db.session.query(userStructure.assigned_roles).get(session.get('user_id'))
        user=userStructure.dbUser.query.get(session.get('user_id'))
        identity.provides.add(UserNeed(user.id))
        for role in user.role:
            identity.provides.add(RoleNeed(role.name))
        
        for perm in user.permissions:
            identity.provides.add(PermissionNeed(perm.name))


    return app


