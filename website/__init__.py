from flask import Flask
from flask_sqlalchemy import SQLAlchemy

from os import path
from flask_login import LoginManager

db = SQLAlchemy()
DB_NAME = "database.db"


def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = '12345%$#@!QWERT' #For encryption
    app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{DB_NAME}' #"Use a SQLite database, and its file is called {DB_NAME}." It sets up the database connection for SQLAlchemy (the tool that lets Flask work with databases).
    db.init_app(app)



    from .views import views #this imports the variable views i.e. views = Blueprint..
    from .auth import auth #same as above but auth.. duh

    app.register_blueprint(views, url_prefix='/') #shows views in url with '/'
    app.register_blueprint(auth, url_prefix='/')

    from .models import User, Note

    create_database(app)

    login_manager = LoginManager()
    login_manager.login_view = 'auth.login'
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(id):
        return User.query.get(int(id))

    return app

def create_database(app):
    if not path.exists('website/' + DB_NAME):
        with app.app_context():
            db.create_all()
        print('Created Database!')

