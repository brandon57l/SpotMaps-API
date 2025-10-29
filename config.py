# flask_app/config.py
import os
from dotenv import load_dotenv

# Charger les variables d'environnement si vous utilisez un .env local pour flask_app
# basedir = os.path.abspath(os.path.dirname(__file__))
# load_dotenv(os.path.join(basedir, '.env_flask')) # ex: .env_flask

class Config:
    SECRET_KEY = os.environ.get('FLASK_SECRET_KEY') or 'une-cle-secrete-pour-dev-flask'
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
        'sqlite:///' + os.path.join(os.path.abspath(os.path.dirname(__file__)), 'app.db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_ECHO = os.environ.get('FLASK_DEBUG') == '1'

    # Configuration CORS
    # Pour le développement, vous pouvez autoriser toutes les origines :
    CORS_RESOURCES = {r"/api/*": {"origins": "*"}} # Autorise tout pour les routes sous /api/
    # En production, soyez plus spécifique :
    # CORS_ORIGINS = [
    #     "https://votre-app-react.vercel.app",
    #     "http://localhost:3000" # Pour le dev React local
    # ]
    # CORS_SUPPORTS_CREDENTIALS = True # Si utilise des cookies/sessions avec CORS