"""
Unit V, Chapter I: Isometric Projections (Questions 1 to 8)
Strictly distinguishes Isometric View (scale = 1.0) vs Isometric Projection (scale = sqrt(2/3) = 0.8165).
"""

import math
from pathlib import Path
from typing import List, Tuple, Dict
from eg_autocad_helper import (
    AutoCADScript, Point2D, ISO_SCALE, iso_to_2d, regular_polygon, dist2d, fmt
)

OUT_DIR = Path(__file__).parent / "Unit5_Ch1_Isometric_Projections"


def iso_circle_points(
    cx: float, cy: float, cz: float, r: float, plane: str, scale: float, n: int = 48
) -> List[Point2D]:
    """Return 2D isometric points of a circle in 'XY', 'YZ', or 'XZ' plane."""
    pts: List[Point2D] = []
    for i in range(n + 1):
        t = 2.0 * math.pi * i / n
        ct, st = r * math.cos(t), r * math.sin(t)
        if plane == "XY":
            pts.append(iso_to_2d(cx + ct, cy + st, cz, scale))
        elif plane == "YZ":
            pts.append(iso_to_2d(cx, cy + ct, cz + st, scale))
        else:  # XZ
            pts.append(iso_to_2d(cx + ct, cy, cz + st, scale))
    return pts


def draw_iso_axes(scr: AutoCADScript, origin: Point2D, length: float = 20.0) -> None:
    """Draw 30/150/90 isometric reference axes."""
    p_x = (origin[0] + length * math.cos(math.radians(30)), origin[1] + length * 0.5)
    p_y = (origin[0] - length * math.cos(math.radians(30)), origin[1] + length * 0.5)
    p_z = (origin[0], origin[1] + length)
    scr.line(origin, p_x, layer="PROJECTORS_CONSTR")
    scr.line(origin, p_y, layer="PROJECTORS_CONSTR")
    scr.line(origin, p_z, layer="PROJECTORS_CONSTR")
    scr.text((p_x[0] + 3.0, p_x[1]), "X (30°)", height=2.5)
    scr.text((p_y[0] - 4.0, p_y[1]), "Y (150°)", height=2.5)
    scr.text((p_z[0], p_z[1] + 3.0), "Z", height=2.5)


