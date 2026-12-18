import random
from settings import MAP_H, MAP_W, OBSTACLES

class Salle:
    def __init__(self, x, y, w, h):
        self.x = x
        self.y = y
        self.w = w
        self.h = h

    def centre(self):
        return (self.x + self.w // 2, self.y + self.h // 2)

    def touche(self, autre):
        return (self.x <= autre.x + autre.w and
                self.x + self.w >= autre.x and
                self.y <= autre.y + autre.h and
                self.y + self.h >= autre.y)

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

def creuser_salle(carte, salle):
    for y in range(salle.y + 1, salle.y + salle.h):
        for x in range(salle.x + 1, salle.x + salle.w):
            carte[y][x] = "."

def creuser_couloir_h(carte, x1, x2 , y):
    for x in range(min(x1, x2), max(x1, x2) + 1):
        carte[y][x] = "."

def creuser_couloir_v(carte, y1, y2, x):
    for y in range(min(y1, y2), max(y1, y2) + 1):
        carte[y][x] = "."

def generer_donjon(largeur, hauteur):
    carte = [["#"] * largeur for _ in range(hauteur)]
    salles = []

    for _ in range(30):
        w = random.randint(6, 14)
        h = random.randint(4, 8)
        x = random.randint(1, largeur - w - 2)
        y = random.randint(1, hauteur - h - 2)
        nouvelle = Salle(x, y, w ,h)

        if any(nouvelle.touche(autre) for autre in salles):
            continue

        creuser_salle(carte, nouvelle)

        if salles:
            x1, y1 = salles[-1].centre()
            x2, y2 = nouvelle.centre()
            creuser_couloir_h(carte, x1, x2, y1)
            creuser_couloir_v(carte, y1, y2, x2)

        salles.append(nouvelle)

    return carte, salles
