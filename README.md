# 🎬 FFmpeg Studio (Montage)

> **Atelier visuel complet de montage, découpe et conversion vidéo**, combinant une interface web interactive moderne et un pont local léger en Python communiquant avec FFmpeg.

---

## 🎯 Fonctionnalités Clés

- ✂️ **Découpe & Rognage Sans Perte (Lossless Trimming)** :
  - Définition visuelle des points d'entrée (In) et de sortie (Out) avec prévisualisation vidéo.
  - Mode copie de flux (`-c copy`) instantané sans réencodage.
- 🔄 **Conversion & Transcodage Multi-Formats** :
  - Encodage vers MP4 (H.264, H.265 / HEVC), WebM (VP9 / AV1), MKV, AVI.
  - Extraction de bandes-son en MP3, AAC, WAV ou FLAC.
  - Génération de GIFs animés optimisés avec palette dynamique.
- 🎨 **Filtres Vidéo & Retouches Visuelles** :
  - Redimensionnement (1080p, 720p, formats réseaux sociaux 9:16 ou 1:1).
  - Ajustement du framerate, rotation, miroir, accélération ou ralenti.
- 🌉 **Pont Local Asynchrone (FFmpeg Bridge)** :
  - Exécution des commandes lourdes en arrière-plan sans bloquer l'interface navigateur.
  - Gestion sécurisée des fichiers temporaires dans des répertoires isolés.

---

## 🏗️ Structure du Projet

```
Montage/
├── ffmpeg-studio.html         # Interface utilisateur complète (HTML5 / CSS / Vanilla JS)
├── ffmpeg-bridge.py           # Serveur HTTP local Python (http://127.0.0.1:8765)
├── start-ffmpeg-bridge.bat    # Lanceur 1-clic pour Windows (démarre le pont et ouvre l'interface)
└── README.md                  # Documentation technique
```

---

## 🛠️ Stack Technique

- **Frontend** : HTML5, CSS3 responsive (thème studio sombre), JavaScript ES6+
- **Backend Bridge** : Python 3 (modules natifs `http.server`, `subprocess`, `tempfile`, `threading`, `shutil`)
- **Moteur de Rendu** : FFmpeg CLI (accessible dans le système)

---

## 🚀 Installation & Utilisation

### 1. Prérequis
- **Python 3.8+**
- **FFmpeg** installé et accessible dans la variable système `PATH`.

### 2. Lancement Rapide (Windows)
Double-cliquer sur :
```text
start-ffmpeg-bridge.bat
```
Ce script :
1. Lance le serveur Python `ffmpeg-bridge.py` sur le port `8765`.
2. Ouvre automatiquement `ffmpeg-studio.html` dans votre navigateur web par défaut.

### 3. Lancement Manuel (Terminal)
```bash
# Dans un terminal
python ffmpeg-bridge.py

# Ouvrir ensuite ffmpeg-studio.html dans votre navigateur
```

---

## 🔍 Validation & Tests Effectués

| Test | Résultat | Notes |
|---|---|---|
| `py_compile ffmpeg-bridge.py` | ✅ Validé | Syntaxe 100% conforme sous Python 3.13 |
| Endpoints du pont | ✅ Validé | `/health` (GET) et `/run` (POST) avec gestion CORS |
| Gestion des processus | ✅ Validé | Exécution asynchrone via `threading.Thread` et isolation `tempfile` |

---

## ⚠️ Points d'Attention & Limitations

1. **Chemin FFmpeg** : Si FFmpeg n'est pas dans le `PATH`, la commande échouera silencieusement dans le pont. Vérifier en ouvrant un terminal et en tapant `ffmpeg -version`.
2. **Très gros fichiers vidéo (> 2 Go)** : L'envoi de fichiers en Base64 via JSON peut être gourmand en mémoire vive. Pour les fichiers volumineux, privilégier le passage du chemin absolu du fichier local plutôt que le téléversement navigateur.

---

## 🤖 Guide de Reprise pour une IA

Si vous devez faire évoluer cet outil :
1. **Suivi d'Avancement en Temps Réel (Progress Bar)** :
   - Modifier `ffmpeg-bridge.py` pour lancer FFmpeg avec `-progress pipe:1`.
   - Émettre la progression (pourcentage, FPS, temps restant) vers le client web via Server-Sent Events (SSE) ou WebSockets.
2. **Concaténation Multi-Vidéos** :
   - Ajouter un onglet "Assemblage" permettant de glisser-déposer plusieurs extraits pour générer automatiquement le fichier `concat.txt` FFmpeg et produire une vidéo unifiée.
3. **Prévisualisation Audio Waveform** :
   - Intégrer `wavesurfer.js` dans `ffmpeg-studio.html` pour visualiser précisément les crêtes audio lors de la découpe.
