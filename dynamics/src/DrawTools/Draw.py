import pygame as pg
import numpy as np
RESOLUTION = [2560, 1440]

pg.init()
ground = 1200
wall = 50
FONT = pg.font.SysFont("courier", 32)

eom2 = FONT.render("y   =   1/2 a * t^2     +   v0 * t   +   y0", 1, (200, 200, 200))
# state_eqn = FONT.render(f"{'%.1f'%(state[1])} = 1/2{g}    {'%.0f'%(ptime)}^2 +   {state0[3]}t +    {state0[1]}", 1, (200, 200, 200))
quantities = {
    'ptime': {'fn': lambda v: FONT.render(f"Physics Time = {v:.0f} s", True, (150, 242, 50)), 'index': "physics"},
    'time':  {'fn': lambda v: FONT.render(f"Time = {v:.0f} s", True, (80, 242, 120)), 'index': None},
    'x_pos': {'fn': lambda v: FONT.render(f"x_pos = {v:.0f} m", True, (155, 142, 20)), 'index': 0},
    'y_pos': {'fn': lambda v: FONT.render(f"y_pos = {-v + 1100:.0f} m", True, (155, 142, 20)), 'index': 1},
    'x_vel': {'fn': lambda v: FONT.render(f"x_vel = {v:.0f} m/s", True, (155, 142, 20)), 'index': 2},
    'y_vel': {'fn': lambda v: FONT.render(f"y_vel = {-v:.0f} m/s", True, (155, 142, 20)), 'index': 3},
    'x_acc': {'fn': lambda v: FONT.render(f"x_acc = {v:.0f} m/s²", True, (155, 142, 20)), 'index': 'zero'},
    'y_acc': {'fn': lambda v: FONT.render(f"y_acc = {v:.2f} m/s²", True, (155, 142, 20)), 'index': 'gravity'}
}


class Drawer():

    def draw(self):
        pass

    def draw_data(self):
        pass

class PendulumDraw():

    def __init__(self, context, object):

        self.object = object
        self.context = context
        self.FONT = pg.font.SysFont("courier", 24)
        self.data = [50]
    
    def draw(self):

        #get neccessary variables for drawing
        state = self.object.get_state()
        axis = self.object.get_axis()
        l = self.object.get_length()
        color = self.object.get_color()
        
        #Pendulum's position
        x = axis[0] + l * np.sin(state[0])
        y = axis[1] + l * np.cos(state[0])
                    
        #drawing
        pg.draw.lines(self.context, color, False, [(axis[0], axis[1]), (x, y)], 2)
        pg.draw.circle(self.context, color, (x, y), 20)       
        pg.draw.circle(self.context, (255, 255, 255), (axis[0], axis[1]), 6)

    def draw_data(self):

        state = self.object.get_state()
        pos = self.object.get_axis()
        Energy = self.object.get_energy(state)
        T = self.object.get_T_energy()
        U = self.object.get_U_energy()
        data = self.data
        scale = .001
        
        #scrolling mechanism
        #change from initial energy
        if len(data) >= 1500:
            data.pop(0)
            data.append(250 - (Energy[1] - Energy[0]) * scale)
        else:
            data.append(250 - (Energy[1] - Energy[0]) * scale)

        #pairing index values with the list values in a new list
        pg.draw.lines(self.context, (255, 255, 255), False, [(x + 150, y+850) for x, y in enumerate(data)], 1)
        T_energy = self.FONT.render(
            f"Kinetic Energy    {round(T, 0)}", 1, (200, 200, 200))
        self.context.blit(T_energy, (pos[0] * pos[0]/1000 - 150, pos[1] * pos[1]/400))
        
        U_energy = self.FONT.render(
            f"Potential Energy    {round(U, 0)}", 1, (200, 200, 200))
        self.context.blit(U_energy, (pos[0] * pos[0]/1000 - 150, pos[1] * pos[1]/400 + 50))
        
