import pygame as pg
from dynamics.src import PygameDblPendulum
from dynamics.src import PygamePendulum
from dynamics.src import PygameCartPendulumInX
from dynamics.src import PygameBlock
from fields.src import pygamebodies
from fields.src import pygamegravity
from fields.src import pygameelectric

rect_pos = [25, 100] # top left corner
rect_dim = [600, 125] # width | height
rect_spacing = 150
systems = ["Double Pendulum", "Pendulum", "Plock", "CartPend", "Gravitational Field", "Electric Field", "Stellar Objects"]
systerms = [lambda context : PygameDblPendulum.main(context), lambda context : PygamePendulum.main(context), lambda context : PygameBlock.main(context), 
            lambda context : PygameCartPendulumInX.main(context), lambda context : pygamegravity.main(context), lambda context : pygameelectric.main(context), 
            lambda context : pygamebodies.main(context)
            ]

def UI(context, font):
    DynamicsTxt = font.render("Dynamics", 1, (200, 200, 200))
    context.blit(DynamicsTxt, (25, 25))    
    
    i=0
    for system in systems:
        pg.draw.rect(context, (255, 255, 255), ((rect_pos[0], rect_pos[1] + i*rect_spacing), (rect_dim[0], rect_dim[1])), width = 1)
        Txt = font.render(system, 1, (200, 200, 200))
        context.blit(Txt, (rect_pos[0], rect_pos[1] + 25 + i*rect_spacing))
        
        
        if pg.mouse.get_pressed()[0]:
            if rect_pos[0] < pg.mouse.get_pos()[0] < rect_pos[0] + rect_dim[0]:
                if rect_pos[1] + i*rect_dim[1] < pg.mouse.get_pos()[1] < rect_pos[1] + rect_dim[1] + i*rect_spacing:
                    pg.display.set_caption(system)
                    systerms[i](context)
            
        i += 1

    pg.display.update()
    
    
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

    def draw(self, surf, font, label_font=None):
        if label_font is None:
            label_font = font

        # box
        pg.draw.rect(surf, (230,230,230), self.rect, border_radius=8)
        pg.draw.rect(surf, (0,0,0), self.rect, 2, border_radius=8)

        # label above
        label_s = label_font.render(self.label, True, (240,240,240))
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
