from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from os import path
from flask_login import LoginManager

db=SQLAlchemy()
DB_NAME='database.db'


def create_app():
    app=Flask(__name__)
    app.config['SECRET_KEY']='akshaya akhi'
    app.config['SQLALCHEMY_DATABASE_URI']=f'sqlite:///{DB_NAME}'
    db.init_app(app)

    login_manager=LoginManager()
    login_manager.login_view='auth.login'
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(id):
        return User.query.get(int(id))

    from .views import views
    from .auth import auth

    app.register_blueprint(views,url_prefix='/')
    app.register_blueprint(auth,url_prefix='/')

    from .models import User,Note

    create_database(app)
    

    return app

def create_database(app):
    if not path.exists('Website/'+DB_NAME):
        with app.app_context():
          db.create_all()
        print("Database created successfully!!")


'''
def create_app():
    This is called an Application Factory.
Instead of creating a Flask app globally, we create it inside a function.
Why this is useful:
Better project structure
Easier testing
Supports multiple configurations (development, production, testing)
This is a best practice in Flask for medium/large projects.

app = Flask(__name__)
If this file is __init__.py, Flask knows the root folder of the app.
Folder / File containing app=Flask(__name__) is treated as root of the app.

What is a Blueprint?
A Blueprint is a way to organize routes into separate files.
Helps keep the project modular and clean.
. means current package


What does this do?
Attaches the routes from views and auth to the main app.
url_prefix='/'-->Means routes will be accessible from the root URL
Example:
If views has /home, URL becomes:
http://localhost:5000/home
If auth has /login, URL becomes:
http://localhost:5000/login
'''