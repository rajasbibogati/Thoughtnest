from flask import Flask
from flask_cors import CORS
from models import db  # import db
from routes.auth import auth_bp  # import routes
import os

app = Flask(__name__)

# ---------------- CORS ----------------
CORS(app, supports_credentials=True)


# ---------------- Database ----------------
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'database', 'app.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)  # initialize SQLAlchemy with app

# ---------------- Register Blueprints ----------------
app.register_blueprint(auth_bp)

# ---------------- Create tables ----------------
with app.app_context():
    db.create_all()  # this MUST run after db.init_app and imports

# ---------------- Run Flask ----------------
if __name__ == "__main__":
    app.run(debug=True)
