# Guide de déploiement sur amen.fr

Ce guide vous aidera à déployer votre application de génération de QR codes sur amen.fr.

## Prérequis

Avant de commencer, vérifiez avec le support d'amen.fr :
- ✅ Python est-il disponible ? (version 3.8 ou supérieure recommandée)
- ✅ Les applications WSGI sont-elles supportées ?
- ✅ Quel serveur web est utilisé ? (Apache, Nginx)
- ✅ Avez-vous accès SSH ou uniquement FTP ?
- ✅ Comment installer les dépendances Python ? (pip, virtualenv)

## Étapes de déploiement

### 1. Préparer les fichiers localement

Assurez-vous que tous les fichiers sont prêts :
```bash
# Vérifier la structure
ls -la
# Vous devriez voir : app/, static/, wsgi.py, requirements.txt, etc.
```

### 2. Uploader les fichiers

#### Option A : Via FTP/SFTP
1. Connectez-vous à votre espace d'hébergement amen.fr via FTP
2. Uploadez tous les fichiers dans le répertoire web (généralement `www/` ou `public_html/`)
3. Assurez-vous que la structure de dossiers est préservée :
   ```
   www/
   ├── app/
   │   ├── __init__.py
   │   ├── app.py
   │   └── templates/
   ├── static/
   │   └── qr_codes/
   ├── wsgi.py
   ├── requirements.txt
   └── .htaccess
   ```

#### Option B : Via Git (si supporté)
```bash
git init
git add .
git commit -m "Initial commit"
# Puis suivez les instructions d'amen.fr pour connecter votre dépôt
```

### 3. Installer les dépendances Python

Selon la configuration d'amen.fr, vous devrez peut-être :

#### Via SSH (si disponible) :
```bash
# Se connecter en SSH
ssh votre-utilisateur@votre-domaine.amen.fr

# Créer un environnement virtuel (si autorisé)
python3 -m venv venv
source venv/bin/activate

# Installer les dépendances
pip install -r requirements.txt
```

#### Via le panneau de contrôle :
- Certains hébergeurs permettent d'installer les dépendances via leur interface
- Consultez la documentation d'amen.fr pour cette option

### 4. Configurer le serveur web

#### Pour Apache (mod_wsgi)
Le fichier `.htaccess` est déjà créé, mais vous devrez peut-être :
1. Vérifier que `mod_wsgi` est activé
2. Configurer le chemin vers votre application Python
3. Adapter le fichier `.htaccess` selon les instructions d'amen.fr

#### Pour Nginx + Gunicorn
Si amen.fr utilise Nginx, vous devrez peut-être :
1. Créer un fichier de configuration Nginx
2. Lancer Gunicorn comme service
3. Consulter la documentation d'amen.fr pour les spécificités

### 5. Configurer les variables d'environnement

Créez un fichier `.env` sur le serveur (ou configurez via le panneau) :
```env
SECRET_KEY=votre-clé-secrète-très-longue-et-aléatoire
FLASK_DEBUG=False
PORT=5000
```

**Important** : Changez `SECRET_KEY` par une clé aléatoire sécurisée !

### 6. Configurer les permissions

Assurez-vous que les permissions sont correctes :
```bash
# Donner les permissions d'écriture au dossier qr_codes
chmod 755 static/qr_codes
chmod 644 wsgi.py
chmod 644 app/app.py
```

### 7. Tester l'application

1. Visitez votre domaine : `https://votre-domaine.amen.fr`
2. Testez la génération d'un QR code
3. Vérifiez les logs d'erreur si nécessaire

## Dépannage

### Erreur 500 (Internal Server Error)
- Vérifiez les logs d'erreur du serveur
- Vérifiez que toutes les dépendances sont installées
- Vérifiez que les permissions des fichiers sont correctes
- Vérifiez que le chemin vers Python est correct dans la configuration WSGI

### Les QR codes ne s'affichent pas
- Vérifiez que le dossier `static/qr_codes/` existe et est accessible en écriture
- Vérifiez les permissions : `chmod 755 static/qr_codes`
- Vérifiez la configuration des fichiers statiques dans `app/app.py`

### Module non trouvé
- Vérifiez que toutes les dépendances dans `requirements.txt` sont installées
- Vérifiez que le chemin Python dans `wsgi.py` est correct

## Support

Si vous rencontrez des problèmes :
1. Consultez les logs d'erreur du serveur
2. Contactez le support technique d'amen.fr
3. Vérifiez leur documentation sur le déploiement d'applications Python

## Notes importantes

- ⚠️ **Sécurité** : Changez la `SECRET_KEY` en production
- ⚠️ **Debug** : Désactivez le mode debug (`FLASK_DEBUG=False`) en production
- ⚠️ **Nettoyage** : Pensez à nettoyer régulièrement les QR codes générés dans `static/qr_codes/`
- ⚠️ **Backup** : Faites des sauvegardes régulières de votre application

## Alternative : Déploiement sur d'autres plateformes

Si amen.fr ne supporte pas Python/Flask, considérez :
- **Heroku** : Déploiement gratuit pour applications Python
- **PythonAnywhere** : Hébergement spécialisé Python
- **Railway** : Déploiement simple avec support Python
- **Render** : Hébergement gratuit avec support Flask

Pour ces plateformes, le fichier `wsgi.py` et `requirements.txt` sont déjà prêts !
