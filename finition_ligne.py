import math
from config import *

# ======================================================
# FINITION LIGNE CONTINUE ANTI-HORAIRE (AVEC RECOUVREMENT)
# ======================================================
def finition_ligne_continu_anti_horaire():
    R = R_final
    a = math.radians(angle_ligne_deg)
    ux = math.cos(a)
    uy = math.sin(a)
    nx = R * math.sin(a)
    ny = -R * math.cos(a)
    dx = longueur_ligne * ux
    dy = longueur_ligne * uy

    x_top_left  = x_depart + nx
    y_top_left  = y_depart + ny
    x_top_right = x_depart + dx + nx
    y_top_right = y_depart + dy + ny
    x_bot_right = x_depart + dx - nx
    y_bot_right = y_depart + dy - ny
    x_bot_left  = x_depart - nx
    y_bot_left  = y_depart - ny

    x_sortie = x_top_left + recouvrement_finition * ux
    y_sortie = y_top_left + recouvrement_finition * uy

    print("(# Passe de finition oblond continu - ANTI-HORAIRE avec recouvrement)")
    print(f"G1 F{avance_finition}")
    print(f"G1 X{x_top_left:.4f} Y{y_top_left:.4f} Z{z_travail:.4f}")
    print(f"G1 X{x_top_right:.4f} Y{y_top_right:.4f} Z{z_travail:.4f}")

    cx = (x_top_right + x_bot_right) / 2
    cy = (y_top_right + y_bot_right) / 2
    print(f"G3 X{x_bot_right:.4f} Y{y_bot_right:.4f} Z{z_travail:.4f} I{cx-x_top_right:.4f} J{cy-y_top_right:.4f}")

    print(f"G1 X{x_bot_left:.4f} Y{y_bot_left:.4f} Z{z_travail:.4f}")

    cx = (x_top_left + x_bot_left) / 2
    cy = (y_top_left + y_bot_left) / 2
    print(f"G3 X{x_top_left:.4f} Y{y_top_left:.4f} Z{z_travail:.4f} I{cx-x_bot_left:.4f} J{cy-y_bot_left:.4f}")

    print("(# Recouvrement de la ligne de départ)")
    print(f"G1 X{x_sortie:.4f} Y{y_sortie:.4f} Z{z_travail:.4f}")
