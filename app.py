from flask import Flask
import os
from routes.index import index_bp
from routes.customers import customers_bp
from routes.myorders import myorders_bp
from routes.register import register_bp
from routes.login import login_bp

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY")


app.register_blueprint(index_bp)
app.register_blueprint(myorders_bp)
app.register_blueprint(customers_bp)
app.register_blueprint(register_bp)
app.register_blueprint(login_bp)

if __name__ == '__main__':
    app.run(debug=True)
