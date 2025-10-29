# Documentation de l'API SpotQingVideo

Bienvenue sur la documentation de l'API SpotQingVideo. Cette API permet de gérer les données relatives aux vidéos, utilisateurs, transcriptions, et points géographiques.

**Préfixe de base de l'API :** `/api/v1`

**Formats de Données :** Toutes les requêtes et réponses utilisent le format JSON.

**Codes de Statut Courants :**
*   `200 OK`: La requête a réussi.
*   `201 Created`: La ressource a été créée avec succès.
*   `204 No Content`: La requête a réussi mais il n'y a pas de contenu à retourner (souvent pour les suppressions).gemini
*   `400 Bad Request`: La requête est malformée (ex: JSON invalide, champs manquants).
*   `401 Unauthorized`: Authentification requise et échouée ou non fournie. (Non implémenté dans ces exemples)
*   `403 Forbidden`: Authentifié mais pas autorisé à accéder à la ressource. (Non implémenté dans ces exemples)
*   `404 Not Found`: La ressource demandée n'existe pas.
*   `409 Conflict`: Conflit avec l'état actuel de la ressource (ex: tentative de créer une ressource qui existe déjà avec un identifiant unique).
*   `500 Internal Server Error`: Une erreur s'est produite côté serveur.

---

## 1. Routes Principales

Préfixe: `/api/v1`

### `GET /`
*   **Description:** Point d'entrée de l'API, retourne un message de bienvenue et des informations de version.
*   **Réponse Succès (200 OK):**
    ```json
    {
        "message": "Bienvenue sur l'API SpotQingVideo!",
        "version": "1.0",
        "documentation": "/api/v1/docs" // Exemple de lien vers cette doc si servie par l'API
    }
    ```

---

## 2. Vidéos

Préfixe: `/api/v1/videos`

### `GET /`
*   **Description:** Récupère une liste paginée de toutes les vidéos.
*   **Paramètres de requête:**
    *   `page` (optionnel, entier, défaut: 1): Numéro de la page.
    *   `per_page` (optionnel, entier, défaut: 10): Nombre d'éléments par page.
*   **Réponse Succès (200 OK):**
    ```json
    {
        "videos": [ /* ... liste d'objets vidéo ... */ ],
        "total_videos": 100,
        "current_page": 1,
        "per_page": 10,
        "total_pages": 10
    }
    ```
    *   **Objet Vidéo:**
        ```json
        {
            "id": 1,
            "youtube_id": "dQw4w9WgXcQ",
            "title": "Never Gonna Give You Up",
            "description": "Rick Astley's classic music video.",
            "thumbnail_url": "https://i.ytimg.com/vi/dQw4w9WgXcQ/hqdefault.jpg",
            "duration": 212, // en secondes
            "channel_name": "RickAstleyVEVO",
            "views_on_platform": 150,
            "likes_on_platform": 25,
            "added_to_platform_at": "2023-10-27T10:00:00Z", // Format ISO 8601 UTC
            "last_viewed_at": "2023-10-28T12:30:00Z", // Format ISO 8601 UTC
            "uploader_id": null // ou l'ID de l'utilisateur
        }
        ```

### `GET /<video_id>`
*   **Description:** Récupère les détails d'une vidéo spécifique.
*   **Paramètres d'URL:** `video_id` (entier, requis).
*   **Réponse Succès (200 OK):** Objet Vidéo (voir ci-dessus).
*   **Réponse Erreur (404 Not Found).**

### `POST /`
*   **Description:** Crée une nouvelle vidéo.
*   **Corps de la Requête (JSON):**
    ```json
    {
        "youtube_id": "string", // Requis
        "title": "string", // Requis
        "description": "string", // Optionnel
        "thumbnail_url": "string (url)", // Optionnel
        "duration": "integer (secondes)", // Optionnel
        "channel_name": "string" // Optionnel
        // "uploader_id": "integer" // Optionnel, si authentification
    }
    ```
*   **Réponse Succès (201 Created):** `{ "message": "Vidéo créée...", "video": { /* objet vidéo créé */ } }`
*   **Réponses Erreur (400 Bad Request, 409 Conflict).**

### `PUT /<video_id>`
*   **Description:** Met à jour une vidéo existante.
*   **Paramètres d'URL:** `video_id` (entier, requis).
*   **Corps de la Requête (JSON):** (Champs à mettre à jour, cf. objet vidéo)
*   **Réponse Succès (200 OK):** `{ "message": "Vidéo mise à jour...", "video": { /* objet vidéo mis à jour */ } }`
*   **Réponses Erreur (400 Bad Request, 404 Not Found).**

