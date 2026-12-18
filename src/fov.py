from settings import OBSTACLES



def ligne(x0, y0, x1, y1):
    """Renvoie toutes les cases sur la ligne entre deux pointss (algorithme de Bresenham)."""
    points = []
    dx = abs(x1 - x0)
    dy = abs(y1 - y0)
    sx = 1 if x0 < x1 else -1
    sy = 1 if y0 < y1 else -1
    err = dx - dy

    while True:
        points.append((x0, y0))
        if x0 == x1 and y0 == y1:
            break
        e2 = 2 * err
        if e2 > -dy:
            err -= dy
            x0 += sx
        if e2 < dx:
            err += dx
            y0 += sy
    return points

def calculer_fov(carte, px, py, rayon):
    hauteur = len(carte)
    largeur = len(carte[0])
    visibles = {(px, py)}

    for tx in range(px - rayon, px + rayon + 1):
        for ty in range(py - rayon, py + rayon + 1):
            if (tx - px) ** 2 + (ty - py) ** 2 > rayon ** 2:
                continue

        for (x, y) in ligne(px, py, tx, ty):
            if not (0 <= x < largeur and 0 <= y < hauteur):
                break
            visibles.add((x, y))
            if carte[y][x] in OBSTACLES:
                break
    return visibles