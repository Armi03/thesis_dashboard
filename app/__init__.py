from flask import Flask
import os
from config import Config
from .db import close_db

def create_app():
    app = Flask(
        __name__,
        instance_relative_config=True,
        template_folder=os.path.join(os.getcwd(), "templates"),
        static_folder=os.path.join(os.getcwd(), "static")
    )

    app.config.from_object(Config)

    from .routes import main
    app.register_blueprint(main)

    app.teardown_appcontext(close_db)

    return app