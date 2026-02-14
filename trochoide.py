import math
from config import *

# ======================================================
# FONCTION CERCLE 3 POINTS
# ======================================================
def cercle_3pts(p1, p2, p3):
    (x1, y1), (x2, y2), (x3, y3) = p1, p2, p3
    d = 2*(x1*(y2-y3) + x2*(y3-y1) + x3*(y1-y2))
    if abs(d) < 1e-8:
        return None
    ux = ((x1*x1+y1*y1)*(y2-y3) + (x2*x2+y2*y2)*(y3-y1) + (x3*x3+y3*y3)*(y1-y2)) / d
    uy = ((x1*x1+y1*y1)*(x3-x2) + (x2*x2+y2*y2)*(x1-x3) + (x3*x3+y3*y3)*(x2-x1)) / d
    r = math.hypot(x1-ux, y1-uy)
    return ux, uy, r

# ======================================================
# GÉNÉRATION DES POINTS POUR LA TROCHOÏDE
# ======================================================
def generer_points_trochoide():
    points = []
    if trajectoire_type == "ligne":
        a = math.radians(angle_ligne_deg)
        s = 0.0
        L_eff = int(longueur_ligne / S_tr) * S_tr
        while s <= L_eff:
            theta = 2 * math.pi * s / S_tr
            x = s + R_tr * math.cos(theta)
            y = R_tr * math.sin(theta)
            X = x_depart + x * math.cos(a) - y * math.sin(a)
            Y = y_depart + x * math.sin(a) + y * math.cos(a)
            points.append((X, Y))
            s += pas_s
    elif trajectoire_type == "arc":
        a0 = math.radians(angle_depart_deg)
        a1 = math.radians(angle_fin_deg)
        L = abs(a1 - a0) * R_arc
        s = 0.0
        while s <= L:
            frac = s / L
            alpha = a0 + frac * (a1 - a0)
            xc = xc_arc + R_arc * math.cos(alpha)
            yc = yc_arc + R_arc * math.sin(alpha)
            tx = -math.sin(alpha)
            ty = math.cos(alpha)
            nx = -ty
            ny = tx
            theta = -2 * math.pi * s / S_tr
            x = xc + R_tr * math.cos(theta) * nx + R_tr * math.sin(theta) * tx
            y = yc + R_tr * math.cos(theta) * ny + R_tr * math.sin(theta) * ty
            points.append((x, y))
            s += pas_s
    return points

# ======================================================
# TROCHOÏDE PRINCIPALE
# ======================================================
def trochoide_principale(points):
    i = 0
    fusion = None
    while i < len(points)-2:
        arc = cercle_3pts(points[i], points[i+1], points[i+2])
        if arc:
            cx, cy, r = arc
            if abs(r - R_tr) <= tol_rayon:
                if fusion is None:
                    fusion = {'cx': cx, 'cy': cy, 's': points[i], 'e': points[i+2]}
                elif abs(cx-fusion['cx'])<=tol_centre and abs(cy-fusion['cy'])<=tol_centre:
                    fusion['e'] = points[i+2]
                else:
                    x0, y0 = fusion['s']
                    xe, ye = fusion['e']
                    print(f"G3 X{xe:.4f} Y{ye:.4f} Z{z_travail:.4f} I{fusion['cx']-x0:.4f} J{fusion['cy']-y0:.4f} F{avance}")
                    fusion = {'cx':cx, 'cy':cy, 's':points[i], 'e':points[i+2]}
                i += 2
                continue
        if fusion:
            x0, y0 = fusion['s']
            xe, ye = fusion['e']
            print(f"G3 X{xe:.4f} Y{ye:.4f} Z{z_travail:.4f} I{fusion['cx']-x0:.4f} J{fusion['cy']-y0:.4f} F{avance}")
            fusion = None
        x, y = points[i+1]
        print(f"G1 X{x:.4f} Y{y:.4f} Z{z_travail:.4f} F{avance}")
        i += 1

# ======================================================
# POINT DE DÉPART / CENTRE DESCENTE
# ======================================================
def calcul_point_depart():
    if trajectoire_type == "arc":
        a0 = math.radians(angle_depart_deg)
        x_centre = xc_arc + R_arc * math.cos(a0)
        y_centre = yc_arc + R_arc * math.sin(a0)
    else:
        x_centre = x_depart
        y_centre = y_depart
    return x_centre, y_centre
