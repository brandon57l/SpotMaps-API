# flask_app/routes/main_routes.py
from flask import Blueprint, jsonify, render_template, current_app, render_template_string
import markdown
import os

main_bp = Blueprint('main_api', __name__)

@main_bp.route('/')
def api_home():
    api_base_url = current_app.config.get('API_BASE_URL', '/api/v1') 
    return jsonify({
        "message": "Bienvenue sur l'API SpotQingVideo!",
        "version": "1.0",
        "documentation_url": f"{api_base_url}/docs" 
    })

@main_bp.route('/docs')
def api_docs():
    current_app.logger.debug(f"DEBUG: current_app.root_path = {current_app.root_path}")
    
    markdown_file_name = 'README.md'

    docs_path = os.path.join(current_app.root_path, '.', markdown_file_name)
    
    normalized_docs_path = os.path.normpath(docs_path)
    current_app.logger.debug(f"DEBUG: Tentative de chargement de la documentation depuis : {normalized_docs_path}")

    try:
        with open(normalized_docs_path, 'r', encoding='utf-8') as f:
            md_content = f.read()
        
        html_content = markdown.markdown(
            md_content, 
            extensions=['fenced_code', 'tables', 'extra'] 
        )
        return render_template('api_docs.html', content=html_content)
    
    except FileNotFoundError:
        current_app.logger.error(f"Fichier '{markdown_file_name}' non trouvé à l'emplacement calculé : {normalized_docs_path}")
        # Renvoyer une page d'erreur HTML simple pour la doc non trouvée
        error_html = "<h1>Documentation non trouvée</h1><p>Le fichier de documentation spécifié n'a pas pu être localisé sur le serveur.</p>"
        return render_template_string(error_html), 404 # Nécessite from flask import render_template_string
    except Exception as e:
        current_app.logger.error(f"Erreur lors du rendu de la documentation depuis {normalized_docs_path}: {e}")
        error_html = "<h1>Erreur Serveur</h1><p>Une erreur interne s'est produite lors du chargement de la documentation.</p>"
        return render_template_string(error_html), 500 # Nécessite from flask import render_template_string