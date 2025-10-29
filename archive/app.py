# flask_app/app.py
from flask import Flask
from config import Config
from extensions import db, cors
from models import User, Video, TranscriptionSegment, Translation, GeoPoint, VideoViewLog, UserInteractionLog
from routes import register_blueprints

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)
    cors.init_app(app)

    with app.app_context():
        db.create_all()

    register_blueprints(app)

    @app.shell_context_processor
    def make_shell_context():
        return {
            'db': db, 'User': User, 'Video': Video,
            'TranscriptionSegment': TranscriptionSegment, 'Translation': Translation,
            'GeoPoint': GeoPoint, 'VideoViewLog': VideoViewLog,
            'UserInteractionLog': UserInteractionLog
        }
    return app

# Ce bloc n'est exécuté que si vous faites "python app.py"
# Pour "flask run", FLASK_APP doit pointer vers cette fonction factory ou une instance d'app.
# Si vous avez un fichier run.py ou si FLASK_APP=app:create_app
if __name__ == '__main__':
    flask_app = create_app()
    flask_app.run(debug=True)
