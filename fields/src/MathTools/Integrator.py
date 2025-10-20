import numpy as np
from abc import ABC, abstractmethod

# class Integrator(ABC):

#     def __init__(self, object):

#         self.object = object
    
#     def integrate(self, x, dt):
        
#         # x_prime: float

#         # return x_prime := float
#         pass

class EulerIntegrator:

    def __init__(self, object):
        
        # Objects(such as a Pendulum) have properties
        self.object = object


    def integrate(self, x, dt):

        x_prime = self.object.get_state_prime(x)
        x_1 = x + x_prime * dt

        return x_1


#4th order Runge Kutta integrator
class RK4Integrator:

    def __init__(self, object):
        
        self.object = object

    # x is normally an [x double prime]
    def integrate(self, x, dt):

        #get state prime 4 times
        x_prime1 = self.object.get_state_prime(x)
        k_1 = x_prime1

        x_prime2 = self.object.get_state_prime(x + k_1 * dt/2)
        k_2 = x_prime2 

        x_prime3 = self.object.get_state_prime(x + k_2 * dt/2)
        k_3 = x_prime3

        x_prime4 = self.object.get_state_prime(x + k_3 * dt)
        k_4 = x_prime4

        return x + 1/6 * ((k_1) + (k_2 * 2) + (k_3 * 2) + (k_4)) * dt
