# Contrôler Subway Surfers par gestes

Ce projet est un prototype de vision par ordinateur qui permet de contrôler la
version navigateur de Subway Surfers avec les mouvements du corps détectés par
une webcam. MediaPipe Pose repère les points du corps ; le programme transforme
ensuite les gestes reconnus en touches fléchées.

Pour un descriptif plus détaillé, prêt à être repris dans un document PDF,
consultez [DESCRIPTION_PROJET.md](DESCRIPTION_PROJET.md).

## Fonctionnalités

- Capture vidéo en temps réel avec la webcam.
- Détection de la posture et des mouvements avec MediaPipe Pose.
- Démarrage par rapprochement des mains pendant dix images consécutives.
- Déplacement entre les voies, saut et roulade à partir des mouvements du haut
  du corps.
- Aperçu vidéo annoté avec les informations de suivi.
- Envoi contrôlé des touches au jeu dans le navigateur.

## Prérequis

- Windows et Python 64 bits.
- Une webcam fonctionnelle.
- Un navigateur web pour lancer le jeu.

Les dépendances Python du projet sont indiquées dans
[requirements.txt](requirements.txt) : OpenCV, MediaPipe, NumPy et PyAutoGUI.
Les autres paquets présents dans un environnement Python local ne sont pas
tous nécessaires à ce projet.

Dans la liste `pip list` fournie, les versions correspondantes sont MediaPipe
0.10.21, NumPy 1.26.4 et PyAutoGUI 0.9.54. Deux distributions OpenCV y
apparaissent (`opencv-python` 5.0.0.93 et `opencv-contrib-python` 4.11.0.86),
alors que `requirements.txt` demande `opencv-python` en version 4.x. Il est
préférable de recréer l’environnement avec les dépendances du fichier
`requirements.txt` pour éviter ce décalage.

Si MediaPipe ne peut pas être installé avec la version de Python utilisée,
Python 3.12 (64 bits) est le repli recommandé.

## Installation

Dans PowerShell, depuis le dossier du projet :

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Si PowerShell bloque l’activation de l’environnement, autorisez-la pour le
terminal en cours :

```powershell
Set-ExecutionPolicy -Scope Process Bypass
```

Pour créer l’environnement avec Python 3.12 installé :

```powershell
py -3.12 -m venv .venv
```

## Lancement

```powershell
python main.py
```

Placez-vous face à la webcam, dans un endroit suffisamment éclairé, et gardez
le haut du corps ainsi que les mains visibles. Pour démarrer le suivi, joignez
les mains pendant dix images consécutives. Cette posture démarre la détection
et arme également l’envoi des touches.

Ouvrez ensuite [Subway Surfers sur Poki](https://poki.com/en/g/subway-surfers)
et donnez le focus au jeu dans le navigateur. Les touches sont envoyées à la
fenêtre qui a le focus : vérifiez que le jeu est bien actif avant d’effectuer
des gestes de commande.

## Commandes dans la fenêtre caméra

| Touche | Action |
| --- | --- |
| `Q` ou `Échap` | Quitter le programme |
| `M` | Activer ou désactiver l’aperçu miroir |
| `R` | Réinitialiser la détection et désarmer l’envoi des touches |
| `G` | Activer ou désactiver l’envoi des touches après le démarrage |

La touche `G` sert d’interrupteur : si l’envoi des touches est déjà actif, elle
le désactive. Le geste de démarrage arme automatiquement le contrôleur.

## Correspondance des gestes

| Mouvement | Touche envoyée | Action dans le jeu |
| --- | --- | --- |
| Déplacer le haut du corps vers la gauche | Flèche gauche | Changer de voie à gauche |
| Déplacer le haut du corps vers la droite | Flèche droite | Changer de voie à droite |
| Sauter | Flèche haut | Sauter |
| S’accroupir | Flèche bas | Faire une roulade |

Le contrôleur limite l’envoi à une touche par geste et applique un court délai
entre deux actions. Revenez en position neutre entre les gestes pour déclencher
la commande suivante.

## Structure du projet

- `main.py` : boucle principale de capture, détection et contrôle.
- `src/camera.py` : gestion de la webcam et de l’aperçu.
- `src/pose_tracker.py` et `src/pose_measurements.py` : suivi MediaPipe et
  extraction des mesures corporelles.
- `src/gesture_detector.py` : reconnaissance des gestes et des actions.
- `src/action_controller.py` : conversion des actions en touches clavier.
- `src/overlay.py` : affichage des informations de suivi.
- `src/config.py` : seuils et paramètres de détection.
