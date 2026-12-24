import re
import bcrypt
from datetime import datetime

from flask import Blueprint, request, render_template, redirect, url_for, flash

from db.customers_database import customers_collection

register_bp = Blueprint("register", __name__)

def validate_username(username):
    # 3-20 alphanumeric characters and underscores
    pattern = r"^[a-zA-Z0-9_]{3,20}$"
    return re.match(pattern, username) is not None

def validate_email(email):
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return re.match(pattern, email) is not None

def validate_phone_number(phone_number):
    # Nigerian format: starts with 0, 11 digits total
    pattern = r"^0\d{10}$"
    return re.match(pattern, phone_number) is not None

@register_bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "GET":
        return render_template("register.html")

    # Extract and strip data
    username = request.form.get("username", "").strip()
    first_name = request.form.get("first_name", "").strip()
    last_name = request.form.get("last_name", "").strip()
    email = request.form.get("email", "").strip()
    phone_number = request.form.get("phone_number", "").strip()
    password = request.form.get("password", "").strip()
    confirm_password = request.form.get("confirm_password", "").strip()

    # 1. Check if all fields are present
    if not all([username, first_name, last_name, email, phone_number, password, confirm_password]):
        flash("Please fill in all required fields.", "error")
        return render_template("register.html")

    # 2. Validate formats
    if not validate_username(username):
        flash("Invalid username. It should be 3 - 20 characters long (letters, numbers, underscore).", "error")
        return render_template("register.html")

    if not validate_email(email):
        flash("Invalid email address.", "error")
        return render_template("register.html")

    if not validate_phone_number(phone_number):
        flash("Invalid phone number. It should start with '0' and be 11 digits long.", "error")
        return render_template("register.html")

    if password != confirm_password:
        flash("Passwords do not match.", "error")
        return render_template("register.html")

    if len(password) < 8:
        flash("Password must be at least 8 characters long.", "error")
        return render_template("register.html")

    # 3. Check for duplicates in MongoDB
    if customers_collection.find_one({"username": username}):
        flash("Username already exists.", "error")
        return render_template("register.html")

    if customers_collection.find_one({"email": email}):
        flash("Email already exists. Please login.", "error")
        return render_template("register.html")

    if customers_collection.find_one({"phone_number": phone_number}):
        flash("Phone number already exists. Please login.", "error")
        return render_template("register.html")

    # 4. Hash password
    hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

    # 5. Create user document
    new_customer = {
        "username": username,
        "first_name": first_name,
        "last_name": last_name,
        "email": email,
        "phone_number": phone_number,
        "password_hash": hashed_password,  # Consistent key name
        "created_at": datetime.utcnow(),
        "last_login": None,
        "is_active": True,
        "role": "customer",
        "address": []
    }

    # 6. Insert into MongoDB
    try:
        customers_collection.insert_one(new_customer)
        
        # Success: Redirect to login page
        flash("Registration successful! Please login.", "success")
        return redirect(url_for('login.login'))
        
    except Exception as e:
        flash("An error occurred during registration. Please try again.", "error")
        return redirect(url_for('register.register'))