class DblPendulumDraw():

    def __init__(self, context, object):

        self.object = object
        self.context = context

        self.data = [0]
    
    def draw(self):

        #get neccessary variables for drawing
        state = self.object.get_state()
        axis = self.object.get_axis()
        l = self.object.get_lengths()
        color = self.object.get_color()

        #first pendulum's position
        x1 = axis[0] + l[0] * np.sin(state[0])
        y1 = axis[1] + l[0] * np.cos(state[0])

        #second pendulum's position
        x2 = x1 + l[1] * np.sin(state[1])
        y2 = y1 + l[1] * np.cos(state[1])

        #drawing  
        pg.draw.lines(self.context, color, False, [(axis[0], axis[1]), (x1, y1)], 2)
        pg.draw.circle(self.context, color, (x1, y1), 20)       
        pg.draw.circle(self.context, (255, 255, 255), (axis[0], axis[1]), 6)
        pg.draw.lines(self.context, color, False, [(x1, y1), (x2, y2)], 2)
        pg.draw.circle(self.context, color, (x2, y2), 20)     

    def draw_data(self):

        state = self.object.get_state()
        Energy = self.object.get_energy(state)
        data = self.data
        scale = 100000000
        
        #scrolling mechanism
        #change from initial energy
        if len(data) >= 1500:
            data.pop(0)
            data.append(50 + (Energy[1] - Energy[0]) * scale)
        else:
            data.append(50 + (Energy[1] - Energy[0]) * scale)

        #pairing index values with the list values in a new list
        pg.draw.lines(self.context, (255, 255, 255), False, [(x + 150, y + 1000) for x, y in enumerate(data)], 1)

class DrawBlock():

    def __init__(self, context, object, wall, ground):

        self.context = context
        self.object = object
    
        self.wall = wall
        self.ground = ground
    
        self.data = [0]
        self.position_data = [[wall, ground]]
        print(self.position_data)
        
        self.x_pan = 0
        self.y_pan = 0

    def draw(self):
        state = self.object.get_state()
        state0 = self.object.get_state0()
        color = self.object.get_color()

        x1 = state[0] + self.x_pan
        y1 = state[1] + self.y_pan
        print(x1)
        print(self.x_pan)

        pg.draw.circle(self.context, color, (x1 + self.x_pan, y1 + self.y_pan), self.object.r)

    def draw_data(self):
        state = self.object.get_state()
        Energy = self.object.get_energy(state)
        data = self.data
        position = self.position_data
        scale = 1
        x1 = state[0] + self.x_pan
        y1 = state[1] + self.y_pan
        if len(position) < 4:
            print(position)
        
        if len(self.position_data) >= 1500:
            position.pop(0)
            # position.append([state[0] - , state[1]])
            position.append([x1, y1])
        else:
            # position.append([state[0], state[1]])
            position.append([x1, y1])

        #pairing index values with the list values in a new list
        FONT = pg.font.SysFont("courier", 32)
        energy_txt = FONT.render(f"Total Energy {Energy[0]}", 1, (200, 200, 200))
        self.context.blit(energy_txt, (400, 600))
        pg.draw.lines(self.context, (255, 255, 255), False, position)
        pg.draw.line(self.context, (0, 255, 255), [0, self.ground], [2000, self.ground])
        pg.draw.line(self.context, (255, 255, 0), [self.wall, 0], [self.wall, 1300])
        
    def draw_eqn(self, t, ptime):
        g = 9.81
        state = self.object.get_state()
        state0 = self.object.get_state0()
        FONT = pg.font.SysFont("courier", 32)
        eqn_txt = FONT.render("y(t) = 1/2(a * t²) + (v_0 * t) + x_0", 1, (200, 200, 200))
        self.context.blit(eqn_txt, (600, 200))
        state_eqn_txt = FONT.render(f"{'%.1f'%(-state[1] + state0[1])}m = 1/2( {-g}m/s² * {'%.0f'%(ptime)}s²) + ({-state0[3]}m/s * {'%.0f'%(ptime)}s) + {-state0[1] + state0[1]}m", 1, (200, 200, 200))
        self.context.blit(state_eqn_txt, (600, 400))
        for i, (name, info) in enumerate(quantities.items()):
            x_scrn = 1600
            y_scrn = 10 + i * 30
            idx = info['index']
            if idx is None:
                val = t
                x_scrn = 1000
                y_scrn = 10
            elif idx == 'zero':
                val = 0
            elif idx == 'gravity':
                val = g
            elif idx == 'physics':
                val = ptime
            else:
                val = state[idx]

            surf = info['fn'](val)
            self.context.blit(surf, (x_scrn, y_scrn))