def solve_q1_cone_iso_view_vertical() -> Dict[str, str]:
    scr = AutoCADScript("Unit V Ch 1 Q1: Cone Isometric View (Axis Vertical)")
    r, h = 25.0, 60.0
    s = 1.0  # Isometric View
    cx, cy = 25.0, 25.0

    # Bounding rhombus on XY plane
    rhombus = [
        iso_to_2d(0, 0, 0, s),
        iso_to_2d(50, 0, 0, s),
        iso_to_2d(50, 50, 0, s),
        iso_to_2d(0, 50, 0, s),
    ]
    scr.polyline(rhombus, closed=True, layer="PROJECTORS_CONSTR")

    apex = iso_to_2d(cx, cy, h, s)
    base_center = iso_to_2d(cx, cy, 0, s)
    scr.line(base_center, apex, layer="AXIS_CENTER")

    # Base ellipse points; split visible front vs hidden back
    pts = iso_circle_points(cx, cy, 0, r, "XY", s, n=64)
    # Find extreme tangent points from apex to base ellipse (max/min angle from apex)
    angles = [math.atan2(p[1] - apex[1], p[0] - apex[0]) for p in pts[:-1]]
    idx_left = min(range(len(angles)), key=lambda i: angles[i])   # most negative angle (leftmost)
    idx_right = max(range(len(angles)), key=lambda i: angles[i])  # wait: apex is above, so angles are around -90 deg (-pi/2)
    # Leftmost tangent has smallest angle (e.g. -120 deg), rightmost has largest angle (e.g. -60 deg)
    # Visible arc is the lower front arc between idx_left and idx_right!
    vis_pts = []
    hid_pts = []
    for i, p in enumerate(pts[:-1]):
        # Check if p is on the lower side of line (pts[idx_left] -> pts[idx_right])
        pL, pR = pts[idx_left], pts[idx_right]
        cross = (pR[0] - pL[0]) * (p[1] - pL[1]) - (pR[1] - pL[1]) * (p[0] - pL[0])
        if cross <= 0:
            vis_pts.append((i, p))
        else:
            hid_pts.append((i, p))

    # Build contiguous arcs
    def draw_arc_from_indices(idx_start: int, idx_end: int, layer: str) -> None:
        arc = []
        n = len(pts) - 1
        cur = idx_start
        while True:
            arc.append(pts[cur])
            if cur == idx_end:
                break
            cur = (cur + 1) % n
        scr.polyline(arc, closed=False, layer=layer)

    # Determine which direction from idx_left to idx_right goes through the bottom (lower y)
    mid_y_fwd = pts[(idx_left + 1) % 64][1]
    if mid_y_fwd < pts[idx_left][1]:
        draw_arc_from_indices(idx_left, idx_right, "VISIBLE_EDGES")
        draw_arc_from_indices(idx_right, idx_left, "HIDDEN_LINES")
    else:
        draw_arc_from_indices(idx_right, idx_left, "VISIBLE_EDGES")
        draw_arc_from_indices(idx_left, idx_right, "HIDDEN_LINES")

    scr.line(pts[idx_left], apex, layer="VISIBLE_EDGES")
    scr.line(pts[idx_right], apex, layer="VISIBLE_EDGES")

    draw_iso_axes(scr, iso_to_2d(0, 0, 0, s), 18.0)
    scr.text((0.0, -12.0), "Q1: Cone Isometric View (1:1, Dia 50, Axis 60 Vertical)", height=3.0)
    scr.save(OUT_DIR / "Q1_Cone_Isometric_View_Vertical.scr")
    return {
        "file": "Unit5_Ch1_Isometric_Projections/Q1_Cone_Isometric_View_Vertical.scr",
        "logic": "Isometric View (scale 1:1). Base circle (dia 50) constructed in XY isometric rhombus at z=0, apex at z=60, tangent generators drawn to extreme ellipse points.",
        "values": "Scale = 1.0000 (Isometric View), Base dia = 50 mm, Axis = 60 mm"
    }


