import pygame as pg
import numpy as np
from dynamics.src.Dynamics.DoublePendulumDynamics import DblPendulum
from dynamics.src.MathTools.Integrators import RK4Integrator as RK4
from dynamics.src.DrawTools.Draw import *
from dynamics.src.DrawTools.DrawSystem import *
from dynamics.src.Dynamics.System import System
from dynamics.src.Game.Controls import *

pg.init()


g = 9.8


def main(Context):
    run = True
    clock = pg.time.Clock()

    # init objects, system, integrator, drawers, system drawer, and controller
    ad = DblPendulum(1200, 700, 300, 250, 5, 1, np.deg2rad(180), np.deg2rad(179.8), (250, 250, 250))
    bd = DblPendulum(1200, 700, 300, 250, 5, 1, np.deg2rad(180), np.deg2rad(179.6), (200, 200, 200))
    cd = DblPendulum(1200, 700, 300, 250, 5, 1, np.deg2rad(180), np.deg2rad(179.4), (150, 150, 150))
    dd = DblPendulum(1200, 700, 300, 250, 5, 1, np.deg2rad(180), np.deg2rad(179.2), (100, 100, 100))
    system = System(ad, bd, cd, dd)
    rksystem = RK4(system)

    dad = DblPendulumDraw(Context, ad)
    dbd = DblPendulumDraw(Context, bd)
    dcd = DblPendulumDraw(Context, cd)
    ddd = DblPendulumDraw(Context, dd)
    drawsystem = DrawSystem(dad, dbd, dcd, ddd)

    ctrl = UIcontroller(ad, bd, cd, dd)

    # framerate eand efficieny stuff
    counter = 0
    dt = 1 / 250
    max_count = 50

    while run:

        # get inputs to influence sim
        ctrlr = ctrl.inputs()
        if ctrlr == 0:
            break

        # entire dynamic integration process
        system.set_state(rksystem.integrate(system.get_state(), dt))

        if counter % max_count == 0:
            clock.tick(60)
            Context.fill((10, 40, 70))
            drawsystem.draw()
            drawsystem.draw_data()
            pg.display.update()

        counter += 1
