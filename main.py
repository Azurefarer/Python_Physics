import os
#Top left screen position
RESOLUTION = [2560, 1440]
window_pos_x = 100
window_pos_y = 100
os.environ['SDL_VIDEO_WINDOW_POS'] = "%d,%d" % (window_pos_x,window_pos_y)
import pygame as pg
from UI import *
from scene import *

pg.init()
pg.display.init()

FONT = pg.font.SysFont("courier", 64)
pg.display.set_caption("Dynamics")
dt = 1/100 # 1 centi second

class Context:    
    def __init__(self):
        self.flags = pg.RESIZABLE #| pg.OPENGL
        self.width, self.height = RESOLUTION[0] - 2*window_pos_x, RESOLUTION[1] - 2*window_pos_y
        self.context = pg.display.set_mode((self.width, self.height), self.flags, vsync = 1)

def main ():
    run = True
    ctx = Context()
    while(run):
        for event in pg.event.get():
            if event.type == pg.QUIT:
                run = False
    
        UI(ctx.context, FONT)
        Scene(ctx.context)
        ctx.context.fill((10, 40, 70))

    pg.quit()
    return

main()