def solve_q2_cone_iso_proj_horiz() -> Dict[str, str]:
    scr = AutoCADScript("Unit V Ch 1 Q2: Cone Isometric Projection (Axis Horizontal)")
    r, h = 25.0, 60.0
    s = ISO_SCALE  # Isometric Projection (0.8165)
    cy, cz = 25.0, 25.0

    rhombus = [
        iso_to_2d(0, 0, 0, s),
        iso_to_2d(0, 50, 0, s),
        iso_to_2d(0, 50, 50, s),
        iso_to_2d(0, 0, 50, s),
    ]
    scr.polyline(rhombus, closed=True, layer="PROJECTORS_CONSTR")

    apex = iso_to_2d(h, cy, cz, s)
    base_center = iso_to_2d(0, cy, cz, s)
    scr.line(base_center, apex, layer="AXIS_CENTER")

    pts = iso_circle_points(0, cy, cz, r, "YZ", s, n=64)
    # Full base ellipse in YZ plane faces the viewer (+X goes right-up, wait: base is at x=0, apex at x=60!)
    # Looking from front-right, the base at x=0 is facing AWAY from +X, so the outer/back half is visible and inner half facing apex is hidden!
    # Compute tangent points from apex to ellipse
    angles = [math.atan2(p[1] - apex[1], p[0] - apex[0]) for p in pts[:-1]]
    idx_a = min(range(len(angles)), key=lambda i: angles[i])
    idx_b = max(range(len(angles)), key=lambda i: angles[i])
    # Since apex is to the right of base, angles are around +/- 150 deg (wrap around pi)!
    # Better: use angle relative to vector (base_center - apex)
    ref_ang = math.atan2(base_center[1] - apex[1], base_center[0] - apex[0])
    rel_angles = [math.atan2(math.sin(a - ref_ang), math.cos(a - ref_ang)) for a in angles]
    idx_min = min(range(len(rel_angles)), key=lambda i: rel_angles[i])
    idx_max = max(range(len(rel_angles)), key=lambda i: rel_angles[i])

    # Midpoint check: point farthest from apex is visible!
    def draw_arc(i1: int, i2: int, layer: str) -> None:
        arc = []
        n = len(pts) - 1
        cur = i1
        while True:
            arc.append(pts[cur])
            if cur == i2:
                break
            cur = (cur + 1) % n
        scr.polyline(arc, closed=False, layer=layer)

    d_fwd = dist2d(pts[(idx_min + 4) % 64], apex)
    d_bwd = dist2d(pts[(idx_min - 4) % 64], apex)
    if d_fwd > d_bwd:
        draw_arc(idx_min, idx_max, "VISIBLE_EDGES")
        draw_arc(idx_max, idx_min, "HIDDEN_LINES")
    else:
        draw_arc(idx_max, idx_min, "VISIBLE_EDGES")
        draw_arc(idx_min, idx_max, "HIDDEN_LINES")

    scr.line(pts[idx_min], apex, layer="VISIBLE_EDGES")
    scr.line(pts[idx_max], apex, layer="VISIBLE_EDGES")

    draw_iso_axes(scr, iso_to_2d(0, 0, 0, s), 16.0)
    scr.text((0.0, -12.0), "Q2: Cone Isometric Projection (0.8165, Dia 50, Axis 60 Horizontal)", height=3.0)
    scr.save(OUT_DIR / "Q2_Cone_Isometric_Projection_Horizontal.scr")
    return {
        "file": "Unit5_Ch1_Isometric_Projections/Q2_Cone_Isometric_Projection_Horizontal.scr",
        "logic": "Isometric Projection (scale 0.8165). Base circle in YZ isometric rhombus at x=0, horizontal axis along +X to apex at x=60.",
        "values": f"Scale = {s:.4f} (Isometric Projection), Iso axis = {h*s:.2f} mm, Iso dia = {50*s:.2f} mm"
    }


def solve_q3_pentagonal_pyramid_iso_view_vertical() -> Dict[str, str]:
    scr = AutoCADScript("Unit V Ch 1 Q3: Pentagonal Pyramid Isometric View (Axis Vertical)")
    side, h = 30.0, 60.0
    s = 1.0
    # Regular pentagon in 2D
    pent = regular_polygon(5, side, (0, 0), start_angle_deg=-90.0)
    min_x = min(p[0] for p in pent)
    min_y = min(p[1] for p in pent)
    pent = [(p[0] - min_x, p[1] - min_y) for p in pent]
    cx = -min_x
    cy = -min_y
    max_x = max(p[0] for p in pent)
    max_y = max(p[1] for p in pent)

    # Bounding box in XY
    box = [iso_to_2d(0, 0, 0, s), iso_to_2d(max_x, 0, 0, s), iso_to_2d(max_x, max_y, 0, s), iso_to_2d(0, max_y, 0, s)]
    scr.polyline(box, closed=True, layer="PROJECTORS_CONSTR")

    base_2d = [iso_to_2d(p[0], p[1], 0, s) for p in pent]
    apex_2d = iso_to_2d(cx, cy, h, s)
    c_2d = iso_to_2d(cx, cy, 0, s)
    scr.line(c_2d, apex_2d, layer="AXIS_CENTER")

    # Visibility: front-facing edges (indices 4-0, 0-1, 1-2) visible; back edges (2-3, 3-4) hidden
    vis_base = [(4, 0), (0, 1), (1, 2)]
    hid_base = [(2, 3), (3, 4)]
    for i, j in vis_base:
        scr.line(base_2d[i], base_2d[j], layer="VISIBLE_EDGES")
    for i, j in hid_base:
        scr.line(base_2d[i], base_2d[j], layer="HIDDEN_LINES")
    for i in (4, 0, 1, 2):
        scr.line(base_2d[i], apex_2d, layer="VISIBLE_EDGES")
    scr.line(base_2d[3], apex_2d, layer="HIDDEN_LINES")

    draw_iso_axes(scr, iso_to_2d(0, 0, 0, s), 18.0)
    scr.text((0.0, -12.0), "Q3: Pentagonal Pyramid Isometric View (1:1, Base 30, Axis 60 Vertical)", height=3.0)
    scr.save(OUT_DIR / "Q3_Pentagonal_Pyramid_Iso_View_Vertical.scr")
    return {
        "file": "Unit5_Ch1_Isometric_Projections/Q3_Pentagonal_Pyramid_Iso_View_Vertical.scr",
        "logic": "Isometric View (scale 1:1). Pentagon enclosed in bounding rectangle, corners transferred by offset coordinates onto XY plane, apex at z=60.",
        "values": f"Scale = 1.0000, Base edge = 30 mm, Axis = 60 mm, Bounding box = {max_x:.2f} x {max_y:.2f} mm"
    }


