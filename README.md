# Django CRUD Starter - API REST Utilisateurs

Application Django professionnelle avec Django REST Framework, ViewSets, pagination automatique et documentation Swagger.

## 🚀 Fonctionnalités

- **Django REST Framework** : API REST complète avec ViewSets
- **CRUD complet** : Créer, Lire, Mettre à jour et Supprimer des utilisateurs
- **Pagination automatique** : Pagination intégrée avec DRF
- **Recherche et filtres** : Recherche par nom/email, filtres et tri
- **Documentation Swagger** : Interface Swagger UI automatique
- **Admin Django** : Interface d'administration intégrée
- **Throttling** : Limitation de débit pour protéger l'API
- **Validation** : Validation automatique avec serializers DRF
- **Migrations** : Gestion des migrations de base de données
- **CORS** : Support des requêtes cross-origin

## 📋 Prérequis

- Python 3.8+
- PostgreSQL (hébergé en ligne)
- Variables d'environnement configurées

## 🔧 Installation

1. Cloner le projet
2. Installer les dépendances :
```bash
pip install -r requirements.txt
```

3. Configurer les variables d'environnement :
```bash
cp .env.example .env
```

4. Modifier le fichier `.env` :
```
DATABASE_URL=postgresql://user:password@host:port/database
SECRET_KEY=your-secret-key-here
DEBUG=False
ALLOWED_HOSTS=localhost,127.0.0.1
```

5. Appliquer les migrations :
```bash
python manage.py migrate
```

## 🏃 Démarrage

### Développement local
```bash
python manage.py runserver
```

### Production (avec Gunicorn)
```bash
gunicorn -w 3 -b 0.0.0.0:8000 myproject.wsgi:application
```

## 📡 API Endpoints

### Health Check
```http
GET /health/
```

### Documentation Swagger
```http
GET /api/docs/
```
Interface interactive pour tester l'API.

### Créer un utilisateur
```http
POST /api/users/
Content-Type: application/json

{
  "name": "John Doe",
  "email": "john@example.com",
  "phone": "+33612345678"
}
```

### Récupérer tous les utilisateurs (avec pagination)
```http
GET /api/users/?page=1
```

**Paramètres de pagination** :
- `page` : Numéro de page (défaut 1)
- Taille de page : 20 utilisateurs par page

**Réponse** :
```json
{
  "count": 150,
  "next": "http://localhost:8000/api/users/?page=2",
  "previous": null,
  "results": [...]
}
```

### Rechercher des utilisateurs
```http
GET /api/users/?search=john
```

### Filtrer et trier
```http
GET /api/users/?ordering=-created_at
GET /api/users/?search=doe&ordering=name
```

### Récupérer un utilisateur par ID
```http
GET /api/users/{id}/
```

### Mettre à jour un utilisateur
```http
PUT /api/users/{id}/
Content-Type: application/json

{
  "name": "Jane Doe",
  "email": "jane@example.com",
  "phone": "+33698765432"
}
```

**Mise à jour partielle (PATCH)** :
```http
PATCH /api/users/{id}/
Content-Type: application/json

{
  "phone": "+33698765432"
}
```

### Supprimer un utilisateur
```http
DELETE /api/users/{id}/
```

## 📦 Structure du projet

```
django-crud-starter/
├── myproject/
│   ├── __init__.py
│   ├── settings.py          # Configuration Django et DRF
│   ├── urls.py              # URLs principales et routeur
│   └── wsgi.py              # Point d'entrée WSGI
├── users/
│   ├── migrations/
│   │   ├── __init__.py
│   │   └── 0001_initial.py  # Migration initiale
│   ├── __init__.py
│   ├── admin.py             # Configuration admin Django
│   ├── apps.py              # Configuration de l'app
│   ├── models.py            # Modèle User
│   ├── serializers.py       # Serializers DRF
│   └── views.py             # ViewSets et vues
├── manage.py                # CLI Django
├── requirements.txt         # Dépendances
├── .env.example            # Template des variables
├── .gitignore              # Fichiers à ignorer
└── README.md               # Documentation
```

