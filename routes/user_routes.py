# SPOTQINGVIDEO/routes/user_routes.py
from flask import Blueprint, jsonify, current_app, render_template
from models import User, Video # Importez les modèles nécessaires

user_bp = Blueprint('user_routes', __name__)

# GET tous les utilisateurs (API - attention à la confidentialité)
@user_bp.route('/api', methods=['GET'])
def get_users_api():
    # En production, vous voudriez probablement restreindre cette route ou ne pas exposer toutes les infos.
    try:
        users = User.query.all()
        return jsonify([{
            "id": u.id,
            "username": u.username,
            "email": u.email, # Peut-être à masquer ou omettre pour l'API publique
            "created_at": u.created_at.isoformat() if u.created_at else None,
            "uploaded_videos_count": u.uploaded_videos.count()
        } for u in users])
    except Exception as e:
        current_app.logger.error(f"API Erreur get_users: {e}")
        return jsonify({"error": "Erreur serveur"}), 500

# GET un utilisateur spécifique par ID (page de profil par exemple)
@user_bp.route('/<int:user_id>', methods=['GET'])
def get_user_profile(user_id):
    user = User.query.get_or_404(user_id)
    # Récupérer les vidéos uploadées par cet utilisateur
    user_videos = Video.query.filter_by(added_by_user_id=user.id).order_by(Video.added_to_platform_at.desc()).all()
    return render_template('user_profile.html', user=user, videos=user_videos, title=f"Profil de {user.username}")