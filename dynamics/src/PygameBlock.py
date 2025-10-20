import sys
import pygame as pg
import numpy as np
from dynamics.src.Dynamics.BlockDynamics import Block
from dynamics.src.MathTools.Integrators import RK4Integrator as RK4
from dynamics.src.DrawTools.Draw import *
from dynamics.src.DrawTools.DrawSystem import *
from dynamics.src.Dynamics.System import System
from dynamics.src.Game.Controls import *

pg.init()

#in millimeters
Width, Height = 1800, 1000  
Context = pg.display.set_mode((Width, Height))
pg.display.set_caption("Block")


def main(Context):
    run = True
    clock = pg.time.Clock()

    ground = 1100
    wall = 50
    vx = "30"
    vy = "-95"
    
    #init objects, system, integrator, drawers, system drawer, and controller
    a = Block(20, 2, wall, ground, int(vx), int(vy), (200, 200, 200))
    state0 = a.state0
    system = System(a)
    
    rksystem = RK4(system)

    dad = DrawBlock(Context, a, wall, ground)
    drawsystem = DrawSystem(dad)

    ctrl = UIcontroller(a)

    #frame rate and efficiency stuff
    step = 0
    time = 0
    step_clock = 50
    physics_step = 0
    dt = 1/100
    physics_time = 0

    while run:

        #get inputs to influence sim
        if ctrl.inputs() == 0:
            break
        if ctrl.pause == 0:
            #entire dynamic integration process
            system.set_state(rksystem.integrate(system.get_state(), dt))
            physics_time = dt * physics_step
            physics_step += 1
        else:
            pass
        if ctrl.reset == 1:
            ctrl.pause = 1
            pg.key.start_text_input()
            pg.key.set_text_input_rect((400, 50, 100, 45))
            vx="20"
            vy="-90"
            system.set_state0([wall, ground, int(vx), int(vy)])
            system.set_state([wall, ground, int(vx), int(vy)])
            step = 0
            physics_step = 0
            dad = DrawBlock(Context, a, wall, ground)
            drawsystem = DrawSystem(dad)
                
        # Collision
        if a.get_state()[1] > ground:
            a.state[1] = ground
            a.state[3] = -a.state[3]*.67
        
        if step % step_clock == 0:
            clock.tick(60)
            Context.fill((10, 40, 70))
            drawsystem.draw()
            drawsystem.draw_data()
            drawsystem.draw_eqn(time, physics_time)
            pg.display.update()
        time = step * dt
        step += 1

    # ---------- simple UI for text input ----------
class InputField:
    def __init__(self, rect, label, initial=""):
        self.rect = pg.Rect(rect)
        self.label = label
        self.text = initial
        self.active = False
        self.cursor_visible = True
        self.cursor_timer = 0.0

    def handle_event(self, event):
        if event.type == pg.MOUSEBUTTONDOWN:
            self.active = self.rect.collidepoint(event.pos)

        # Text comes from TEXTINPUT; special keys from KEYDOWN
        if self.active and event.type == pg.TEXTINPUT:
            # accept digits, minus, period (edit as you like)
            for ch in event.text:
                if ch.isdigit() or ch in "-.":
                    self.text += ch

        if self.active and event.type == pg.KEYDOWN:
            if event.key == pg.K_BACKSPACE:
                self.text = self.text[:-1]

        return None  # could return signals if you want

    def update(self, dt):
        # blink the caret
        self.cursor_timer += dt
        if self.cursor_timer > 0.5:
            self.cursor_visible = not self.cursor_visible
            self.cursor_timer = 0.0

    def draw(self, surf, font):
        # box
        pg.draw.rect(surf, (230,230,230), self.rect, border_radius=8)
        pg.draw.rect(surf, (0,0,0), self.rect, 2, border_radius=8)

        # label above
        label_s = font.render(self.label, True, (240,240,240))
        surf.blit(label_s, (self.rect.x, self.rect.y - label_s.get_height() - 6))

        # text
        pad = 8
        text_s = font.render(self.text, True, (10,10,10))
        surf.blit(text_s, (self.rect.x + pad, self.rect.y + (self.rect.h - text_s.get_height())//2))

        # caret
        if self.active and self.cursor_visible:
            caret_x = self.rect.x + pad + text_s.get_width() + 1
            caret_y0 = self.rect.y + 8
            caret_y1 = self.rect.y + self.rect.h - 8
            pg.draw.line(surf, (0,0,0), (caret_x, caret_y0), (caret_x, caret_y1), 2)
