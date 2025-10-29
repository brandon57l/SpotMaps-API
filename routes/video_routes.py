# flask_app/routes/video_routes.py
from flask import Blueprint, jsonify, request, abort, current_app
from models import Video, TranscriptionSegment # Assurez-vous d'importer User si vous l'utilisez pour added_by_user_id
from extensions import db

video_bp = Blueprint('video_api_routes', __name__)

# === Fonctions d'aide (Optionnel, pour éviter la répétition) ===
def video_to_dict(video: Video):
    """Convertit un objet Video en dictionnaire pour la réponse JSON."""
    return {
        "id": video.id,
        "youtube_id": video.youtube_id,
        "title": video.title,
        "description": video.description,
        "thumbnail_url": video.thumbnail_url,
        "duration": video.duration,
        "channel_name": video.channel_name,
        "views_on_platform": video.views_on_platform,
        "likes_on_platform": video.likes_on_platform,
        "added_to_platform_at": video.added_to_platform_at.isoformat() if video.added_to_platform_at else None,
        "last_viewed_at": video.last_viewed_at.isoformat() if video.last_viewed_at else None,
        "uploader_id": video.added_by_user_id,
    }

def transcription_segment_to_dict(segment: TranscriptionSegment):
    """Convertit un objet TranscriptionSegment en dictionnaire."""
    return {
        "id": segment.id,
        "video_id": segment.video_id,
        "text": segment.text,
        "start_time": segment.start_time,
        "end_time": segment.end_time
    }

# === Routes pour les Vidéos ===

@video_bp.route('/', methods=['GET'])
def get_videos():
    """Récupère une liste de toutes les vidéos."""
    try:
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)
        
        videos_pagination = Video.query.order_by(Video.title).paginate(page=page, per_page=per_page, error_out=False)
        videos = videos_pagination.items
        
        return jsonify({
            "videos": [video_to_dict(v) for v in videos],
            "total_videos": videos_pagination.total,
            "current_page": videos_pagination.page,
            "per_page": videos_pagination.per_page,
            "total_pages": videos_pagination.pages
        })
    except Exception as e:
        current_app.logger.error(f"API Erreur get_videos: {e}")
        return jsonify({"error": "Erreur serveur lors de la récupération des vidéos"}), 500

@video_bp.route('/<int:video_id>', methods=['GET'])
def get_video(video_id):
    """Récupère les détails d'une vidéo spécifique par son ID."""
    video = Video.query.get_or_404(video_id, description=f"Vidéo avec ID {video_id} non trouvée.")
    return jsonify(video_to_dict(video))

@video_bp.route('/', methods=['POST'])
def create_video():
    """Crée une nouvelle vidéo."""
    data = request.get_json()
    if not data:
        abort(400, description="Aucune donnée JSON fournie.")
    
    required_fields = ['youtube_id', 'title']
    for field in required_fields:
        if field not in data or not data[field]:
            abort(400, description=f"Le champ '{field}' est manquant ou vide.")

    if Video.query.filter_by(youtube_id=data['youtube_id']).first():
        abort(409, description=f"Une vidéo avec youtube_id '{data['youtube_id']}' existe déjà.")

    try:
        new_video = Video(
            youtube_id=data['youtube_id'],
            title=data['title'],
            description=data.get('description'),
            thumbnail_url=data.get('thumbnail_url'),
            duration=data.get('duration'),
            channel_name=data.get('channel_name')
        )
        db.session.add(new_video)
        db.session.commit()
        return jsonify({"message": "Vidéo créée avec succès", "video": video_to_dict(new_video)}), 201
    except Exception as e:
        db.session.rollback()
        current_app.logger.error(f"API Erreur create_video: {e}")
        return jsonify({"error": "Erreur lors de la création de la vidéo"}), 500

@video_bp.route('/<int:video_id>', methods=['PUT'])
def update_video(video_id):
    """Met à jour les détails d'une vidéo existante."""
    video = Video.query.get_or_404(video_id, description=f"Vidéo avec ID {video_id} non trouvée.")
    data = request.get_json()
    if not data:
        abort(400, description="Aucune donnée JSON fournie pour la mise à jour.")

    try:
        if 'title' in data: video.title = data['title']
        if 'description' in data: video.description = data['description']
        # ... (autres champs)
        db.session.commit()
        return jsonify({"message": f"Vidéo '{video.title}' mise à jour.", "video": video_to_dict(video)})
    except Exception as e:
        db.session.rollback()
        current_app.logger.error(f"API Erreur update_video: {e}")
        return jsonify({"error": "Erreur lors de la mise à jour"}), 500

@video_bp.route('/<int:video_id>', methods=['DELETE'])
def delete_video(video_id):
    """Supprime une vidéo existante."""
    video = Video.query.get_or_404(video_id, description=f"Vidéo avec ID {video_id} non trouvée.")
    try:
        title = video.title
        db.session.delete(video)
        db.session.commit()
        return jsonify({"message": f"Vidéo '{title}' supprimée."})
    except Exception as e:
        db.session.rollback()
        current_app.logger.error(f"API Erreur delete_video: {e}")
        return jsonify({"error": "Erreur lors de la suppression"}), 500

# === Routes pour les Segments de Transcription liés à une Vidéo ===
# ... (routes de transcription existantes) ...

# === NOUVELLE ROUTE ===
@video_bp.route('/yt/<string:youtube_id>', methods=['GET'])
def get_or_create_video_by_yt_id(youtube_id):
    """
    Récupère une vidéo par son youtube_id.
    Si elle n'existe pas, la crée avec des informations de base.
    """
    video = Video.query.filter_by(youtube_id=youtube_id).first()

    if video:
        return jsonify(video_to_dict(video))
    else:
        try:
            new_video = Video(
                youtube_id=youtube_id,
                title=f"Vidéo {youtube_id}", # Placeholder
                description="Description à compléter.",
            )
            db.session.add(new_video)
            db.session.commit()
            current_app.logger.info(f"Nouvelle vidéo créée pour youtube_id: {youtube_id}")
            return jsonify(video_to_dict(new_video)), 201
        except Exception as e:
            db.session.rollback()
            current_app.logger.error(f"API Erreur get_or_create_video_by_yt_id: {e}")
            return jsonify({"error": "Erreur lors de la création de la vidéo"}), 500