from flask import Blueprint, render_template


dashboard_blueprint = Blueprint("dashboard", __name__)


@dashboard_blueprint.get("/")
def dashboard():
    return render_template("index.html")
