from flask import Flask

def create_app():
    app = Flask(__name__)

    from app.routes import scanBp
    app.register_blueprint(scanBp)

    return app