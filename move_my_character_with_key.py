from pico2d import *

width = 1280
height = 1024
frame = 0
fy = 100 # 100: 오른쪽, 0: 왼쪽
cx, cy = width // 2, height // 2
dx, dy = 0, 0

open_canvas(width, height)

grass = load_image('TUK_GROUND.png')
character = load_image('animation_sheet.png')

def move_character():
    global frame, fy, cx, cy, dx, dy



while True:
    clear_canvas()
    grass.draw(width // 2, height // 2)
    character.clip_draw(frame * 100, fy, 100, 100, cx, cy)
    move_character()
    update_canvas()
    delay(0.05)

close_canvas()