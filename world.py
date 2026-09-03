from turtle import width

import numpy as np
import pygame
from numba import njit

dampning = 0.2
del_t = .01
dim = (200, 200)
FPS = 60

wells = []
ball_pos = None
ball_vel = (0, 0)

@njit
def calculate_pixel_colors(dimensions, wells):
    pixel_colors = np.empty((dim[0], dim[1]), dtype=np.int16)

    for x in range(dimensions[0]):
        for y in range(dimensions[1]):
            pixel_colors[x, y] = calculate_collision(x, y, wells)
    
    return pixel_colors



##logic
@njit
def calculate_collision(x, y, wells):
    ball_pos = (x, y)
    ball_vel = (0, 0)
    
    i = 0

    while True:
        if  i >= 1000:
            return -1
        i += 1
        ball_pos = (ball_pos[0] + ball_vel[0] * del_t, ball_pos[1] + ball_vel[1] * del_t)

        for j in range(len(wells)):
                    well = wells[j]
        
                    if np.hypot(ball_pos[0] - well[0], ball_pos[1] - well[1]) < 10:
                        return j

        accel_total = calculate_acceleration_total(ball_pos[0], ball_pos[1], wells)
        ball_vel = (ball_vel[0] + accel_total[0] * del_t, ball_vel[1] + accel_total[1] * del_t)


@njit
def calculate_acceleration_total(x, y, wells):
    accel_total = np.array([0.0, 0.0])
    for well in wells:
            accel_total += calculate_acceleration_vector(x, y, well)
    return accel_total * (1 - dampning)

@njit
def calculate_acceleration_vector(x, y, well):
    C = 10000000
    r = np.hypot(x - well[0], y - well[1])
    if r == 0:
        return np.array([0.0, 0.0])
    accel_mag = C/(r*r)
    rad = np.arctan2(y - well[1], x - well[0])
    x_accel = accel_mag * np.cos(rad)
    y_accel = accel_mag * np.sin(rad)
    return np.array([-x_accel, -y_accel])



#Main pygame loop
pygame.init()
screen = pygame.display.set_mode(dim, pygame.SCALED)
clock = pygame.time.Clock()
running = True
state_has_changed = False
pixel_colors = None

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
                print(f"Ball at X: {x}, Y: {y}")
                ball_pos = (x, y)
                ball_vel = (0, 0)
            if event.button == 2:
                # 2. Unpack the coordinates from event.pos
                x, y = event.pos
                for well in wells:
                    if np.hypot(x - well[0], y - well[1]) < 10:  # Check if click is within 10 pixels of the well
                        wells.remove(well)
                print(f"Well removed at X: {x}, Y: {y}")
                state_has_changed = True
            if event.button == 3: 
                # 2. Unpack the coordinates from event.pos
                x, y = event.pos
                wells.append((x, y))
                print(f"Well added at X: {x}, Y: {y}")
                if len(wells) > 1:
                    state_has_changed = True
                

    if state_has_changed:
        well_array = np.asarray(wells, dtype=np.float64).reshape(-1, 2)
        pixel_colors = calculate_pixel_colors(dim, well_array)
        state_has_changed = False

    # fill the screen with a color to wipe away anything from last frame
    

    # RENDER YOUR GAME HERE
    if pixel_colors is not None:
        for x in range(dim[0]):
            for y in range(dim[1]):
                color_index = pixel_colors[x][y]
                if color_index == -1:
                    screen.set_at((x, y), (255, 255, 255))  # White for no collision
                elif color_index == 0:
                    screen.set_at((x, y), (255, 0, 0))  # Red for collision
                elif color_index == 1:
                    screen.set_at((x, y), (0, 255, 0))  # Green for collision
                elif color_index == 2:
                    screen.set_at((x, y), (0, 0, 255))  # Blue for collision
                elif color_index == 3:
                    screen.set_at((x, y), (255, 255, 0))  # Yellow for collision
                elif color_index == 4:
                    screen.set_at((x, y), (128, 0, 128))  # Purple for collision
                elif color_index == 5:
                    screen.set_at((x, y), (255, 165, 0))  # Orange for collision
                elif color_index == 6:
                    screen.set_at((x, y), (255, 192, 203))  # Pink for collision
                elif color_index == 7:
                    screen.set_at((x, y), (0, 255, 255))  # Cyan for collision
                else:
                    screen.set_at((x, y), (128, 128, 128))  # Gray for other collision
    else:
        screen.fill("white")

    
    if ball_pos != None:
        pygame.draw.circle(screen, "white", ball_pos, 5)

        for i in range(int((1/FPS)/del_t)):
            ball_pos = (ball_pos[0] + ball_vel[0] * del_t, ball_pos[1] + ball_vel[1] * del_t)
            accel_total = calculate_acceleration_total(ball_pos[0], ball_pos[1], wells)
            print(accel_total)
            ball_vel = (ball_vel[0] + accel_total[0] * del_t, ball_vel[1] + accel_total[1] * del_t)
            
            for well in wells:
                if np.hypot(ball_pos[0] - well[0], ball_pos[1] - well[1]) < 10:
                    print(f"Ball collided with well at {well}")
                    ball_pos = None
                    ball_vel = (0, 0)
                    break
            print(f"Ball position: {ball_pos}, Ball velocity: {ball_vel}")

    for well in wells:
        pygame.draw.circle(screen, "black", well, 10)

    # flip() the display to put your work on screen
    pygame.display.flip()

    clock.tick(FPS)  # limits FPS to 60

pygame.quit()