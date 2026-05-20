from flask_sqlalchemy import SQLAlchemy
from flask_session import Session 
from flask_principal import Principal, Identity, AnonymousIdentity
from flask_principal import identity_changed, identity_loaded
from flask_principal import RoleNeed,UserNeed,Permission,PermissionDenied,Need
from collections import namedtuple



db=SQLAlchemy() 
sess=Session()
principal=Principal()

#Define different permissions

PermissionNeed = namedtuple('PermissionNeed',['method','value'])

admin_permission=Permission(RoleNeed('admin'))
seller_permission=Permission(RoleNeed('Seller'))

pgp_required = Permission(PermissionNeed('permission','pgp_required'))
bond_required = Permission(PermissionNeed('permission','bond_required'))

