from pico2d import *

width = 1280
height = 1024

open_canvas(width, height)

grass = load_image('TUK_GROUND.png')
character = load_image('animation_sheet.png')

while True:
    clear_canvas()
    grass.draw(width // 2, height // 2)
    update_canvas()
    delay(0.05)

close_canvas()