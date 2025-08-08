from . import db
# "." refers to this package (website), which uses __init__.py
# This imports 'db' defined in __init__.py (like: db = SQLAlchemy())

from flask_login import UserMixin # Gives User class login/session methods - # Adds required methods for Flask-Login (e.g. is_authenticated)
from sqlalchemy.sql import func # Provides SQL functions; func.now() fetches current server time

class Note(db.Model):
    id = db.Column(db.Integer, primary_key=True) # Auto-assigned unique ID for each note (set by database)
    data = db.Column(db.String(10000)) # The actual content of the note (up to 10k chars)
    date = db.Column(db.DateTime(timezone=True), default=func.now(), nullable=False) # Auto-set to current time when created
    user_id = db.Column(db.Integer, db.ForeignKey('user.id')) # Links note to the user who created it (via user.id)

class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True) #Primary key auto-assigned and can't be changed i.e. Auto-assigned unique ID for each user (set by database, never changed)
    email = db.Column(db.String(150),unique=True) #Sould be unique but can change 
    password = db.Column(db.String(150)) # Store password. note: later hash password (never plain text!)
    first_name = db.Column(db.String(150))
    notes = db.relationship('Note') # References the Note class; gives list of all notes this user created