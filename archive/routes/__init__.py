# flask_app/routes/__init__.py
from flask import Flask, jsonify
from .main_routes import main_bp
from .video_routes import video_bp
from .user_routes import user_bp
from .geopoint_routes import geopoint_bp

API_PREFIX = "/api/v1" # Définir un préfixe global pour votre API

def register_blueprints(app: Flask):
    app.register_blueprint(main_bp, url_prefix=API_PREFIX) # La route d'accueil de l'API
    app.register_blueprint(video_bp, url_prefix=f'{API_PREFIX}/videos')
    app.register_blueprint(user_bp, url_prefix=f'{API_PREFIX}/users')
    app.register_blueprint(geopoint_bp, url_prefix=f'{API_PREFIX}/geopoints')