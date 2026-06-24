from flask import Flask
from app.utils.minify import minify_css
from app.utils.data_loader import get_people

def create_app():

    app = Flask(__name__)

    minify_css()

    @app.context_processor
    def inject_pessoas():
        return {
            "pessoas": get_people()
        }

    from app.routes.home_page import home_bp
    app.register_blueprint(home_bp)

    return app