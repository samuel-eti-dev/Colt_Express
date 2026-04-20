# Projet Colt Express — Adaptation du jeu de société en Python

## Description

Adaptation du jeu de société Colt Express en Python, développée dans le cadre de la Licence Informatique à l'Université Paris 8.

Colt Express est un jeu de plateau dans lequel des bandits s'affrontent à bord d'un train en mouvement. Ce projet en propose une version numérique avec interface graphique développée avec Tkinter et Pillow.

---

## Règles du jeu original

- Chaque joueur incarne un bandit à bord d'un train
- Les joueurs peuvent monter sur le toit du train, entrer dans les wagons, voler des passagers ou tirer sur leurs adversaires
- L'objectif est d'accumuler le plus de butin possible avant la fin de la partie

---

## Fonctionnalités implémentées

- Interface graphique complète via Tkinter avec layout en grille (plateau + panneau de boutons)
- Affichage du plateau de jeu (image du train) chargée dynamiquement via Pillow
- La taille du plateau s'adapte automatiquement aux dimensions de l'image chargée
- Panneau de boutons latéral sur fond marron avec les actions disponibles :
  - **Monter** : monte sur le toit du train (désactive Monter et Entrer)
  - **Entrer** : entre dans un wagon (désactive Entrer et Monter)
  - **Voler** : génère aléatoirement un butin entre 1 et 100 pièces d'or et l'affiche
  - **Tirer** : action en cours d'implémentation
  - **Quitter** : fermeture de la fenêtre avec boîte de dialogue de confirmation
- Bouton de réinitialisation (VISIBLE) pour remettre tous les boutons en état normal
- Gestion des événements clavier (touche Echap pour quitter)
- Fenêtre non redimensionnable (`resizable(False, False)`)

---

## Technologies utilisées

| Technologie | Utilité |
|---|---|
| Python 3 | Langage principal |
| Tkinter | Interface graphique (fenêtre, boutons, Canvas, Frame, Grid) |
| Pillow (PIL) | Chargement et affichage de l'image du train |
| random | Génération aléatoire du butin volé (randint) |
| pygame | Importé (prévu pour une future gestion du son ou des événements) |

---

## Structure du projet

```
ColtExpress/
├── Colt_Express_Python.py
└── t.png                       # Image du plateau de jeu (train)
```

---

## Prérequis

```bash
pip install pillow
pip install pygame
```

Tkinter est inclus par défaut dans Python 3.

---

## Lancement

```bash
python Colt_Express_Python.py
```

---

## Architecture du code

Le projet est structuré en deux classes principales :

### Classe `Jeu` (hérite de `Tk`)

Classe principale gérant la fenêtre, les boutons d'action et la logique du jeu.

- `__init__` : initialisation de la fenêtre, du plateau, du panneau latéral et de tous les boutons. Plusieurs constantes sont prévues en commentaire pour une future évolution (nombre de wagons, de joueurs, de tours, nervosité des déplacements)
- `monter()` : passe le fond du plateau en vert et désactive les boutons Monter et Entrer
- `entrer()` : passe le fond du plateau en vert clair et désactive les boutons Entrer et Monter
- `voler()` : génère un entier aléatoire entre 1 et 100 et l'affiche dans une boîte de dialogue
- `tirer()` : méthode vide, à implémenter
- `quitter()` : demande confirmation avant de fermer la fenêtre via `messagebox.askyesno`
- `AntiTEST()` : remet le fond du plateau en ivoire et réactive tous les boutons

### Classe `Plateau` (hérite de `Frame`)

Classe gérant l'affichage du plateau de jeu. La taille du Frame est déterminée dynamiquement par les dimensions de l'image `t.png` chargée via Pillow.

---

## Statut du projet

| Fonctionnalité | Statut |
|---|---|
| Interface graphique | Terminé |
| Affichage du plateau | Terminé |
| Action Monter | Terminé |
| Action Entrer | Terminé |
| Action Voler | Terminé |
| Action Tirer | A compléter |
| Logique de tour par tour | A développer |
| Gestion multi-joueurs | A développer |
| Gestion du son (pygame) | A développer |

---

## Auteur

Samuel Etienne

Projet réalisé dans le cadre de la Licence Informatique  
Université Paris 8 — Vincennes à Saint-Denis

---

## Ce que j'ai appris

- Construire une interface graphique complète en Python avec Tkinter (fenêtre, boutons, Frame, Grid, place)
- Gérer l'état des composants graphiques (activation/désactivation des boutons selon le contexte de jeu)
- Intégrer des images dans une interface Tkinter via Pillow et ImageTk
- Utiliser l'héritage en Python avec `Tk` et `Frame` comme classes parentes
- Gérer les événements clavier et les boîtes de dialogue natives (`messagebox`)
- Anticiper l'architecture d'un projet en définissant des constantes de paramétrage dès la conception
