import pygame as pg



# ---------- integration sketch ----------
# Assume you have: screen, clock, FONT, system, drawsystem, etc.
FONT = pg.font.SysFont(None, 28)
LABEL_FONT = pg.font.SysFont(None, 22)

# fields are created on reset and only shown while paused / input mode
vx_field = None
vy_field = None
input_mode = False   # True while waiting for user entry

def enter_input_mode():
    global vx_field, vy_field, input_mode
    input_mode = True
    # Enable text input + tell Pygame where to place OSK/IME candidate window
    pg.key.start_text_input()
    pg.key.set_text_input_rect(pg.Rect(400, 50, 100, 45))

    # Create fields near that rect
    vx_field = InputField((400, 50, 100, 45), "vx (m/s)", "20")
    vy_field = InputField((400, 110, 100, 45), "vy (m/s)", "-90")
    vx_field.active = True  # start focus on vx

def exit_input_mode_and_apply():
    global vx_field, vy_field, input_mode, physics_step
    input_mode = False
    pg.key.stop_text_input()

    # parse (fall back to 0 on bad input)
    try: vx = int(float(vx_field.text))
    except: vx = 0
    try: vy = int(float(vy_field.text))
    except: vy = 0

    # your existing objects: wall, ground must already exist
    system.set_state0([wall, ground, vx, vy])
    system.set_state([wall, ground, vx, vy])
    physics_step = 0

    # clear fields
    vx_field = None
    vy_field = None

# ---------- your loop skeleton ----------
# while run:
#   if ctrl.inputs() == 0: break
#   if ctrl.pause == 0 and not input_mode: integrate...
#   events: route to fields if input_mode
#   draw: if input_mode, draw fields

# Example event loop integration:
for event in pg.event.get():
    if event.type == pg.QUIT:
        run = False

    # If we’re in input mode, feed events to fields
    if input_mode and vx_field and vy_field:
        # Tab to switch focus
        if event.type == pg.KEYDOWN and event.key == pg.K_TAB:
            if vx_field.active:
                vx_field.active = False
                vy_field.active = True
                pg.key.set_text_input_rect(vy_field.rect)
            else:
                vy_field.active = False
                vx_field.active = True
                pg.key.set_text_input_rect(vx_field.rect)

        # Enter: commit if on vy (or commit from either; your choice)
        if event.type == pg.KEYDOWN and event.key in (pg.K_RETURN, pg.K_KP_ENTER):
            exit_input_mode_and_apply()
            ctrl.pause = 0  # resume simulation
        else:
            vx_field.handle_event(event)
            vy_field.handle_event(event)

    # You can also allow Esc to cancel input mode
    if input_mode and event.type == pg.KEYDOWN and event.key == pg.K_ESCAPE:
        input_mode = False
        pg.key.stop_text_input()

# Somewhere in your update step:
dt = clock.get_time() / 1000.0
if input_mode and vx_field and vy_field:
    vx_field.update(dt)
    vy_field.update(dt)

# Your control block (edited)
if ctrl.reset == 1:
    ctrl.pause = 1
    enter_input_mode()          # <-- start showing fields instead of hardcoding vx/vy
    ctrl.reset = 0              # avoid re-triggering this every frame

# Physics step (unchanged), but don’t integrate during input_mode
if ctrl.pause == 0 and not input_mode:
    system.set_state(rksystem.integrate(system.get_state(), dt))
    physics_time = dt * physics_step
    physics_step += 1

# Drawing
screen.fill((20, 22, 27))
drawsystem.draw(screen)  # or however you render your scene

if input_mode and vx_field and vy_field:
    # Draw a small panel
    pg.draw.rect(screen, (35, 38, 45), (370, 20, 180, 160), border_radius=12)
    vx_field.draw(screen, FONT, LABEL_FONT)
    vy_field.draw(screen, FONT, LABEL_FONT)
    hint = LABEL_FONT.render("Enter to apply • Tab to switch", True, (220,220,220))
    screen.blit(hint, (375, 170))

pg.display.flip()
