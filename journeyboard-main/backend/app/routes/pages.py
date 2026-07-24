from flask import Blueprint, render_template

"""
Author: Lam Phung
Function: Condense routes on single page
"""

pages_bp = Blueprint("pages", __name__)


@pages_bp.get("/")
def home():
    return render_template("home.html")


@pages_bp.get("/search")
def search():
    return render_template("search.html")