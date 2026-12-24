from flask import Blueprint, render_template, request, redirect, url_for

myorders_bp = Blueprint("myorders", __name__)

@myorders_bp.route("/myorders")
def myorders():
    return render_template("myorders.html")