def solve_q4_pentagonal_pyramid_iso_proj_horiz() -> Dict[str, str]:
    scr = AutoCADScript("Unit V Ch 1 Q4: Pentagonal Pyramid Isometric Projection (Axis Horizontal)")
    side, h = 30.0, 60.0
    s = ISO_SCALE
    pent = regular_polygon(5, side, (0, 0), start_angle_deg=-90.0)
    min_y = min(p[0] for p in pent)
    min_z = min(p[1] for p in pent)
    pent = [(p[0] - min_y, p[1] - min_z) for p in pent]
    cy, cz = -min_y, -min_z
    max_y = max(p[0] for p in pent)
    max_z = max(p[1] for p in pent)

    box = [iso_to_2d(0, 0, 0, s), iso_to_2d(0, max_y, 0, s), iso_to_2d(0, max_y, max_z, s), iso_to_2d(0, 0, max_z, s)]
    scr.polyline(box, closed=True, layer="PROJECTORS_CONSTR")

    base_2d = [iso_to_2d(0, p[0], p[1], s) for p in pent]
    apex_2d = iso_to_2d(h, cy, cz, s)
    c_2d = iso_to_2d(0, cy, cz, s)
    scr.line(c_2d, apex_2d, layer="AXIS_CENTER")

    # Outer boundary + visible slant edges
    for i in range(5):
        j = (i + 1) % 5
        layer = "VISIBLE_EDGES" if i in (1, 2, 3) else "HIDDEN_LINES"
        scr.line(base_2d[i], base_2d[j], layer=layer)
    for i in range(5):
        layer = "VISIBLE_EDGES" if i in (0, 1, 2, 3, 4) and i != 0 else "HIDDEN_LINES"
        scr.line(base_2d[i], apex_2d, layer=layer)

    draw_iso_axes(scr, iso_to_2d(0, 0, 0, s), 16.0)
    scr.text((0.0, -12.0), "Q4: Pentagonal Pyramid Isometric Projection (0.8165, Base 30, Axis 60 Horizontal)", height=3.0)
    scr.save(OUT_DIR / "Q4_Pentagonal_Pyramid_Iso_Proj_Horizontal.scr")
    return {
        "file": "Unit5_Ch1_Isometric_Projections/Q4_Pentagonal_Pyramid_Iso_Proj_Horizontal.scr",
        "logic": "Isometric Projection (scale 0.8165). Pentagon enclosed in YZ bounding box at x=0, horizontal axis along +X to apex at x=60.",
        "values": f"Scale = {s:.4f}, Iso base edge = {side*s:.2f} mm, Iso axis = {h*s:.2f} mm"
    }


