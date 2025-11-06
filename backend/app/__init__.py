from flask import Flask
from flask_cors import CORS
from config import config

def create_app(config_name='default'):
    app = Flask(__name__)
    app.config.from_object(config[config_name])
    
    # Enable CORS
    CORS(app)
    
    # Initialize database
    from .database import init_db
    init_db(app)
    
    # Register blueprints
    from .routes.tasks import tasks_bp
    from .routes.comments import comments_bp
    
    app.register_blueprint(tasks_bp, url_prefix='/api/tasks')
    app.register_blueprint(comments_bp, url_prefix='/api/comments')
    @app.route('/')
    def home():
        return "✅ Welcome to the Backend API — Server is Running!"
    return app