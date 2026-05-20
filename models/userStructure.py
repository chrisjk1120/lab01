from app.extensions import db 
import enum 

assigned_roles = db.Table('assigned_roles',
                      db.Column('user_id',db.Integer, db.ForeignKey('user.id')),
                      db.Column('role_id',db.Integer, db.ForeignKey('role.id'))
                      )

user_permissions = db.Table('user_permissions',
                            db.Column('user_id', db.Integer, db.ForeignKey('user.id')),
                            db.Column('perm_id', db.Integer, db.ForeignKey('user_permissions.id')))
class UserRole(enum.Enum):
    ADMIN="ADMIN"
    USER="USER"
    ANONYMOUS="ANONYMOUS"

class dbUser(db.Model):
    __tablename__="users"
    id = db.Column(db.Integer,primary_key=True)
    uuid=db.Column(db.String(120)) 
    username = db.Column(db.String(64))
    screenname = db.Column(db.String(64))
    password= db.Column(db.String(200)) 
    role=db.Column(db.Enum(UserRole))
    #roles = db.relationship(secondary=assigned_roles)
    #permissions = db.relationship('PermissionModel',secondary=user_permissions)
    last_login=db.Column(db.DateTime)

class UserSession(db.Model):
    __tablename__="sessions"
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.String(120),db.ForeignKey('users.uuid'))
    user = db.relationship('dbUser',backref=db.backref('session_username',lazy=True))
    session_id=db.Column(db.String(128),unique=True, index=True)
    data = db.Column(db.Text)
    session_created = db.Column(db.DateTime)
    