## 🛡️ Sécurité et Performance

### Throttling (Limitation de débit)
- **Anonymes** : 100 requêtes/heure
- **Authentifiés** : 1000 requêtes/heure

### Base de données
- Index sur la colonne `email` pour des recherches rapides
- Migrations Django pour la gestion du schéma
- Connection pooling avec `conn_max_age=600`

### Validation
- Validation automatique avec serializers DRF
- Validation d'unicité de l'email
- Validation des types de champs

### CORS
- Configuration CORS pour les requêtes cross-origin
- Méthodes autorisées : GET, POST, PUT, PATCH, DELETE

## 🎯 Fonctionnalités Django REST Framework

### ViewSets
Utilisation de `ModelViewSet` pour générer automatiquement :
- `list()` - GET /api/users/
- `create()` - POST /api/users/
- `retrieve()` - GET /api/users/{id}/
- `update()` - PUT /api/users/{id}/
- `partial_update()` - PATCH /api/users/{id}/
- `destroy()` - DELETE /api/users/{id}/

### Pagination
- Pagination automatique avec `PageNumberPagination`
- 20 résultats par page
- Liens `next` et `previous` dans la réponse

### Filtres et recherche
- **SearchFilter** : Recherche sur `name` et `email`
- **OrderingFilter** : Tri sur `id`, `name`, `email`, `created_at`
- **DjangoFilterBackend** : Filtres personnalisés

### Documentation automatique
- **Swagger UI** : Interface interactive à `/api/docs/`
- **OpenAPI Schema** : Schéma à `/api/schema/`
- Génération automatique avec `drf-spectacular`

## 🔧 Commandes utiles

### Créer un superutilisateur (admin)
```bash
python manage.py createsuperuser
```

### Accéder à l'admin Django
```
http://localhost:8000/admin/
```

### Créer de nouvelles migrations
```bash
python manage.py makemigrations
```

### Appliquer les migrations
```bash
python manage.py migrate
```

### Collecter les fichiers statiques
```bash
python manage.py collectstatic --noinput
```

## 🌐 Déploiement

Configuration pour votre plateforme :
- **Build command** : `pip install -r requirements.txt`
- **Pre-deploy command** : `python manage.py migrate`
- **Start command** : `gunicorn -w 3 -b 0.0.0.0:8000 myproject.wsgi:application`

Variables d'environnement requises :
- `DATABASE_URL` : URL de connexion PostgreSQL
- `SECRET_KEY` : Clé secrète Django (obligatoire en production)
- `DEBUG` : False en production
- `ALLOWED_HOSTS` : Domaines autorisés (séparés par des virgules)

## 📝 Best Practices

- **Architecture Django** : Structure standard avec apps modulaires
- **Django REST Framework** : ViewSets pour une API RESTful complète
- **Migrations** : Gestion versionnée du schéma de base de données
- **Admin intégré** : Interface d'administration Django
- **Serializers** : Validation et transformation des données
- **Throttling** : Protection contre les abus
- **Documentation** : Swagger UI automatique
- **CORS** : Support des applications front-end séparées
- **Pagination** : Performance optimisée pour les grandes listes
- **Filtres et recherche** : Fonctionnalités avancées intégrées

## 🆚 Avantages Django

- **ORM puissant** : Modèles Django avec migrations automatiques
- **Admin gratuit** : Interface d'administration complète
- **Écosystème mature** : Nombreux packages disponibles
- **DRF** : Framework REST le plus complet pour Python
- **Sécurité** : Protection CSRF, XSS, SQL injection intégrée
- **Scalabilité** : Architecture éprouvée pour grandes applications
- **Documentation** : Swagger UI automatique avec drf-spectacular

## 🔍 Différences avec Flask

Django offre une approche "batteries included" :
- ORM intégré vs connexions manuelles
- Admin Django vs pas d'interface admin
- Migrations automatiques vs gestion manuelle
- ViewSets DRF vs routes manuelles
- Documentation Swagger automatique
- Structure plus opiniâtre mais plus complète
