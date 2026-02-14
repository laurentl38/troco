import sys
import math

from config import *

from helicoide import descente_helicoide
from spirale import spirale_progressive
from trochoide import (
    generer_points_trochoide,
    trochoide_principale,
    calcul_point_depart
)
from finition_ligne import finition_ligne_continu_anti_horaire
from finition_arc import finition_arc_anti_horaire_oblond

# ======================================================
# GESTION SORTIE GCODE (CONFIG)
# ======================================================
stdout_original = sys.stdout
fichier_gcode = None

if export_gcode:
    fichier_gcode = open(nom_fichier_gcode, "w")

    if affichage_console:
        class DoubleSortie:
            def __init__(self, *sorties):
                self.sorties = sorties
            def write(self, texte):
                for s in self.sorties:
                    s.write(texte)
            def flush(self):
                for s in self.sorties:
                    s.flush()

        sys.stdout = DoubleSortie(sys.stdout, fichier_gcode)
    else:
        sys.stdout = fichier_gcode

# ======================================================
# FLUX PRINCIPAL
# ======================================================
print("%")
print("G21 G17 G90 G40 G80")

x_centre, y_centre = calcul_point_depart()

print(f"G0 Z{z_secu:.3f}")
print(f"G0 X{x_centre:.4f} Y{y_centre:.4f}")

descente_helicoide(x_centre, y_centre)
spirale_progressive(x_centre, y_centre)

points = generer_points_trochoide()
trochoide_principale(points)

print(f"G0 Z{z_secu:.3f}")

# ======================================================
# PASSE DE FINITION
# ======================================================
if finition_active:
    if trajectoire_type == "ligne":
        a = math.radians(angle_ligne_deg)
        x_start = x_depart + R_final * math.sin(a)
        y_start = y_depart - R_final * math.cos(a)
    else:
        a0 = math.radians(angle_depart_deg)
        x_start = xc_arc + (R_arc + R_final) * math.cos(a0)
        y_start = yc_arc + (R_arc + R_final) * math.sin(a0)

    print(f"G0 X{x_start:.4f} Y{y_start:.4f}")
    print(f"G1 Z{z_travail:.4f} F{avance_finition}")

    if trajectoire_type == "ligne":
        finition_ligne_continu_anti_horaire()
    else:
        finition_arc_anti_horaire_oblond()

print(f"G0 Z{z_secu:.3f}")
print("M30")
print("%")

# ======================================================
# FIN SORTIE GCODE
# ======================================================
if export_gcode:
    sys.stdout = stdout_original
    fichier_gcode.close()
