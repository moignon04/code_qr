"""
Point d'entrée pour lancer l'application Flask.
"""

import os
from app.app import app

if __name__ == '__main__':
    # Utiliser le port 5001 par défaut (5000 est souvent utilisé par AirPlay sur macOS)
    port = int(os.environ.get('PORT', 5001))
    app.run(debug=True, host='0.0.0.0', port=port)
