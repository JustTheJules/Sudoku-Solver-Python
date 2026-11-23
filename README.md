# Sudoku-Solver-Python

Solveur de Sudoku en Python, sans dépendance, par retour sur trace (backtracking).

## Fonctionnement

1. Pour chaque case vide, le programme calcule les chiffres encore possibles en retirant ceux déjà présents sur sa ligne, sa colonne et son carré de 3 × 3.
2. Il choisit la case vide qui a **le moins de possibilités**, ce qui limite fortement le nombre d'essais.
3. Il y place un chiffre possible, puis recommence sur la grille obtenue.
4. S'il arrive à une impasse (une case sans aucun chiffre possible), il annule le dernier choix et essaie le chiffre suivant.

Le programme vérifie aussi que la grille de départ est valide, et signale une grille sans solution.

## Utilisation

Python 3, aucune installation.

```bash
git clone https://github.com/NardenLaSouris/Sudoku-Solver-Python.git
cd Sudoku-Solver-Python
python3 sudoku.py
```

Sans argument, le programme résout la grille d'exemple définie dans `sudoku.py`. Pour résoudre une autre grille, la passer sur une ligne de 81 caractères, ligne par ligne, avec `.` ou `0` pour les cases vides :

```bash
python3 sudoku.py "8..........36......7..9.2...5...7.......457.....1...3...1....68..85...1..9....4.."
```

```
Grille résolue :
8 1 2 | 7 5 3 | 6 4 9
9 4 3 | 6 8 2 | 1 7 5
6 7 5 | 4 9 1 | 2 8 3
------+-------+------
...
```

Cette grille, publiée par Arto Inkala comme « le Sudoku le plus difficile du monde », est résolue en moins d'une seconde.

## Fonctions

| Fonction | Rôle |
|---|---|
| `ligne`, `colonne`, `carre` | Chiffres déjà placés dans une ligne, une colonne, un carré |
| `possibles(S, i, j)` | Chiffres autorisés dans la case (i, j) |
| `grille_valide(S)` | Vérifie qu'aucun chiffre n'est en double |
| `case_vide(S)` | Case vide la plus contrainte |
| `resoudre(S)` | Résout la grille en place, renvoie `True` si une solution existe |
| `afficher(S)` | Affiche la grille avec les séparations |
| `lire_grille(texte)` | Convertit une chaîne de 81 caractères en grille |