### `DELETE /<video_id>`
*   **Description:** Supprime une vidéo et ses données associées.
*   **Paramètres d'URL:** `video_id` (entier, requis).
*   **Réponse Succès (200 OK ou 204 No Content):** `{ "message": "Vidéo supprimée..." }`
*   **Réponse Erreur (404 Not Found).**

### Segments de Transcription (d'une Vidéo)

#### `GET /<video_id>/transcriptions`
*   **Description:** Récupère tous les segments de transcription d'une vidéo.
*   **Paramètres d'URL:** `video_id` (entier, requis).
*   **Réponse Succès (200 OK):**
    ```json
    [
        {
            "id": 101,
            "video_id": 1,
            "text": "Bonjour à tous !",
            "start_time": 2.5,
            "end_time": 4.1
        }
        // ... autres segments
    ]
    ```
*   **Réponse Erreur (404 Not Found pour la vidéo).**

#### `POST /<video_id>/transcriptions`
*   **Description:** Ajoute un segment de transcription à une vidéo.
*   **Paramètres d'URL:** `video_id` (entier, requis).
*   **Corps de la Requête (JSON):**
    ```json
    {
        "text": "string", // Requis
        "start_time": "float (secondes)", // Requis
        "end_time": "float (secondes)" // Requis
    }
    ```
*   **Réponse Succès (201 Created):** `{ "message": "Segment ajouté...", "segment": { /* objet segment créé */ } }`
*   **Réponses Erreur (400 Bad Request, 404 Not Found pour la vidéo).**

---

## 3. Utilisateurs

Préfixe: `/api/v1/users`

### `GET /`
*   **Description:** Récupère une liste de tous les utilisateurs (API potentiellement restreinte en production).
*   **Paramètres de requête (optionnels pour pagination):** `page`, `per_page`.
*   **Réponse Succès (200 OK):**
    ```json
    {
        "users": [
            {
                "id": 1,
                "username": "testuser",
                "email": "test@example.com", // Peut être omis pour la confidentialité
                "created_at": "2023-10-26T14:30:00Z",
                "uploaded_videos_count": 5 // Exemple de donnée agrégée
            }
            // ... autres utilisateurs
        ],
        "total_users": 50, /* ... champs de pagination ... */
    }
    ```

### `GET /<user_id>`
*   **Description:** Récupère les détails d'un utilisateur spécifique.
*   **Paramètres d'URL:** `user_id` (entier, requis).
*   **Réponse Succès (200 OK):** Objet Utilisateur (similaire à ci-dessus, potentiellement avec plus de détails).
*   **Réponse Erreur (404 Not Found).**

*(Note: Les routes POST, PUT, DELETE pour les utilisateurs (création de compte, mise à jour de profil) nécessiteraient une gestion de l'authentification et du hachage de mot de passe, non couvertes ici.)*

---

## 4. GeoPoints (Points Géographiques)

Préfixe: `/api/v1/geopoints`

### `GET /video/<video_id>`
*   **Description:** Récupère tous les GeoPoints associés à une vidéo spécifique.
*   **Paramètres d'URL:** `video_id` (entier, requis).
*   **Réponse Succès (200 OK):**
    ```json
    [
        {
            "id": 201,
            "video_id": 1,
            "latitude": 48.8584,
            "longitude": 2.2945,
            "start_time": 120.5,
            "end_time": 150.0,
            "description": "Tour Eiffel - Vue du Trocadéro"
        }
        // ... autres geopoints
    ]
    ```
*   **Réponse Erreur (404 Not Found pour la vidéo).**

### `POST /video/<video_id>`
*   **Description:** Crée un nouveau GeoPoint et l'associe à une vidéo.
*   **Paramètres d'URL:** `video_id` (entier, requis).
*   **Corps de la Requête (JSON):**
    ```json
    {
        "latitude": "float", // Requis
        "longitude": "float", // Requis
        "start_time": "float (secondes)", // Requis
        "end_time": "float (secondes)", // Requis
        "description": "string" // Optionnel
        // "created_by_user_id": "integer" // Optionnel, si authentification
    }
    ```
*   **Réponse Succès (201 Created):** `{ "message": "GeoPoint créé...", "geopoint": { /* objet geopoint créé */ } }`
*   **Réponses Erreur (400 Bad Request, 404 Not Found pour la vidéo).**

*(Note: Les routes PUT et DELETE pour les GeoPoints spécifiques (`/<geopoint_id>`) pourraient être ajoutées si nécessaire.)*

---