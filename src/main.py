import curses
from settings import MAP_W, MAP_H, RAYON_VUE
from carte import generer_donjon, est_libre
from fov import calculer_fov

def main(stdsrc):
    curses.curs_set(0)
    stdsrc.keypad(True)
    curses.start_color()
    curses.use_default_colors()
    curses.init_pair(1, curses.COLOR_WHITE, -1)
    curses.init_pair(2, curses.COLOR_BLUE, -1)
    curses.init_pair(3, curses.COLOR_YELLOW, -1)

    carte, salles = generer_donjon(MAP_W, MAP_H)
    px, py = salles[0].centre()
    explorees = set()

    while True:
        hauteur, largeur = stdsrc.getmaxyx()
        vue_h = hauteur - 1
        vue_w = largeur - 1

        cam_x = px - vue_w // 2
        cam_y = py - vue_h // 2
        cam_x = max(0, min(cam_x, MAP_W - vue_w))
        cam_y = max(0, min(cam_y, MAP_H - vue_h))

        visibles = calculer_fov(carte, px, py, RAYON_VUE)
        explorees |= visibles

        stdsrc.erase()
        for sy in range(vue_h):
            for sx in range(vue_w):
                mx = cam_x + sx
                my = cam_y + sy
                if not (0 <= mx < MAP_W and 0 <= my < MAP_H):
                    continue
                if (mx, my) in visibles:
                    stdsrc.addch(sy, sx, carte[my][mx], curses.color_pair(1))
                elif (mx, my) in explorees:
                    stdsrc.addch(sy, sx, carte[my][mx], curses.color_pair(2))
        stdsrc.addch(py - cam_y, px - cam_x, "@", curses.color_pair(3))
        stdsrc.refresh()

        # ENTRÉES
        touche = stdsrc.getch()
        dx, dy = 0, 0
        if touche == ord("a"):
            break
        elif touche in (curses.KEY_UP, ord("z")):
            dy = -1
        elif touche in (curses.KEY_DOWN, ord("s")):
            dy = 1
        elif touche in (curses.KEY_LEFT, ord("q")):
            dx = -1
        elif touche in (curses.KEY_RIGHT, ord("d")):
            dx = 1

        # MISE À JOUR
        nx, ny = px + dx, py + dy
        if est_libre(carte, nx, ny):
            px, py = nx, ny


curses.wrapper(main)
