from datetime import datetime
import os
from sqlite3 import DatabaseError, OperationalError
import textwrap
import traceback
import firebase_admin
from flask import Flask, flash, render_template
from flask.cli import load_dotenv
from flask_cors import CORS
from flask_mail import Mail
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, current_user
from flask_wtf import CSRFProtect
import pytz

# Extensions - single instance only!
db = SQLAlchemy()
mail = Mail()  # Create Mail instance
login_manager = LoginManager()

# Global Variables: 1
# Upload config & model
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg'}

# Global Variables: 2
UPLOAD_FOLDER = "static/backend/uploads"


#__init__.py wuxuu diyaariyaa Flask app, wuxuu ku xiraa extensions sida database, 
# login, mail, iyo ML model, wuxuuna ka diiwaangeliyaa blueprints, error handlers, iyo 
# config settings si web-app-ku si buuxda u shaqeeyo.

# Ctrl + Shift + P => Python Select Interpreter => Change Python Version or Ctrl + . View Action Code

# Global Variables: 4

# Global Variables: 5
# Your Google reCAPTCHA secret key
RECAPTCHA_SECRET_KEY = "6LdLiIorAAAAAAD13LIeODMpoQXAtjG4EJL3cv1W"

  
EAT = pytz.timezone("Africa/Nairobi")

# Load environment variables from .env file
load_dotenv()

#-------------------------------------------------------------
# Function: 29 create_app()
# Ujeeddo: Diyaarinta Flask App iyadoo la isku xiro configs, extensions, 
# filters, blueprints, errors, iyo security
#-------------------------------------------------------------
def create_app():
    app = Flask(
        __name__,
        template_folder="../templates",
        static_folder="../static"
    )

    # Secure Secret Key
    app.secret_key = os.getenv('SECRET_KEY', 's3cr3t_k3y_ahmed_2025')

    # Configuration
    app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URI', 'mysql+mysqlconnector://root@localhost/school_app')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
    # create_app() dhexdiisa
    app.config['DEBUG'] = False
    app.config['PROPAGATE_EXCEPTIONS'] = False

    # app/__init__.py ama config.py
    app.config["SECRET_KEY"] = os.getenv("SECRET_KEY")
    app.config["OAUTHLIB_INSECURE_TRANSPORT"] = os.getenv("OAUTHLIB_INSECURE_TRANSPORT", "False") == "True"
    app.config["GOOGLE_OAUTH_CLIENT_ID"] = os.getenv("GOOGLE_OAUTH_CLIENT_ID")
    app.config["GOOGLE_OAUTH_CLIENT_SECRET"] = os.getenv("GOOGLE_OAUTH_CLIENT_SECRET")

    # Mailtrap Emails per month: 500 emails.
    # Emails per month: Ranges from 5,000 to 50,000 or more emails per month (depending on the plan).
    # app.config['MAIL_SERVER'] = 'sandbox.smtp.mailtrap.io'
    # app.config['MAIL_PORT'] = 2525
    # app.config['MAIL_USERNAME'] = '7b42cad38f6faa'
    # app.config['MAIL_PASSWORD'] = '822aaeb2f01426'
    # app.config['MAIL_USE_TLS'] = True
    # app.config['MAIL_USE_SSL'] = False

    # Configure Flask to use Gmail's SMTP server
    app.config['MAIL_SERVER'] = 'smtp.gmail.com'
    app.config['MAIL_PORT'] = 587  # TLS port
    app.config['MAIL_USERNAME'] = 'liilove668@gmail.com'  # Your Gmail address
    app.config['MAIL_PASSWORD'] = 'dvml ylyo ivek xrab'  # Your Gmail password or App password
    app.config['MAIL_USE_TLS'] = True
    app.config['MAIL_USE_SSL'] = False

  
    # Enable CORS for your frontend origin
     # Ka akhri port environment
    port = int(os.getenv("PORT", 7000))
    frontend_origin = os.getenv("FRONTEND_ORIGIN", f"http://127.0.0.1:{port}")

    # Dynamic CORS origin
    CORS(app, resources={r"/*": {"origins": frontend_origin}})

    

    # Import and register your routes (assuming routes.py)
   
    
    # Initialize extensions
    db.init_app(app)
    mail.init_app(app)  # Make sure you call init_app on the mail object
    
    login_manager.init_app(app)
    login_manager.login_view = 'main.login'

     # 27 Filter: Format datetime for input[type="datetime-local"]
    @app.template_filter('datetimeformat_input')
    def datetimeformat_input(value):
        return value.strftime('%Y-%m-%dT%H:%M')

    # 28 Example: in filters.py (Jinja filter)
    @app.template_filter('datetimeformat_input_dateOnly')
    def datetimeformat_input_dateOnly(value):
        return value.strftime('%Y-%m-%d')  # only date


    # Import models and blueprints
    
    from app.modal import User, SiteData
    from .routes import bp 
    app.register_blueprint(bp)
    # Oggolow dhammaan domains ama ku xadid domain gaar ah:
         
  

    # 30 Custom 500 handler
    @app.errorhandler(500)
    def internal_error(error):
        # Xogta deegaanka (context)
        from flask import request
        current_time = datetime.now(EAT).strftime("%Y-%m-%d %H:%M:%S")
        request_url = request.url
        user_info = current_user.username if current_user.is_authenticated else "Guest"
 
        # Macluumaadka error-ka
        error_message = str(error)
        error_trace = traceback.format_exc()

        # Dynamic format + word wrapping
        wrapped_message = "<br>".join(textwrap.wrap(error_message, width=80))
        wrapped_trace = "<br>".join(error_trace.splitlines())

        # Log server side
        app.logger.error(f"[500 ERROR] Time: {current_time}, User: {user_info}, "
                        f"URL: {request_url}, Error: {error_message}")

        # Production vs Debug display
        if app.debug:
            details_html = f"""
                <h3>Error Details</h3>
                <p style="color:red;">{wrapped_message}</p>
                <pre style="text-align:left; background:#f4f4f4; padding:10px;">
    {wrapped_trace}
                </pre>
            """
        else:
            details_html = f"""
                <p style="color:red;">{wrapped_message}</p>
                <p>Please contact support if the issue persists.</p>
            """
    
        return f"""
        <html>
            <head>
                <title>500 - Internal Server Error</title>
            </head>
            <body style="font-family: Arial; padding: 50px; text-align: center;">
                <h1 style="color: red;">500 - Internal Server Error</h1>
                <p>The server encountered an error and could not complete your request.</p>
                <hr style="margin: 10px auto; width: 60%;">
                <div style="text-align:left; max-width:900px; margin:auto;">
                    <strong>Time:</strong> {current_time}<br>
                    <strong>User:</strong> {user_info}<br>
                    <strong>URL:</strong> {request_url}<br><br>
                    {details_html}
                </div>
            </body>
        </html>
        """, 500
 
    
    # 31 Login user loader
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    return app
