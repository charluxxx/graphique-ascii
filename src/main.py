import curses
from settings import MAP_W, MAP_H
from carte import creer_carte, est_libre

MAP_W = 100
MAP_H = 50

def main(stdsrc):
    curses.curs_set(0)
    stdsrc.keypad(True)

    carte = creer_carte(MAP_W, MAP_H)
    for i in range(10, 30):
        carte[20][i] = "#"

    px, py = 5, 5

    while True:
        hauteur, largeur = stdsrc.getmaxyx()
        vue_h = hauteur - 1
        vue_w = largeur - 1
        
        cam_x = px - vue_w // 2
        cam_y = py - vue_h // 2
        cam_x = max(0, min(cam_x, MAP_W - vue_w))
        cam_y = max(0, min(cam_y, MAP_H - vue_h))

        stdsrc.erase()
        for sy in range(vue_h):
            for sx in range(vue_w):
                mx = cam_x + sx
                my = cam_y + sy
                if 0 <= mx < MAP_W and 0 <= my < MAP_H:
                    stdsrc.addch(sy, sx, carte[my][mx])
        stdsrc.addch(py - cam_y, px - cam_x, "@")
        stdsrc.refresh()

        touche = stdsrc.getch()
        dx, dy = 0, 0
        if touche == ord("q"):
            break
        elif touche == curses.KEY_UP:
            dy = -1
        elif touche == curses.KEY_DOWN:
            dy = 1
        elif touche == curses.KEY_LEFT:
            dx + -1
        elif touche == curses.KEY_RIGHT:
            dx = 1

        nx, ny = px + dx, py + dy
        if est_libre(carte, nx, ny):
            px, py = nx, ny

curses.wrapper(main)
