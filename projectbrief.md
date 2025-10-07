# Project Brief : APVC - Another PDF to Video Converter

## 🎯 Objectif
Développer une application web permettant de convertir des fichiers PDF en vidéos Full HD (1920x1080) pour diffusion sur écran TV.

## 📋 Fonctionnalités principales

### Interface utilisateur
- Page web simple avec zone de dépôt drag & drop pour fichiers PDF.
- Bouton de sélection de fichier alternatif.
- Barre de progression pendant la conversion.
- Notification de succès avec lien de téléchargement.

### Conversion
- **Format d'entrée** : PDF (multi-pages supporté).
- **Format de sortie** : MP4 (H.264).
- **Résolution** : 1920x1080 (Full HD).
- **Durée par page** : Configurable (par défaut 5-10 secondes).
- **Transitions** : Optionnelles entre pages.

### Stockage
- Fichiers convertis sauvegardés dans le dossier `/output` du projet.
- Nomenclature des fichiers : `{nom_original}_{timestamp}.mp4`.
- Nettoyage automatique des fichiers temporaires.

## 🛠️ Stack technique suggérée

### Backend
- **Langage** : Python
- **Framework** : Flask ou FastAPI
- **Bibliothèques** :
    - `pdf2image` : Pour la conversion des pages PDF en images.
    - `Pillow` : Pour le traitement d'images.
    - `FFmpeg` : Pour l'assemblage des images en vidéo.
    - `MoviePy` ou `OpenCV` : Alternatives pour la génération vidéo.

### Frontend
- **Technologies** : HTML5, CSS3, JavaScript vanilla.
- **Bibliothèques** :
    - `Dropzone.js` : Pour la fonctionnalité de drag & drop.
    - `Fetch API` : Pour les requêtes asynchrones.

## 📁 Structure du projet

```
apvc/
├── app.py                 # Fichier principal de l'application Python
├── requirements.txt       # Liste des dépendances Python
├── static/                # Fichiers statiques (CSS, JS, images)
│   ├── css/
│   ├── js/
│   └── uploads/           # Dossier de stockage temporaire des PDFs uploadés
├── templates/             # Fichiers HTML des templates
│   └── index.html         # Interface utilisateur principale
├── output/                # Dossier de stockage des vidéos converties
└── temp/                  # Dossier de stockage des fichiers temporaires (images extraites, etc.)
```

## ⚙️ Paramètres configurables
- Durée d'affichage de chaque page PDF dans la vidéo.
- Qualité vidéo (bitrate).
- Type de transition entre les pages.
- Couleur de fond de la vidéo.
- Option d'ajout de musique de fond.

## 🔄 Workflow
1. L'utilisateur dépose un fichier PDF via l'interface web.
2. Le fichier PDF est uploadé vers le serveur.
3. Le serveur extrait chaque page du PDF en une image.
4. Les images sont assemblées en une vidéo MP4 Full HD à l'aide de FFmpeg.
5. La vidéo convertie est sauvegardée dans le dossier `/output`.
6. Un lien de téléchargement de la vidéo est retourné à l'utilisateur.

## 📊 Contraintes techniques
- **Limite de taille de fichier PDF** : 50 MB (ajustable si nécessaire).
- **Timeout de conversion** : Maximum 5 minutes par fichier.
- **Support PDF** : Prise en charge des fichiers PDF standard, sans protection DRM.

## 🚀 Évolutions futures possibles
- Fonctionnalité de prévisualisation de la vidéo avant la conversion finale.
- Options avancées de personnalisation des transitions.
- Intégration d'une fonctionnalité de voix-off automatique.
- Support de templates de design pour la vidéo.
- Exposition d'une API REST pour une intégration avec d'autres services.
