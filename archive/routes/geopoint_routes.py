# SPOTQINGVIDEO/routes/geopoint_routes.py
from flask import Blueprint, jsonify, request, abort, current_app
from models import GeoPoint, Video
from extensions import db

geopoint_bp = Blueprint('geopoint_routes', __name__)

# POST pour créer un GeoPoint pour une vidéo spécifique
@geopoint_bp.route('/video/<int:video_id>', methods=['POST'])
def create_geopoint_for_video(video_id):
    video = Video.query.get_or_404(video_id) # S'assurer que la vidéo existe
    data = request.get_json()

    required_fields = ['latitude', 'longitude', 'start_time', 'end_time']
    if not data or not all(field in data for field in required_fields):
        abort(400, description=f"Les champs requis sont : {', '.join(required_fields)}")

    try:
        new_geopoint = GeoPoint(
            video_id=video.id, # ou video=video
            latitude=float(data['latitude']),
            longitude=float(data['longitude']),
            start_time=float(data['start_time']),
            end_time=float(data['end_time']),
            description=data.get('description')
            # created_by_user_id=current_user.id # Si authentification
        )
        db.session.add(new_geopoint)
        db.session.commit()
        return jsonify({
            "message": "GeoPoint créé avec succès",
            "geopoint_id": new_geopoint.id,
            "video_id": new_geopoint.video_id
        }), 201
    except ValueError:
        return jsonify({"error": "Latitude, longitude, start_time ou end_time n'est pas un nombre valide."}), 400
    except Exception as e:
        db.session.rollback()
        current_app.logger.error(f"API Erreur create_geopoint: {e}")
        return jsonify({"error": "Erreur serveur"}), 500

# GET tous les GeoPoints pour une vidéo spécifique
@geopoint_bp.route('/video/<int:video_id>', methods=['GET'])
def get_geopoints_for_video(video_id):
    video = Video.query.get_or_404(video_id)
    try:
        geopoints = GeoPoint.query.filter_by(video_id=video.id).order_by(GeoPoint.start_time).all()
        return jsonify([{
            "id": gp.id, "latitude": gp.latitude, "longitude": gp.longitude,
            "start_time": gp.start_time, "end_time": gp.end_time,
            "description": gp.description
        } for gp in geopoints])
    except Exception as e:
        current_app.logger.error(f"API Erreur get_geopoints_for_video: {e}")
        return jsonify({"error": "Erreur serveur"}), 500

# PUT pour mettre à jour un GeoPoint spécifique
@geopoint_bp.route('/<int:geopoint_id>', methods=['PUT'])
def update_geopoint(geopoint_id):
    geopoint = GeoPoint.query.get_or_404(geopoint_id)
    data = request.get_json()

    if not data:
        abort(400, description="Aucune donnée fournie pour la mise à jour.")

    try:
        geopoint.latitude = float(data.get('latitude', geopoint.latitude))
        geopoint.longitude = float(data.get('longitude', geopoint.longitude))
        geopoint.start_time = float(data.get('start_time', geopoint.start_time))
        geopoint.end_time = float(data.get('end_time', geopoint.end_time))
        geopoint.description = data.get('description', geopoint.description)
        
        db.session.commit()
        
        return jsonify({
            "message": "GeoPoint mis à jour avec succès",
            "geopoint": {
                "id": geopoint.id, "latitude": geopoint.latitude, "longitude": geopoint.longitude,
                "start_time": geopoint.start_time, "end_time": geopoint.end_time,
                "description": geopoint.description
            }
        })
    except ValueError:
        return jsonify({"error": "Une des valeurs numériques n'est pas valide."}), 400
    except Exception as e:
        db.session.rollback()
        current_app.logger.error(f"API Erreur update_geopoint: {e}")
        return jsonify({"error": "Erreur serveur"}), 500

# DELETE pour supprimer un GeoPoint spécifique
@geopoint_bp.route('/<int:geopoint_id>', methods=['DELETE'])
def delete_geopoint(geopoint_id):
    geopoint = GeoPoint.query.get_or_404(geopoint_id)
    try:
        db.session.delete(geopoint)
        db.session.commit()
        return jsonify({"message": "GeoPoint supprimé avec succès"}), 200
    except Exception as e:
        db.session.rollback()
        current_app.logger.error(f"API Erreur delete_geopoint: {e}")
        return jsonify({"error": "Erreur serveur"}), 500