def solve_q5_cylinder_iso_view_vertical() -> Dict[str, str]:
    scr = AutoCADScript("Unit V Ch 1 Q5: Cylinder Isometric View (Axis Vertical)")
    r, h = 25.0, 60.0
    s = 1.0
    cx, cy = 25.0, 25.0

    top_pts = iso_circle_points(cx, cy, h, r, "XY", s, n=64)
    bot_pts = iso_circle_points(cx, cy, 0, r, "XY", s, n=64)
    scr.polyline(top_pts[:-1], closed=True, layer="VISIBLE_EDGES")

    # Extreme left & right x points on ellipses
    idx_l = min(range(64), key=lambda i: bot_pts[i][0])
    idx_r = max(range(64), key=lambda i: bot_pts[i][0])
    scr.line(bot_pts[idx_l], top_pts[idx_l], layer="VISIBLE_EDGES")
    scr.line(bot_pts[idx_r], top_pts[idx_r], layer="VISIBLE_EDGES")

    # Bottom ellipse: lower half visible, upper half hidden
    def draw_arc(i1: int, i2: int, layer: str) -> None:
        arc = []
        cur = i1
        while True:
            arc.append(bot_pts[cur])
            if cur == i2:
                break
            cur = (cur + 1) % 64
        scr.polyline(arc, closed=False, layer=layer)

    if bot_pts[(idx_l + 1) % 64][1] < bot_pts[idx_l][1]:
        draw_arc(idx_l, idx_r, "VISIBLE_EDGES")
        draw_arc(idx_r, idx_l, "HIDDEN_LINES")
    else:
        draw_arc(idx_r, idx_l, "VISIBLE_EDGES")
        draw_arc(idx_l, idx_r, "HIDDEN_LINES")

    scr.line(iso_to_2d(cx, cy, 0, s), iso_to_2d(cx, cy, h, s), layer="AXIS_CENTER")
    draw_iso_axes(scr, iso_to_2d(0, 0, 0, s), 18.0)
    scr.text((0.0, -12.0), "Q5: Cylinder Isometric View (1:1, Dia 50, Axis 60 Vertical)", height=3.0)
    scr.save(OUT_DIR / "Q5_Cylinder_Isometric_View_Vertical.scr")
    return {
        "file": "Unit5_Ch1_Isometric_Projections/Q5_Cylinder_Isometric_View_Vertical.scr",
        "logic": "Isometric View (scale 1:1). Top and bottom ellipses at z=60 and z=0 connected by extreme vertical tangent generators.",
        "values": "Scale = 1.0000, Diameter = 50 mm, Axis = 60 mm"
    }


def solve_q6_cylinder_iso_proj_horiz() -> Dict[str, str]:
    scr = AutoCADScript("Unit V Ch 1 Q6: Cylinder Isometric Projection (Axis Horizontal)")
    r, h = 25.0, 60.0
    s = ISO_SCALE
    cy, cz = 25.0, 25.0

    front_pts = iso_circle_points(h, cy, cz, r, "YZ", s, n=64)
    back_pts = iso_circle_points(0, cy, cz, r, "YZ", s, n=64)
    scr.polyline(front_pts[:-1], closed=True, layer="VISIBLE_EDGES")

    # Tangent direction is +30 deg: normal is (-sin30, cos30) = (-0.5, 0.866)
    nx, ny = -0.5, math.cos(math.radians(30))
    idx_top = max(range(64), key=lambda i: back_pts[i][0] * nx + back_pts[i][1] * ny)
    idx_bot = min(range(64), key=lambda i: back_pts[i][0] * nx + back_pts[i][1] * ny)
    scr.line(back_pts[idx_top], front_pts[idx_top], layer="VISIBLE_EDGES")
    scr.line(back_pts[idx_bot], front_pts[idx_bot], layer="VISIBLE_EDGES")

    def draw_arc(i1: int, i2: int, layer: str) -> None:
        arc = []
        cur = i1
        while True:
            arc.append(back_pts[cur])
            if cur == i2:
                break
            cur = (cur + 1) % 64
        scr.polyline(arc, closed=False, layer=layer)

    # Outer/leftmost arc of back_pts (smaller x) is visible; inner/rightmost is hidden
    if back_pts[(idx_top + 1) % 64][0] < back_pts[idx_top][0]:
        draw_arc(idx_top, idx_bot, "VISIBLE_EDGES")
        draw_arc(idx_bot, idx_top, "HIDDEN_LINES")
    else:
        draw_arc(idx_bot, idx_top, "VISIBLE_EDGES")
        draw_arc(idx_top, idx_bot, "HIDDEN_LINES")

    scr.line(iso_to_2d(0, cy, cz, s), iso_to_2d(h, cy, cz, s), layer="AXIS_CENTER")
    draw_iso_axes(scr, iso_to_2d(0, 0, 0, s), 16.0)
    scr.text((0.0, -12.0), "Q6: Cylinder Isometric Projection (0.8165, Dia 50, Axis 60 Horizontal)", height=3.0)
    scr.save(OUT_DIR / "Q6_Cylinder_Isometric_Projection_Horizontal.scr")
    return {
        "file": "Unit5_Ch1_Isometric_Projections/Q6_Cylinder_Isometric_Projection_Horizontal.scr",
        "logic": "Isometric Projection (scale 0.8165). Two YZ ellipses at x=0 and x=60 connected by 30-deg tangent generators.",
        "values": f"Scale = {s:.4f}, Iso dia = {50*s:.2f} mm, Iso axis = {h*s:.2f} mm"
    }


