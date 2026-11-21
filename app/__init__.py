import os

from flask import Flask, render_template
from flask_login import LoginManager
from flask_sqlalchemy import SQLAlchemy
from flask_wtf.csrf import CSRFProtect

db = SQLAlchemy()
login_manager = LoginManager()
csrf = CSRFProtect()

login_manager.login_view = "auth.login"
login_manager.login_message = "Please log in to continue."
login_manager.login_message_category = "info"


def create_app(config_object="config.Config"):
    app = Flask(__name__)
    app.config.from_object(config_object)

    # sqlite needs the instance folder to exist before it can create the file
    project_root = os.path.dirname(app.root_path)
    os.makedirs(os.path.join(project_root, "instance"), exist_ok=True)

    db.init_app(app)
    login_manager.init_app(app)
    csrf.init_app(app)

    from .models import EVENT_TYPES, PRIORITIES
    from .auth import bp as auth_bp
    from .events import bp as events_bp
    from .gifts import bp as gifts_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(events_bp)
    app.register_blueprint(gifts_bp)

    @app.context_processor
    def inject_constants():
        return {"EVENT_TYPES": EVENT_TYPES, "PRIORITIES": PRIORITIES}

    @app.template_filter("rupees")
    def rupees(value):
        try:
            return "₹{:,.0f}".format(float(value))
        except (TypeError, ValueError):
            return "₹0"

    @app.template_filter("slug")
    def slug(value):
        return str(value).lower().replace(" ", "-")

    @app.route("/health")
    def health():
        return {"status": "ok"}

    @app.errorhandler(403)
    def forbidden(_e):
        return render_template("error.html", code=403,
                               message="That page belongs to someone else."), 403

    @app.errorhandler(404)
    def not_found(_e):
        return render_template("error.html", code=404,
                               message="We couldn't find what you were looking for."), 404

    with app.app_context():
        db.create_all()

    return app
