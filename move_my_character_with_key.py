# Drill #5 제출 - 2022184007 김성민

from pico2d import *

width = 1280
height = 800
frame = 0
fy = 100 # 100: 오른쪽, 0: 왼쪽
cx, cy = width // 2, height // 2
dx, dy = 0, 0
half_w = 50
half_h = 50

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
    if cx + half_w > width:
        cx = width - half_w
    elif cx - half_w < 0:
        cx = half_w
    if cy + half_h > height:
        cy = height - half_h
    elif cy - half_h < 0:
        cy = half_h
    frame = (frame + 1) % 8
    delay(0.05)

close_canvas()