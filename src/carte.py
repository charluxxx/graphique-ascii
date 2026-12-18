from settings import MAP_H, MAP_W, OBSTACLES

def creer_carte(largeur, hauteur):
    carte = []
    for y in range(hauteur):
        ligne = []
        for x in range(largeur):
            if x == 0 or y == 0 or x == largeur - 1 or y == hauteur - 1:
                ligne.append("#")
            else:
                ligne.append(".")
        carte.append(ligne)
    return carte

def est_libre(carte, x, y):
    return carte[y][x] not in OBSTACLES