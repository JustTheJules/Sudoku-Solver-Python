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


#    print(f"Chiffres dans la ligne {indice_ligne + 1}: {resultat}")
    return [chiffre for chiffre in S[i] if chiffre != 0]
    indice_ligne = 3  # Choisissez l'indice de ligne souhaité (0 à 8)
resultat = ligne(S, 6)