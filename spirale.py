import math
from config import *

# ======================================================
# SPIRALE PROGRESSIVE VERS LE RAYON TROCHOÏDAL
# ======================================================
def spirale_progressive(x_centre, y_centre):
    r = 0.0
    theta = 0.0
    dtheta = 0.1

    while r < R_tr:
        x = x_centre + r * math.cos(theta)
        y = y_centre + r * math.sin(theta)
        print(f"G1 X{x:.4f} Y{y:.4f} Z{z_travail:.4f} F{avance}")
        theta += dtheta
        r += (S_tr / (2 * math.pi)) * dtheta

    steps_last = int(2 * math.pi / dtheta)
    for i in range(steps_last):
        theta += dtheta
        x = x_centre + R_tr * math.cos(theta)
        y = y_centre + R_tr * math.sin(theta)
        print(f"G1 X{x:.4f} Y{y:.4f} Z{z_travail:.4f} F{avance}")
