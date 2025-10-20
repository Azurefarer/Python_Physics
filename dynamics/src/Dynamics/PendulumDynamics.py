import numpy as np
from constants import *

class Pendulum:

    def __init__(self, x, y, l, m, theta, z, color):
        self.xaxis = x
        self.yaxis = y
        self.l = l
        self.m = m
        self.z =  z
        self.color = color

        # state = [theta, theta prime]
        self.state = [theta, 0]
        self.state0 = [theta, 0]

    # methods for the integrator
    def set_state(self, s):
        self.state = s

    def get_state(self):
        s = np.array(self.state)

        return s

    def get_state_prime(self, s):
        z = self.z
        w = np.sqrt(g_ / self.l)
        s_prime = np.array([s[1], -(w ** 2) * np.sin(s[0]) - 2 * z * w * s[1]])

        return s_prime

    # inspector methods for drawing
    def get_energy(self, s):
        E0 = .5 * self.m * (self.state0[1] * self.l) ** 2 - g_ * self.m * self.l * np.sin(self.state0[0])

        E = .5 * self.m * (s[1] * self.l) ** 2 - g_ * self.m * self.l * np.sin(s[0])

        return E, E0

    def get_T_energy(self):
        T = .5 * self.m * (self.state[1] * self.l) ** 2
        return T

    def get_U_energy(self):
        U = g_ * self.m * self.l * np.abs(np.sin(self.state[0]))
        return U

    def get_axis(self):
        return self.xaxis, self.yaxis

    def get_length(self):
        return self.l

    def get_mass(self):
        return self.m

    def get_color(self):
        return self.color

    # inspector method for the system
    def get_state_size(self):
        return 2

    # method for the controller
    def impulse(self, direction):
        pass
