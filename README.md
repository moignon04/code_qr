# Générateur de Codes QR

Projet Python pour générer des codes QR à partir de liens, avec une interface web Flask.

## Installation

1. Créer un environnement virtuel Python :

```bash
python3 -m venv venv
```

2. Activer l'environnement virtuel :

**Sur macOS/Linux :**
```bash
source venv/bin/activate
```

**Sur Windows :**
```bash
venv\Scripts\activate
```

3. Installer les dépendances :

```bash
pip install -r requirements.txt
```

## Utilisation

### Interface Web (Recommandé)

Lancer l'application Flask :

```bash
python run.py
```

Puis ouvrir votre navigateur à l'adresse : `http://localhost:5001`

**Note :** Le port par défaut est 5001 (au lieu de 5000) car le port 5000 est souvent utilisé par AirPlay Receiver sur macOS. Vous pouvez changer le port en définissant la variable d'environnement `PORT` :

```bash
PORT=8080 python run.py
```

L'interface web permet de :
- Saisir une URL à encoder
- Personnaliser la taille et la bordure du QR code
- Visualiser le QR code généré
- Télécharger le QR code en PNG

### Utilisation en ligne de commande

#### Script de test

```bash
python main.py
```

Cela générera un fichier `test_qr_code.png` dans le répertoire courant.

#### Utilisation programmatique

```python
from qr_generator import generate_qr_code

# Générer un QR code
generate_qr_code(
    url="https://www.example.com",
    output_path="qr_code.png",
    size=10,
    border=4
)
```

## Paramètres

- `url` : Le lien à encoder dans le QR code (requis)
- `output_path` : Chemin de sortie du fichier PNG (requis)
- `size` : Taille du QR code (défaut: 10)
- `border` : Taille de la bordure en modules (défaut: 4)

## Structure du projet

```
code_qr/
├── .gitignore            # Fichiers à ignorer par Git
├── requirements.txt      # Dépendances Python
├── README.md             # Documentation du projet
├── qr_generator.py       # Module principal de génération QR
├── main.py               # Script de test en ligne de commande
├── run.py                # Point d'entrée pour l'application Flask
├── app/                  # Application Flask
│   ├── __init__.py
│   ├── app.py            # Application Flask principale
│   └── templates/        # Templates HTML
│       ├── base.html
│       └── index.html
└── static/               # Fichiers statiques
    └── qr_codes/         # QR codes générés
```

## Dépendances

- `qrcode[pil]` : Bibliothèque de génération QR avec support PNG
- `python-dotenv` : Gestion des variables d'environnement
- `Flask` : Framework web pour l'interface

## Configuration

Pour la production, définissez une variable d'environnement `SECRET_KEY` :

```bash
export SECRET_KEY="votre-clé-secrète-ici"
```

Ou créez un fichier `.env` :

```
SECRET_KEY=votre-clé-secrète-ici
```

## Fonctionnalités

- ✅ Interface web moderne et responsive
- ✅ Génération de QR codes à partir d'URLs
- ✅ Personnalisation de la taille et de la bordure
- ✅ Téléchargement des QR codes générés
- ✅ Validation des URLs
- ✅ Gestion d'erreurs avec messages clairs

## Déploiement

### 🚀 Déploiement depuis GitHub (Recommandé)

Le moyen le plus simple de déployer votre application est depuis GitHub vers des plateformes cloud gratuites :

📖 **[Guide complet de déploiement depuis GitHub](DEPLOY_GITHUB.md)**

**Plateformes supportées** :
- ✅ **Render.com** - Gratuit, déploiement automatique
- ✅ **Railway** - Gratuit avec $5 de crédits/mois
- ✅ **Vercel** - Gratuit, très rapide
- ✅ **Heroku** - Payant (gratuit jusqu'en 2022)
- ✅ **PythonAnywhere** - Gratuit pour débuter

**Fichiers de configuration créés** :
- `render.yaml` - Configuration Render.com
- `railway.json` - Configuration Railway
- `Procfile` - Pour Heroku et autres
- `.github/workflows/deploy.yml` - GitHub Actions

### 📤 Déploiement manuel (amen.fr, etc.)

Pour un hébergement traditionnel, consultez :

📖 **[Guide de déploiement manuel](DEPLOY.md)**

**Fichiers de déploiement créés** :
- `wsgi.py` - Interface WSGI pour les serveurs web
- `.htaccess` - Configuration Apache (si nécessaire)
- `requirements.txt` - Inclut Gunicorn pour la production

## Prochaines améliorations possibles

- Support de formats supplémentaires (SVG, etc.)
- Personnalisation des couleurs et styles
- Génération en lot
- API REST pour intégration
- Nettoyage automatique des QR codes anciens
