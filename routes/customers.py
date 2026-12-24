from flask import Blueprint, request, redirect, url_for, flash

customers_bp = Blueprint('customers', __name__)

@customers_bp.route('/customers', methods=['GET'])
def customers():
    query = request.args.get('q', '').strip()

    flash("Welcome,{'first_name'}")

    return redirect(url_for('index.index'))