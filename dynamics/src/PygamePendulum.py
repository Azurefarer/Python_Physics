import pygame as pg
import numpy as np
from dynamics.src.Dynamics.PendulumDynamics import Pendulum
from dynamics.src.Dynamics.System import System
from dynamics.src.MathTools.Integrators import RK4Integrator as RK4
from dynamics.src.DrawTools.Draw import *
from dynamics.src.DrawTools.DrawSystem import *
from dynamics.src.Game.Controls import *

pg.init()


#in millimeters
Width, Height = 1800, 1000  
Context = pg.display.set_mode((Width, Height))
pg.display.set_caption("Pendulum")

g = 9.8
        

def main(Context):
    run = True
    clock = pg.time.Clock()

    #init objects, system, integrator, drawers, system drawer, and controller
    a = Pendulum(500, 300, 200, 1, np.deg2rad(90), 0, (np.random.randint(0, 255), np.random.randint(0, 255), np.random.randint(0, 255)))
    b = Pendulum(1000, 500, 500, 1, np.deg2rad(90), 0, (np.random.randint(0, 255), np.random.randint(0, 255), np.random.randint(0, 255)))
    c = Pendulum(1300, 300, 350, 1, np.deg2rad(90), 0, (np.random.randint(0, 255), np.random.randint(0, 255), np.random.randint(0, 255)))
    system = System(a, b, c)

    rksystem = RK4(system)

    da = PendulumDraw(Context, a)
    db = PendulumDraw(Context, b)
    dc = PendulumDraw(Context, c)
    drawsystem = DrawSystem(da, db, dc)

    ctrl = UIcontroller(a, b, c)

    #frame rate and efficiency stuff
    counter = 0
    max_count = 50
    dt = 1/500

    while run:

        #get inputs to influence sim
        ctrlr = ctrl.inputs()
        if ctrlr == 0:
            break

        #entire dynamic integration process
        system.set_state(rksystem.integrate(system.get_state(), dt))

        if counter % max_count == 0:
            clock.tick(60)
            Context.fill((10, 40, 70))
            drawsystem.draw()
            drawsystem.draw_data()
            pg.display.update()

        counter += 1
