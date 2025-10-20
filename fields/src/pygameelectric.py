import pygame as pg
from fields.src.spaces.electric import electricField as ef
from fields.src.MathTools.Integrator import RK4Integrator as RK4
from fields.src.DrawTools.Draw import *
from fields.src.Game.Controls import *

pg.init()

GRAY = (200, 200, 200)

def main(Context):
    run = True
    clock = pg.time.Clock()

    #init objects, system, integrator, drawers, system drawer, and controller
    field = ef(17, 1, 7)
    rksystem = RK4(field)
    draw = drawField(Context, field)
    ctrl = UIcontroller(field)

    #frame rate and efficiency stuff
    counter = 0
    dt = 1/100
    max_count = 5

    while run:

        ctrlr = ctrl.inputs()
        if ctrlr == 0:
            break

        field.set_acceleration()

        field.set_state(rksystem.integrate(field.get_state(), dt))

        if counter % max_count == 0:
            clock.tick(60)
            Context.fill((10, 40, 70))
            draw.draw()
            draw.draw_data(counter/max_count)
            pg.display.update()

        counter += 1
