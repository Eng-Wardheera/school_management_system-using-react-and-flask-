
from flask import Blueprint, flash, redirect, render_template, url_for
from flask_login import login_required
from app import ALLOWED_EXTENSIONS


bp = Blueprint('main', __name__)


#------------------------------------------
#---- Function: 1 | Func Allowed Files  ---
#------------------------------------------
def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS
 
#-----------------------------------------------
#---- Route: 1 | Home - Frontend Template ------
#-----------------------------------------------
@bp.route("/", methods=["GET", "POST"])
def index():
   
    return render_template("backend/home/index.html",)



#---------------------------------------
#---- Route: 142 |  Logout Sections ----
#---------------------------------------
@bp.route("/logout")
@login_required
def logout():

    flash("You have been logged out.", "info")
    return redirect(url_for("main.index"))
 
 