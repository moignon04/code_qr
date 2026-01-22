# Déploiement depuis GitHub

Ce guide vous explique comment déployer votre application de génération de QR codes depuis GitHub vers différentes plateformes.

## 📋 Prérequis

1. **Créer un dépôt GitHub**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git branch -M main
   git remote add origin https://github.com/VOTRE-USERNAME/code_qr.git
   git push -u origin main
   ```

2. **Fichiers de configuration déjà créés** :
   - ✅ `render.yaml` - Pour Render.com
   - ✅ `railway.json` - Pour Railway
   - ✅ `Procfile` - Pour Heroku et autres plateformes
   - ✅ `runtime.txt` - Version Python
   - ✅ `.github/workflows/deploy.yml` - GitHub Actions

## 🚀 Options de déploiement

### Option 1 : Render.com (Recommandé - Gratuit)

**Avantages** : Gratuit, déploiement automatique depuis GitHub, SSL inclus

1. **Créer un compte** : https://render.com
2. **Connecter GitHub** :
   - Allez dans "New" → "Web Service"
   - Connectez votre dépôt GitHub
   - Render détectera automatiquement `render.yaml`
3. **Configurer les variables d'environnement** :
   - `SECRET_KEY` : Générée automatiquement ou définissez-la manuellement
   - `FLASK_DEBUG` : `False`
4. **Déployer** :
   - Cliquez sur "Create Web Service"
   - Le déploiement se fera automatiquement
5. **URL** : Votre app sera disponible sur `https://votre-app.onrender.com`

**Note** : Les apps gratuites s'endorment après 15 minutes d'inactivité.

---

### Option 2 : Railway (Recommandé - Gratuit avec crédits)

**Avantages** : Gratuit avec $5 de crédits/mois, déploiement automatique, très simple

1. **Créer un compte** : https://railway.app
2. **Connecter GitHub** :
   - Cliquez sur "New Project"
   - Sélectionnez "Deploy from GitHub repo"
   - Choisissez votre dépôt
3. **Configuration automatique** :
   - Railway détectera automatiquement `railway.json` et `Procfile`
   - Installera les dépendances automatiquement
4. **Variables d'environnement** :
   - Allez dans "Variables"
   - Ajoutez `SECRET_KEY` (générez une clé aléatoire)
   - Ajoutez `FLASK_DEBUG=False`
5. **Déploiement** :
   - Le déploiement se fait automatiquement à chaque push
   - Railway vous donnera une URL automatique

---

### Option 3 : Vercel (Gratuit)

**Avantages** : Gratuit, très rapide, excellent pour les apps web

1. **Créer un compte** : https://vercel.com
2. **Installer Vercel CLI** (optionnel) :
   ```bash
   npm i -g vercel
   ```
3. **Connecter GitHub** :
   - Allez sur vercel.com
   - "Add New Project"
   - Importez votre dépôt GitHub
4. **Configuration** :
   - Framework Preset : "Other"
   - Build Command : `pip install -r requirements.txt`
   - Output Directory : laissez vide
   - Install Command : `pip install -r requirements.txt`
5. **Variables d'environnement** :
   - Ajoutez `SECRET_KEY` dans les settings
6. **Déployer** : Cliquez sur "Deploy"

**Note** : Vercel est optimisé pour les apps serverless. Vous devrez peut-être adapter la configuration.

---

### Option 4 : Heroku (Payant après 2022)

**Avantages** : Très populaire, bien documenté

1. **Créer un compte** : https://heroku.com
2. **Installer Heroku CLI** :
   ```bash
   # macOS
   brew tap heroku/brew && brew install heroku
   ```
3. **Se connecter** :
   ```bash
   heroku login
   ```
4. **Créer l'application** :
   ```bash
   heroku create votre-app-name
   ```
5. **Configurer les variables** :
   ```bash
   heroku config:set SECRET_KEY="votre-clé-secrète"
   heroku config:set FLASK_DEBUG=False
   ```
6. **Déployer** :
   ```bash
   git push heroku main
   ```

---

### Option 5 : PythonAnywhere (Gratuit avec limitations)

**Avantages** : Spécialisé Python, gratuit pour débuter

1. **Créer un compte** : https://www.pythonanywhere.com
2. **Uploader le code** :
   - Via Git : `git clone https://github.com/VOTRE-USERNAME/code_qr.git`
   - Ou via l'interface web
3. **Configurer l'application web** :
   - Allez dans "Web" → "Add a new web app"
   - Choisissez "Manual configuration" → Python 3.11
4. **Configurer WSGI** :
   - Éditez le fichier WSGI
   - Pointez vers `wsgi.py`
5. **Variables d'environnement** :
   - Créez un fichier `.env` ou configurez dans le fichier WSGI
6. **Relancer** : Cliquez sur "Reload"

---

## 🔧 Configuration des variables d'environnement

Sur toutes les plateformes, vous devrez configurer :

```env
SECRET_KEY=votre-clé-secrète-très-longue-et-aléatoire
FLASK_DEBUG=False
```

**Générer une SECRET_KEY sécurisée** :
```python
import secrets
print(secrets.token_hex(32))
```

---

## 🔄 Déploiement automatique

Une fois configuré, chaque push sur la branche `main` déclenchera automatiquement un nouveau déploiement sur :
- ✅ Render.com
- ✅ Railway
- ✅ Vercel
- ✅ Heroku (si configuré)

---

## 📝 Checklist avant le premier déploiement

- [ ] Code poussé sur GitHub
- [ ] `SECRET_KEY` générée et configurée
- [ ] `FLASK_DEBUG=False` en production
- [ ] Tous les fichiers de configuration présents (`render.yaml`, `Procfile`, etc.)
- [ ] `requirements.txt` à jour
- [ ] Testé localement avec `gunicorn wsgi:application`

---

## 🐛 Dépannage

### L'application ne démarre pas
- Vérifiez les logs de déploiement
- Vérifiez que `gunicorn` est dans `requirements.txt`
- Vérifiez que `wsgi.py` est à la racine du projet

### Erreur 500
- Vérifiez les logs de l'application
- Vérifiez que `SECRET_KEY` est définie
- Vérifiez les permissions du dossier `static/qr_codes/`

### Les QR codes ne s'affichent pas
- Vérifiez que le dossier `static/qr_codes/` est créé
- Vérifiez les permissions d'écriture
- Vérifiez la configuration des fichiers statiques

---

## 🎯 Recommandation

Pour commencer rapidement, je recommande **Railway** ou **Render.com** :
- ✅ Configuration minimale
- ✅ Déploiement automatique depuis GitHub
- ✅ Gratuit pour commencer
- ✅ SSL inclus
- ✅ Documentation claire

---

## 📚 Ressources

- [Documentation Render](https://render.com/docs)
- [Documentation Railway](https://docs.railway.app)
- [Documentation Vercel](https://vercel.com/docs)
- [Documentation Heroku](https://devcenter.heroku.com)
