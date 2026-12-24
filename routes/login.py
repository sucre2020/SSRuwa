import bcrypt
from datetime import datetime

from flask import Blueprint, request, render_template, redirect, url_for, flash, session

from db.customers_database import customers_collection

login_bp = Blueprint("login", __name__)

@login_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        return render_template("login.html")

    phone = request.form.get("phone_number", "").strip()
    password = request.form.get("password", "").strip()

    if not phone or not password:
        flash("Phone number and password are required.", "error")
        return render_template("login.html")

    # 1. Find user by phone number
    user = customers_collection.find_one({"phone_number": phone})

    # 2. Verify user exists and password matches
    if user and bcrypt.checkpw(password.encode('utf-8'), user['password_hash']):
        
        # 3. Update last_login timestamp
        customers_collection.update_one(
            {"_id": user["_id"]},
            {"$set": {"last_login": datetime.utcnow()}}
        )
        
        # 4. Create Flask Session
        session['user_id'] = str(user['_id'])
        session['username'] = user.get('username')
        session['role'] = user.get('role', 'customer')
        session['is_active'] = user.get('is_active', False)

        # Optional: Redirect based on role
        if session['role'] == 'supplier':
            return redirect(url_for('suppliers.dashboard'))
        elif session['role'] == 'driver':
            return redirect(url_for('drivers.dashboard'))
        else:
            return redirect(url_for('customers.customers'))

    else:
        flash("Invalid phone number or password.", "error")
        return render_template("login.html")

@login_bp.route("/logout")
def logout():
    # Clear the session
    session.clear()
    flash("You have been logged out.", "success")
    return redirect(url_for('register.register'))