def solve_q7_frustum_square_pyramid_sphere() -> Dict[str, str]:
    scr = AutoCADScript("Unit V Ch 1 Q7: Frustum of Square Pyramid + Sphere (Isometric View)")
    b, t, h, r_sph = 50.0, 30.0, 60.0, 10.0
    s = 1.0
    cx, cy = 25.0, 25.0
    off = (b - t) * 0.5  # 10 mm

    bot = [iso_to_2d(0, 0, 0, s), iso_to_2d(b, 0, 0, s), iso_to_2d(b, b, 0, s), iso_to_2d(0, b, 0, s)]
    top = [iso_to_2d(off, off, h, s), iso_to_2d(b - off, off, h, s), iso_to_2d(b - off, b - off, h, s), iso_to_2d(off, b - off, h, s)]

    scr.polyline(top, closed=True, layer="VISIBLE_EDGES")
    # Front base edges (0-1, 0-3? Wait: 0=(0,0) is front-bottom, 1=(50,0) is right, 3=(0,50) is left, 2=(50,50) is back-top)
    scr.line(bot[0], bot[1], layer="VISIBLE_EDGES")
    scr.line(bot[0], bot[3], layer="VISIBLE_EDGES")
    scr.line(bot[1], bot[2], layer="HIDDEN_LINES")
    scr.line(bot[2], bot[3], layer="HIDDEN_LINES")
    for i in (0, 1, 3):
        scr.line(bot[i], top[i], layer="VISIBLE_EDGES")
    scr.line(bot[2], top[2], layer="HIDDEN_LINES")

    # Sphere centrally above top face: center at (25, 25, 60 + 10)
    sph_c = iso_to_2d(cx, cy, h + r_sph, s)
    r_sph_iso_view = r_sph / ISO_SCALE  # 12.2474 mm in Isometric View (1:1)
    scr.circle(sph_c, r_sph_iso_view, layer="VISIBLE_EDGES")
    scr.line(iso_to_2d(cx, cy, 0, s), sph_c, layer="AXIS_CENTER")

    draw_iso_axes(scr, iso_to_2d(0, 0, 0, s), 18.0)
    scr.text((0.0, -12.0), "Q7: Frustum of Square Pyramid (50/30, H=60) + Sphere (R=10) Iso View", height=3.0)
    scr.save(OUT_DIR / "Q7_Frustum_Square_Pyramid_Sphere_Iso_View.scr")
    return {
        "file": "Unit5_Ch1_Isometric_Projections/Q7_Frustum_Square_Pyramid_Sphere_Iso_View.scr",
        "logic": "Isometric View (scale 1:1). Base 50x50 at z=0, top 30x30 at z=60, sphere center at z=70 with apparent Isometric View radius R/0.8165 = 12.25 mm.",
        "values": f"Scale = 1.0000, Base = 50 mm, Top = 30 mm, H = 60 mm, Sphere apparent R = {r_sph_iso_view:.2f} mm"
    }


