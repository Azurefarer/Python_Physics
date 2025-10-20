import pygame as pg
import numpy as np
from abc import ABC, abstractmethod
from dynamics.src.DrawTools.Draw import *

class DrawSystem(Drawer):
    def __init__(self, *args):
        self.args = args

    def draw(self):
        for drawing in self.args:
            drawing.draw()

    def draw_data(self):
        for data in self.args:
            data.draw_data()

    def draw_eqn(self, t, ptime):
        for eqn in self.args:
            eqn.draw_eqn(t, ptime)