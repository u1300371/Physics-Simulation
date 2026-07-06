import numpy as np
import pygame
dampning = 0.02
del_t = .1
dim = (800, 800)



pygame.init()
screen = pygame.display.set_mode(dim)
clock = pygame.time.Clock()
running = True

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.MOUSEBUTTONDOWN:
            # event.button == 1 means left click (2 is middle, 3 is right)
            if event.button == 1: 
                # 2. Unpack the coordinates from event.pos
                x, y = event.pos
                print(f"Left clicked at X: {x}, Y: {y}")
            if event.button == 3: 
                # 2. Unpack the coordinates from event.pos
                x, y = event.pos
                print(f"Right clicked at X: {x}, Y: {y}")

    # fill the screen with a color to wipe away anything from last frame
    screen.fill("white")

    # RENDER YOUR GAME HERE

    # flip() the display to put your work on screen
    pygame.display.flip()

    clock.tick(60)  # limits FPS to 60

pygame.quit()







def calculate_pixel_colors(dimensions, wells):
    pixel_colors = [[]]
    for x in range(dimensions[0]):
        for y in range(dimensions[1]):
            pixel_colors[-1].append(calculate_collision(x, y, wells))
        pixel_colors.append([])
    return pixel_colors





##logic
def calculate_collision(x, y, wells):
    v = 0
    accel_total = np.array([0, 0])
    while True:
        calculate_acceleration_total(x,y, wells)
    
def calculate_acceleration_total(x, y, wells):
    accel_total = np.array([0, 0])
    for well in wells:
            accel_total += calculate_acceleration_vector(x, y, well)
    return accel_total * (1 - dampning)

def calculate_acceleration_vector(x, y, well):
    C = 1
    r = np.hypot(x - well[0], y - well[1])
    accel_mag = C/(r*r)
    rad = np.arctan2(y - well[1], x - well[0])
    x_accel = accel_mag * np.cos(rad)
    y_accel = accel_mag * np.sin(rad)
    return np.array([x_accel, y_accel])

