import numpy as np


def check_collision(bot1, bot2):
    a1, b1, c1 = bot1
    a2, b2, c2 = bot2
    x = (b1 * c2 - b2 * c1) / (a1 * b2 - a2 * b1)
    y = (a2 * c1 - a1 * c2) / (a1 * b2 - a2 * b1)
    return (round(x, 2), round(y, 2))


def check_surface(point1, point2, point3):
    x1, y1, z1 = point1
    x2, y2, z2 = point2
    x3, y3, z3 = point3
    A = np.array([[x1, y1, 1], [x2, y2, 1], [x3, y3, 1]])
    if np.linalg.det(A) == 0:
        return None
    B = np.array([z1, z2, z3])
    a, b, c = np.linalg.solve(A, B)
    return np.array([round(a, 2), round(b, 2), round(c, 2)])


def check_rotation(vec, rad):
    x, y, z = vec
    new_x = x * np.cos(rad) - y * np.sin(rad)
    new_y = x * np.sin(rad) + y * np.cos(rad)
    return np.array([round(new_x, 2), round(new_y, 2), round(z, 2)])
