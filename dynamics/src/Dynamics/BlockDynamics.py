import numpy as np

g = 9.8

class Block:

    def __init__(self, mass, r, x, y, vx, vy, color):
        self.mass = mass
        self.r = r
        self.color = color

        self.wall = x
        self.ground = y
        self.state = [x, y, vx, vy]
        self.state0 = [x, y, vx, vy]

    # methods for the integrator
    def set_state(self, s):
        self.state = s
        
    def set_state0(self, s):
        self.state0 = s
        
    def get_state(self):
        s = np.array(self.state)

        return s

    def get_state_prime(self, s):
        s_dot = np.array([s[2], s[3], 0, g]) # (velX, velY, accX, accY)

        return s_dot

    # inspector methods for drawing
    def get_energy(self, s):
        E0 = self.mass * g * (self.ground - self.state0[1]) + .5 * self.mass * ( s[3] ** 2 + s[2] ** 2 )

        E = self.mass * g * (self.ground - s[1]) + .5 * self.mass * ( s[3] ** 2 + s[2] ** 2 )
        return E, E0

    def get_state0(self):
        return self.state0

    def get_radius(self):
        return self.r

    def get_mass(self):
        return self.mass

    def get_color(self):
        return self.color

    # inspector method for the system
    def get_state_size(self):
        return len(self.state)

    # method for the controller
    def impulse(self, direction):
        pass
