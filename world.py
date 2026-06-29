import numpy as np
dampning = 0.02
del_t = .1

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

