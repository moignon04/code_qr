# Configuration Git et GitHub

Guide rapide pour mettre votre projet sur GitHub et le déployer.

## 📦 Initialiser le dépôt Git

Si ce n'est pas déjà fait :

```bash
# Initialiser Git
git init

# Ajouter tous les fichiers (sauf ceux dans .gitignore)
git add .

# Premier commit
git commit -m "Initial commit: Générateur de QR codes avec interface Flask"

# Renommer la branche principale (si nécessaire)
git branch -M main
```

## 🔗 Créer le dépôt sur GitHub

1. Allez sur https://github.com
2. Cliquez sur "New repository"
3. Nommez-le (ex: `code_qr` ou `qr-code-generator`)
4. **Ne cochez PAS** "Initialize with README" (vous avez déjà un README)
5. Cliquez sur "Create repository"

## 📤 Pousser le code sur GitHub

```bash
# Ajouter le remote GitHub (remplacez par votre URL)
git remote add origin https://github.com/VOTRE-USERNAME/code_qr.git

# Pousser le code
git push -u origin main
```

## ✅ Vérifier

Votre code devrait maintenant être visible sur GitHub !

## 🚀 Déployer depuis GitHub

Maintenant que votre code est sur GitHub, suivez le guide :

📖 **[Déploiement depuis GitHub](DEPLOY_GITHUB.md)**

Les plateformes recommandées :
- **Render.com** - Le plus simple, gratuit
- **Railway** - Très simple, $5 de crédits gratuits/mois

## 🔄 Workflow quotidien

Après chaque modification :

```bash
# Voir les changements
git status

# Ajouter les fichiers modifiés
git add .

# Créer un commit
git commit -m "Description de vos changements"

# Pousser sur GitHub
git push
```

Si vous avez configuré le déploiement automatique, votre application sera mise à jour automatiquement ! 🎉
