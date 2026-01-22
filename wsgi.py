"""
Fichier WSGI pour le déploiement de l'application Flask.
Ce fichier est utilisé par les serveurs web (Apache, Nginx) pour exécuter l'application.
"""

import sys
import os
from pathlib import Path

# Ajouter le répertoire du projet au path Python
BASE_DIR = Path(__file__).parent
sys.path.insert(0, str(BASE_DIR))

# Importer l'application Flask
from app.app import app

# Configuration pour la production
app.config['DEBUG'] = os.environ.get('FLASK_DEBUG', 'False').lower() == 'true'
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'change-this-secret-key-in-production')

# Application WSGI
application = app

if __name__ == "__main__":
    app.run()
