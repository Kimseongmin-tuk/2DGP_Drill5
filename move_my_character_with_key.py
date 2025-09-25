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
    event = get_events()

    for e in event:
        if e.type == SDL_QUIT:
            exit()
        elif e.type == SDL_KEYDOWN:
            if e.key == SDLK_LEFT:
                dx -= 1
                fy = 0
            elif e.key == SDLK_RIGHT:
                dx += 1
                fy = 100
            elif e.key == SDLK_UP:
                dy += 1
            elif e.key == SDLK_DOWN:
                dy -= 1
            elif e.key == SDLK_ESCAPE:
                exit()
        elif e.type == SDL_KEYUP:
            if e.key == SDLK_LEFT:
                dx += 1
            elif e.key == SDLK_RIGHT:
                dx -= 1
            elif e.key == SDLK_UP:
                dy -= 1
            elif e.key == SDLK_DOWN:
                dy += 1

while True:
    clear_canvas()
    grass.draw(width // 2, height // 2)
    character.clip_draw(frame * 100, fy, 100, 100, cx, cy)
    move_character()
    update_canvas()
    cx += dx * 10
    cy += dy * 10
    frame = (frame + 1) % 8
    delay(0.05)

close_canvas()