# SPOTQINGVIDEO/models/__init__.py
from .user_model import User
from .video_model import Video
from .transcription_model import TranscriptionSegment
from .translation_model import Translation
from .geopoint_model import GeoPoint
from .log_models import VideoViewLog, UserInteractionLog

# Vous pouvez également définir une liste __all__ si vous voulez contrôler ce qui est importé avec "from models import *"
# __all__ = [
#     'User', 'Video', 'TranscriptionSegment', 'Translation',
#     'GeoPoint', 'VideoViewLog', 'UserInteractionLog'
# ]