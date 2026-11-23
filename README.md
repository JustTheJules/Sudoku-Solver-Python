# Sudoku-Solver-Python

Début d'un solveur de Sudoku en Python, commencé au lycée.

## État du projet

Le projet en est à ses premières étapes :

- une grille d'exemple de 9 × 9 est définie dans `sudoku.py` (les cases vides valent `0`) ;
- la fonction `ligne(S, i)` renvoie les chiffres déjà placés sur la ligne `i`.

La résolution automatique n'est pas encore écrite. La suite prévue :

1. les fonctions équivalentes pour les colonnes et les carrés de 3 × 3 ;
2. la liste des chiffres possibles pour une case ;
3. la résolution par retour sur trace (backtracking) et l'affichage de la grille résolue.

## Lancer

```bash
git clone https://github.com/NardenLaSouris/Sudoku-Solver-Python.git
cd Sudoku-Solver-Python
python3 -i sudoku.py
```

```python
>>> ligne(S, 0)
[1, 7, 8]
```