def solve_q8_frustum_cone_sphere() -> Dict[str, str]:
    scr = AutoCADScript("Unit V Ch 1 Q8: Frustum of Cone + Sphere (Isometric View)")
    r_bot, r_top, h, r_sph = 25.0, 15.0, 60.0, 10.0
    s = 1.0
    cx, cy = 25.0, 25.0

    top_pts = iso_circle_points(cx, cy, h, r_top, "XY", s, n=64)
    bot_pts = iso_circle_points(cx, cy, 0, r_bot, "XY", s, n=64)
    scr.polyline(top_pts[:-1], closed=True, layer="VISIBLE_EDGES")

    # Extreme tangent generators between top and bottom ellipses (leftmost & rightmost)
    idx_l = min(range(64), key=lambda i: bot_pts[i][0])
    idx_r = max(range(64), key=lambda i: bot_pts[i][0])
    scr.line(bot_pts[idx_l], top_pts[idx_l], layer="VISIBLE_EDGES")
    scr.line(bot_pts[idx_r], top_pts[idx_r], layer="VISIBLE_EDGES")

    def draw_arc(i1: int, i2: int, layer: str) -> None:
        arc = []
        cur = i1
        while True:
            arc.append(bot_pts[cur])
            if cur == i2:
                break
            cur = (cur + 1) % 64
        scr.polyline(arc, closed=False, layer=layer)

    if bot_pts[(idx_l + 1) % 64][1] < bot_pts[idx_l][1]:
        draw_arc(idx_l, idx_r, "VISIBLE_EDGES")
        draw_arc(idx_r, idx_l, "HIDDEN_LINES")
    else:
        draw_arc(idx_r, idx_l, "VISIBLE_EDGES")
        draw_arc(idx_l, idx_r, "HIDDEN_LINES")

    sph_c = iso_to_2d(cx, cy, h + r_sph, s)
    r_sph_iso_view = r_sph / ISO_SCALE
    scr.circle(sph_c, r_sph_iso_view, layer="VISIBLE_EDGES")
    scr.line(iso_to_2d(cx, cy, 0, s), sph_c, layer="AXIS_CENTER")

    draw_iso_axes(scr, iso_to_2d(0, 0, 0, s), 18.0)
    scr.text((0.0, -12.0), "Q8: Frustum of Cone (D50/D30, H=60) + Sphere (R=10) Iso View", height=3.0)
    scr.save(OUT_DIR / "Q8_Frustum_Cone_Sphere_Iso_View.scr")
    return {
        "file": "Unit5_Ch1_Isometric_Projections/Q8_Frustum_Cone_Sphere_Iso_View.scr",
        "logic": "Isometric View (scale 1:1). Bottom ellipse D50 at z=0, top ellipse D30 at z=60, sphere center at z=70 with apparent radius 12.25 mm.",
        "values": f"Scale = 1.0000, Base D = 50 mm, Top D = 30 mm, H = 60 mm, Sphere apparent R = {r_sph_iso_view:.2f} mm"
    }


def run_all() -> List[Dict[str, str]]:
    return [
        solve_q1_cone_iso_view_vertical(),
        solve_q2_cone_iso_proj_horiz(),
        solve_q3_pentagonal_pyramid_iso_view_vertical(),
        solve_q4_pentagonal_pyramid_iso_proj_horiz(),
        solve_q5_cylinder_iso_view_vertical(),
        solve_q6_cylinder_iso_proj_horiz(),
        solve_q7_frustum_square_pyramid_sphere(),
        solve_q8_frustum_cone_sphere(),
    ]


if __name__ == "__main__":
    for r in run_all():
        print(f"Generated {r['file']}: {r['values']}")
