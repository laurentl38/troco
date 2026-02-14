import math
from config import *

# ======================================================
# FINITION ARC OBLOND ANTI-HORAIRE (AVEC RECOUVREMENT)
# ======================================================
def finition_arc_anti_horaire_oblond():
    R_ext = R_arc + R_final
    R_int = R_arc - R_final

    a0 = math.radians(angle_depart_deg)
    a1 = math.radians(angle_fin_deg)

    angle_rec = recouvrement_finition / R_ext
    a0_over = a0 + angle_rec

    x_es = xc_arc + R_ext * math.cos(a0)
    y_es = yc_arc + R_ext * math.sin(a0)
    x_ee = xc_arc + R_ext * math.cos(a1)
    y_ee = yc_arc + R_ext * math.sin(a1)

    print("(# Passe de finition arc oblond anti-horaire avec recouvrement)")
    print(f"G1 F{avance_finition}")
    print(f"G1 X{x_es:.4f} Y{y_es:.4f} Z{z_travail:.4f}")
    print(f"G3 X{x_ee:.4f} Y{y_ee:.4f} Z{z_travail:.4f} I{xc_arc-x_es:.4f} J{yc_arc-y_es:.4f}")

    x_ie = xc_arc + R_int * math.cos(a1)
    y_ie = yc_arc + R_int * math.sin(a1)
    cx = (x_ee + x_ie) / 2
    cy = (y_ee + y_ie) / 2
    print(f"G3 X{x_ie:.4f} Y{y_ie:.4f} Z{z_travail:.4f} I{cx-x_ee:.4f} J{cy-y_ee:.4f}")

    x_is = xc_arc + R_int * math.cos(a0)
    y_is = yc_arc + R_int * math.sin(a0)
    print(f"G2 X{x_is:.4f} Y{y_is:.4f} Z{z_travail:.4f} I{xc_arc-x_ie:.4f} J{yc_arc-y_ie:.4f}")

    cx = (x_is + x_es) / 2
    cy = (y_is + y_es) / 2
    print(f"G3 X{x_es:.4f} Y{y_es:.4f} Z{z_travail:.4f} I{cx-x_is:.4f} J{cy-y_is:.4f}")

    x_over = xc_arc + R_ext * math.cos(a0_over)
    y_over = yc_arc + R_ext * math.sin(a0_over)

    print("(# Recouvrement de l'arc de départ)")
    print(f"G3 X{x_over:.4f} Y{y_over:.4f} Z{z_travail:.4f} I{xc_arc-x_es:.4f} J{yc_arc-y_es:.4f}")
