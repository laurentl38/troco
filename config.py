import math

# ======================================================
# PARAMÈTRES USINAGE
# ======================================================
largeur_rainure = 20.0       # Largeur finale de la rainure (mm)
fraise_diam = 10.0           # Diamètre fraise (mm)

z_travail = -15.0            # Profondeur de travail (Z)
z_secu = 5.0                 # Hauteur de sécurité (Z)
avance = 250.0               # Avance en mm/min
pas_s = 0.1                  # Pas curviligne pour la trochoïde (fluidité)
tol_rayon = 0.02             # Tolérance pour fusion des arcs (rayon)
tol_centre = 0.02            # Tolérance pour fusion des arcs (centre)

# ======================================================
# PASSE DE FINITION (OPTION)
# ======================================================
finition_active = True        # Activer ou non la passe de finition
sur_epaisseur = 0.2           # Surépaisseur laissée par la trochoïde (mm)
avance_finition = 120.0       # Avance pour la passe de finition
recouvrement_finition = 1.0   # Recouvrement après la trajectoire en mm

# ======================================================
# PARAMÈTRES TROCHOÏDE (GEOMETRIE)
# ======================================================
fraction_pas = 0.5           # Fraction du diamètre outil pour le recouvrement trochoïdal

if largeur_rainure <= fraise_diam:
    raise ValueError("Largeur de rainure <= diamètre fraise : impossible")

R_final = (largeur_rainure - fraise_diam) / 2.0
R_tr = R_final - (sur_epaisseur if finition_active else 0.0)
S_tr = fraction_pas * fraise_diam

# ======================================================
# PARAMÈTRES TRAJECTOIRE
# ======================================================
trajectoire_type = "arc"  # "ligne" ou "arc"

# Paramètres ligne
longueur_ligne = 200.0
angle_ligne_deg = 45.0
x_depart = 0.0
y_depart = 0.0

# Paramètres arc
R_arc = 80.0
angle_depart_deg = 0.0
angle_fin_deg = 120.0
xc_arc = 50.0
yc_arc = 40.0

# ======================================================
# PARAMÈTRES HELICOÏDE
# ======================================================
diam_helice_ratio = 0.3
angle_rampe_deg = 5.0
D_h = diam_helice_ratio * fraise_diam

# ======================================================
# SORTIE GCODE
# ======================================================
export_gcode = True              # True = écrit un fichier .ngc
affichage_console = True          # True = affiche aussi à l'écran
nom_fichier_gcode = "programme.ngc"