class DrawPlatform():

    def __init__(self, context, object):

        self.context = context
        self.object = object

        self.data0 = [0]
        self.data1 = [0]
        self.data2 = [0]

    def draw(self):

        width = self.object.get_width()
        length = self.object.get_length()
        state = self.object.get_state()
        off = self.object.get_offset()
        axis = self.object.get_axis()

        widthx = width * np.sin(state[0])
        widthy = width * np.cos(state[0])

        #x right and left corners
        xrc = ((length - 2 * off) / 2) * np.cos(state[0])
        xlc = ((length + 2 * off) / 2) * np.cos(state[0])

        #y top and bottom corners
        ytc = ((length - 2 * off) / 2) * np.sin(state[0])
        ybc = ((length + 2 * off) / 2) * np.sin(state[0])

        #top right -> bottom right -> bottom left -> top left
        pg.draw.polygon(self.context, self.object.color, ([axis[0] + xrc + widthx + off, axis[1] - ytc + widthy], [axis[0] + xrc - widthx + off, axis[1] - ytc - widthy], [axis[0] - xlc - widthx + off, axis[1] + ybc - widthy], [axis[0] - xlc + widthx + off, axis[1] + ybc + widthy]))
        pg.draw.circle(self.context, (0, 0, 0), (axis[0] + off, axis[1]), 12)

    def draw_data(self):

        state = self.object.get_state()
        Energy = self.object.get_energy(state)
        data0 = self.data0
        data1 = self.data1
        data2 = self.data2
        scale = 1000
        
        #scrolling mechanism
        #change from initial energy
        #total  energy
        if len(data0) >= 1500:
            data0.pop(0)
            data0.append((Energy[1] - Energy[0]) / scale)
        else:
            data0.append((Energy[1] - Energy[0]) / scale)

        #kinetic  energy
        if len(data1) >= 1500:
            data1.pop(0)
            data1.append((Energy[3] - Energy[2]) / scale)
        else:
            data1.append((Energy[3] - Energy[2]) / scale)

        #potential energy
        if len(data2) >= 1500:
            data2.pop(0)
            data2.append((Energy[5] - Energy[4]) / scale)
        else:
            data2.append((Energy[5] - Energy[4]) / scale)
        #pairing index values with the list values in a new list
        #total energy
        pg.draw.line(self.context, (0, 0, 0), (0, 200), (1800, 200), 1)   
        pg.draw.lines(self.context, (255, 255, 255), False, [(x + 150, y + 200) for x, y in enumerate(data0)], 1)
   
        #kinetic energy
        pg.draw.line(self.context, (0, 0, 0), (0, 400), (1800, 400), 1)  
        pg.draw.lines(self.context, (255, 255, 255), False, [(x + 150, y + 400) for x, y in enumerate(data1)], 1)

        #potential energy
        pg.draw.line(self.context, (0, 0, 0), (0, 600), (1800, 600), 1)
        pg.draw.lines(self.context, (255, 255, 255), False, [(x + 150, y + 600) for x, y in enumerate(data2)], 1)

class DrawCartPendulum():

    def __init__(self, context, object):

        self.context = context
        self.object = object

    def draw(self):

        w = self.object.get_width()
        l = self.object.get_lengths()
        state = self.object.get_state()
        color = self.object.get_color()

        #pendulum position
        x = state[1] + l[1] * np.sin(state[0])
        y = state[2] + l[1] * np.cos(state[0])
        #x right and left corners
        edge = l[0] / 2

        #y top and bottom corners
        # ytc = ((l[0] - 20) / 2) * np.sin(0)
        # ybc = ((l[0] + 20) / 2) * np.sin(0)

        #top right -> bottom right -> bottom left -> top left
        pg.draw.polygon(self.context, color, ([state[1] + edge, state[2] + w], [state[1] + edge, state[2] - w], [state[1] - edge, state[2] - w], [state[1] - edge, state[2] + w]))
        pg.draw.circle(self.context, (0, 255, 0), (state[1], state[2]), 9)

        pg.draw.lines(self.context, (0, 0, 0), False, [(state[1] - 1, state[2] - 1), (x - 1, y - 1)], 2)
        pg.draw.circle(self.context, color, (x, y), 10)       

    def draw_data(self):
        pass

class DrawCartPendulumInX():

    def __init__(self, context, object):

        self.context = context
        self.object = object

    def draw(self):

        w = self.object.get_width()
        l = self.object.get_lengths()
        state = self.object.get_state()
        y = self.object.get_y()
        color = self.object.get_color()

        #pendulum position
        x = state[1] + l[1] * np.sin(state[0])
        yp = y + l[1] * np.cos(state[0])
        #x right and left corners
        edge = l[0] / 2

        #y top and bottom corners
        # ytc = ((l[0] - 20) / 2) * np.sin(0)
        # ybc = ((l[0] + 20) / 2) * np.sin(0)

        #top right -> bottom right -> bottom left -> top left
        pg.draw.polygon(self.context, color, ([state[1] + edge, y + w], [state[1] + edge, y - w], [state[1] - edge, y - w], [state[1] - edge, y + w]))
        pg.draw.circle(self.context, (0, 255, 0), (state[1], y), 9)

        pg.draw.lines(self.context, (0, 0, 0), False, [(state[1] - 1, y - 1), (x - 1, yp - 1)], 2)
        pg.draw.circle(self.context, color, (x, yp), 10)       


    def draw_data(self):
        pass
    