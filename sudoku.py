# Solveur de Sudoku par retour sur trace (backtracking)
# Les cases vides de la grille valent 0.

S = [[0,1,0,0,7,8,0,0,0],
     [0,8,0,0,4,0,9,0,0],
     [0,0,5,6,0,0,0,1,0],
     [1,0,0,0,6,0,0,0,5],
     [0,4,0,9,1,5,0,7,2],
     [0,6,7,0,8,0,4,0,0],
     [0,0,0,3,0,0,1,0,0],
     [0,7,0,8,9,0,0,2,3],
     [0,0,0,0,0,4,0,0,0]]


def ligne(S, i):
    """Chiffres déjà placés sur la ligne i."""
    return [chiffre for chiffre in S[i] if chiffre != 0]


def colonne(S, j):
    """Chiffres déjà placés dans la colonne j."""
    return [S[i][j] for i in range(9) if S[i][j] != 0]


def carre(S, i, j):
    """Chiffres déjà placés dans le carré 3x3 qui contient la case (i, j)."""
    debut_i = 3 * (i // 3)
    debut_j = 3 * (j // 3)
    return [S[a][b]
            for a in range(debut_i, debut_i + 3)
            for b in range(debut_j, debut_j + 3)
            if S[a][b] != 0]


def possibles(S, i, j):
    """Chiffres qu'on peut encore mettre dans la case (i, j)."""
    interdits = set(ligne(S, i)) | set(colonne(S, j)) | set(carre(S, i, j))
    return [chiffre for chiffre in range(1, 10) if chiffre not in interdits]


def grille_valide(S):
    """Vérifie qu'aucun chiffre n'apparaît deux fois sur une ligne, une colonne ou un carré."""
    for k in range(9):
        l = ligne(S, k)
        c = colonne(S, k)
        q = carre(S, 3 * (k // 3), 3 * (k % 3))
        if len(l) != len(set(l)) or len(c) != len(set(c)) or len(q) != len(set(q)):
            return False
    return True


def case_vide(S):
    """Renvoie la case vide qui a le moins de possibilités, ou None si la grille est pleine.
    Commencer par la case la plus contrainte réduit beaucoup le nombre d'essais."""
    meilleure = None
    nb_min = 10
    for i in range(9):
        for j in range(9):
            if S[i][j] == 0:
                nb = len(possibles(S, i, j))
                if nb < nb_min:
                    meilleure = (i, j)
                    nb_min = nb
                    if nb <= 1:
                        return meilleure
    return meilleure


def resoudre(S):
    """Remplit la grille S en place. Renvoie True si une solution a été trouvée."""
    case = case_vide(S)
    if case is None:
        return True                       # plus de case vide : grille résolue
    i, j = case
    for chiffre in possibles(S, i, j):
        S[i][j] = chiffre
        if resoudre(S):
            return True
        S[i][j] = 0                       # impasse : on annule et on essaie le chiffre suivant
    return False


def afficher(S):
    """Affiche la grille avec les séparations des carrés 3x3."""
    for i in range(9):
        if i % 3 == 0 and i != 0:
            print("------+-------+------")
        morceaux = []
        for j in range(9):
            if j % 3 == 0 and j != 0:
                morceaux.append("|")
            morceaux.append(str(S[i][j]) if S[i][j] != 0 else ".")
        print(" ".join(morceaux))


def lire_grille(texte):
    """Transforme 81 caractères (chiffres, 0 ou . pour une case vide) en grille."""
    caracteres = [c for c in texte if c.isdigit() or c == "."]
    if len(caracteres) != 81:
        raise ValueError("Il faut exactement 81 cases.")
    valeurs = [0 if c == "." else int(c) for c in caracteres]
    return [valeurs[9 * i:9 * i + 9] for i in range(9)]


if __name__ == "__main__":
    import copy
    import sys

    if len(sys.argv) > 1:
        grille = lire_grille(sys.argv[1])
    else:
        grille = copy.deepcopy(S)

    print("Grille de départ :")
    afficher(grille)
    print()

    if not grille_valide(grille):
        print("Grille invalide : un chiffre apparaît deux fois.")
    elif resoudre(grille):
        print("Grille résolue :")
        afficher(grille)
    else:
        print("Cette grille n'a pas de solution.")
