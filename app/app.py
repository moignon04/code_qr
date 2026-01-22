"""
Application Flask pour l'interface web de génération de QR codes.
"""

import os
import uuid
from flask import Flask, render_template, request, send_file, flash, redirect, url_for
from pathlib import Path
import sys

# Ajouter le répertoire parent au path pour importer qr_generator
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from qr_generator import generate_qr_code, validate_url

# Configuration du dossier static à la racine du projet
BASE_DIR = Path(__file__).parent.parent
STATIC_DIR = BASE_DIR / 'static'

app = Flask(__name__, static_folder=str(STATIC_DIR), static_url_path='/static')

# Configuration de la clé secrète (à changer en production)
app.secret_key = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')

# Configuration pour la production
app.config['DEBUG'] = os.environ.get('FLASK_DEBUG', 'False').lower() == 'true'

# Créer le dossier pour stocker les QR codes générés
QR_OUTPUT_DIR = STATIC_DIR / 'qr_codes'
QR_OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


@app.route('/')
def index():
    """Page d'accueil avec le formulaire de génération."""
    return render_template('index.html')


@app.route('/generate', methods=['POST'])
def generate():
    """Génère un QR code à partir des données du formulaire."""
    url = request.form.get('url', '').strip()
    size = request.form.get('size', '10', type=int)
    border = request.form.get('border', '4', type=int)
    
    # Validation de l'URL
    if not url:
        flash('Veuillez entrer une URL', 'error')
        return redirect(url_for('index'))
    
    if not validate_url(url):
        flash('URL invalide. Veuillez entrer une URL valide (ex: https://example.com)', 'error')
        return redirect(url_for('index'))
    
    # Validation des paramètres
    if size < 1 or size > 20:
        flash('La taille doit être entre 1 et 20', 'error')
        return redirect(url_for('index'))
    
    if border < 0 or border > 10:
        flash('La bordure doit être entre 0 et 10', 'error')
        return redirect(url_for('index'))
    
    try:
        # Générer un nom de fichier unique
        filename = f"qr_{uuid.uuid4().hex[:8]}.png"
        output_path = QR_OUTPUT_DIR / filename
        
        # Générer le QR code
        generate_qr_code(
            url=url,
            output_path=str(output_path),
            size=size,
            border=border
        )
        
        # Retourner la page avec le QR code généré
        return render_template('index.html', 
                             qr_code_url=f'/static/qr_codes/{filename}',
                             original_url=url,
                             size=size,
                             border=border)
        
    except ValueError as e:
        flash(f'Erreur de validation: {str(e)}', 'error')
        return redirect(url_for('index'))
    except Exception as e:
        flash(f'Erreur lors de la génération: {str(e)}', 'error')
        return redirect(url_for('index'))


@app.route('/download/<filename>')
def download(filename):
    """Permet de télécharger le QR code généré."""
    file_path = QR_OUTPUT_DIR / filename
    
    if not file_path.exists():
        flash('Fichier non trouvé', 'error')
        return redirect(url_for('index'))
    
    return send_file(file_path, as_attachment=True, download_name=filename)


if __name__ == '__main__':
    # Utiliser le port 5001 par défaut (5000 est souvent utilisé par AirPlay sur macOS)
    port = int(os.environ.get('PORT', 5001))
    app.run(debug=True, host='0.0.0.0', port=port)
