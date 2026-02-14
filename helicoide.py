import math
from config import *

# ======================================================
# DESCENTE HÉLICOÏDALE
# ======================================================
def descente_helicoide(x_centre, y_centre):
    L_tour = math.pi * D_h
    dz_tour = L_tour * math.tan(math.radians(angle_rampe_deg))
    nb_tours = abs(z_travail - z_secu) / dz_tour
    pts_tour = max(int(L_tour / 0.5), 6)
    steps = int(nb_tours * pts_tour)

    for i in range(1, steps + 1):
        t = 2 * math.pi * i / pts_tour
        z = z_secu + (z_travail - z_secu) * i / steps
        x = x_centre + D_h / 2 * math.cos(t)
        y = y_centre + D_h / 2 * math.sin(t)
        print(f"G1 X{x:.4f} Y{y:.4f} Z{z:.4f} F{avance}")
