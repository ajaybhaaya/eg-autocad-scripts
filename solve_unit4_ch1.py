"""
Unit IV, Chapter I: Sections of Solids (Questions 1 to 8)
First Angle Projection: FV above XY, TV below XY.
Includes Sectional Top View (hatched) and True Shape of Section on auxiliary X1Y1.
"""

import math
from pathlib import Path
from typing import List, Tuple, Dict
from eg_autocad_helper import (
    AutoCADScript, Point2D, rot2d, regular_polygon, dist2d, fmt
)

OUT_DIR = Path(__file__).parent / "Unit4_Ch1_Sections_of_Solids"


def line_intersect_section_45(p1: Point2D, p2: Point2D, cx: float, y_mid: float) -> Tuple[float, Point2D]:
    """
    Intersect segment p1->p2 with 45-deg section plane: y - y_mid = (x - cx), i.e., x - y = cx - y_mid.
    Returns (t, intersection_point).
    """
    dx = p2[0] - p1[0]
    dy = p2[1] - p1[1]
    denom = dx - dy
    if abs(denom) < 1e-9:
        return (0.0, p1)
    t = ((cx - y_mid) - (p1[0] - p1[1])) / denom
    return (t, (p1[0] + t * dx, p1[1] + t * dy))


def project_true_shape(
    cut_fv: List[Point2D],
    cut_tv: List[Point2D],
    cx: float,
    y_mid: float,
    offset_dist: float = 40.0,
) -> Tuple[List[Point2D], Point2D, Point2D]:
    """
    Project cut points from FV perpendicular to the 45-deg section plane onto an auxiliary X1Y1 line
    offset by `offset_dist` up-left, using TV y-distances (measured from y_ref = 0 or cy) for width.
    """
    # Normal pointing up-left from 45-deg line (direction (1,1)/sqrt2): n = (-1/sqrt2, 1/sqrt2)
    s2 = math.sqrt(2.0)
    nx, ny = -1.0 / s2, 1.0 / s2
    # Reference X1Y1 line passing through (cx + nx*offset_dist, y_mid + ny*offset_dist)
    # Wait: to avoid negative TV y flipping, let's measure distance from XY (which is -p_tv[1]) along +n!
    x1y1_p1 = (cx - 35.0 / s2 + nx * offset_dist, y_mid - 35.0 / s2 + ny * offset_dist)
    x1y1_p2 = (cx + 35.0 / s2 + nx * offset_dist, y_mid + 35.0 / s2 + ny * offset_dist)

    ts_pts: List[Point2D] = []
    for p_fv, p_tv in zip(cut_fv, cut_tv):
        dist_from_xy = -p_tv[1]  # positive distance below XY
        ts_pts.append((p_fv[0] + nx * (offset_dist + dist_from_xy * 0.5),
                       p_fv[1] + ny * (offset_dist + dist_from_xy * 0.5)))
        # Wait: exact true shape uses exact dist_from_xy (1:1)! Let's use exact dist_from_xy!
    # Recompute with exact 1:1 dist_from_xy (relative to min_dist so it sits neatly near X1Y1)
    min_d = min(-p[1] for p in cut_tv) - 5.0
    ts_pts = []
    for p_fv, p_tv in zip(cut_fv, cut_tv):
        d = (-p_tv[1]) - min_d
        ts_pts.append((p_fv[0] + nx * (offset_dist + d), p_fv[1] + ny * (offset_dist + d)))
    return ts_pts, x1y1_p1, x1y1_p2


def draw_cutting_plane(scr: AutoCADScript, p1: Point2D, p2: Point2D) -> None:
    """Draw cutting plane trace with thick ends and arrows."""
    scr.line(p1, p2, layer="AXIS_CENTER")
    scr.text((p1[0] - 4.0, p1[1] - 3.0), "V", height=3.0)
    scr.text((p2[0] + 4.0, p2[1] + 3.0), "T", height=3.0)


def solve_q1_q2_square_pyramid_horiz(q_num: int, rotated_45: bool) -> Dict[str, str]:
    title = f"Unit IV Ch 1 Q{q_num}: Square Pyramid Horizontal Section"
    scr = AutoCADScript(title)
    side = 30.0
    axis = 50.0
    cx, cy = 60.0, -45.0

    if rotated_45:
        R = side / math.sqrt(2.0)
        tv_base = [(cx + R, cy), (cx, cy + R), (cx - R, cy), (cx, cy - R)]
        fname = "Q1_Square_Pyramid_Equally_Inclined_Horiz_Section.scr"
        desc = "all faces equally inclined to VP"
    else:
        h = side / 2.0
        tv_base = [(cx + h, cy - h), (cx + h, cy + h), (cx - h, cy + h), (cx - h, cy - h)]
        fname = "Q2_Square_Pyramid_Edge_Parallel_Horiz_Section.scr"
        desc = "one edge parallel/perp to VP"

    fv_base = [(p[0], 0.0) for p in tv_base]
    fv_apex = (cx, axis)

    # Section plane parallel to HP at y = 25.0
    y_sec = axis / 2.0
    cut_fv = [((p[0] + cx) * 0.5, y_sec) for p in fv_base]
    cut_tv = [((p[0] + cx) * 0.5, (p[1] + cy) * 0.5) for p in tv_base]

    scr.xy_line(10.0, 120.0, 0.0)

    # TV
    scr.polyline(tv_base, closed=True, layer="VISIBLE_EDGES")
    for p in tv_base:
        scr.line(p, (cx, cy), layer="VISIBLE_EDGES")
    scr.polyline(cut_tv, closed=True, layer="VISIBLE_EDGES")
    scr.hatch_polygon(cut_tv, spacing=2.5, angle_deg=45.0, layer="PROJECTORS_CONSTR")

    # Projectors
    for i in range(4):
        scr.line(tv_base[i], fv_base[i], layer="PROJECTORS_CONSTR")
        scr.line(cut_fv[i], cut_tv[i], layer="PROJECTORS_CONSTR")

    # FV
    x_min_fv = min(p[0] for p in fv_base)
    x_max_fv = max(p[0] for p in fv_base)
    scr.line((x_min_fv, 0.0), (x_max_fv, 0.0), layer="VISIBLE_EDGES")
    for p in fv_base:
        scr.line(p, fv_apex, layer="VISIBLE_EDGES")
    scr.line((cx, 0.0), fv_apex, layer="AXIS_CENTER")
    draw_cutting_plane(scr, (x_min_fv - 10.0, y_sec), (x_max_fv + 10.0, y_sec))

    for i, p in enumerate(tv_base):
        scr.text((p[0] + 3.0, p[1] - 3.0), chr(97 + i), height=2.5)
        scr.text((cut_tv[i][0] + 2.5, cut_tv[i][1] + 2.5), str(i + 1), height=2.2)

    scr.text((cx, -80.0), f"Q{q_num}: Square Pyramid (Base 30, Axis 50, {desc}) - Horiz Section at 25mm", height=3.0)
    scr.save(OUT_DIR / fname)
    return {
        "file": f"Unit4_Ch1_Sections_of_Solids/{fname}",
        "logic": f"Square pyramid ({desc}) cut by horizontal section plane at y = 25 mm. Sectional TV is a concentric square of half size.",
        "values": f"Base edge = 30 mm, Axis = 50 mm, Cut height = 25 mm, Section square side = 15.00 mm"
    }


def solve_q3_q4_square_pyramid_45(q_num: int, rotated_45: bool) -> Dict[str, str]:
    title = f"Unit IV Ch 1 Q{q_num}: Square Pyramid 45-deg Section"
    scr = AutoCADScript(title)
    side = 30.0
    axis = 50.0
    cx, cy = 80.0, -45.0
    y_mid = axis / 2.0

    if rotated_45:
        R = side / math.sqrt(2.0)
        tv_base = [(cx + R, cy), (cx, cy + R), (cx - R, cy), (cx, cy - R)]
        fname = "Q3_Square_Pyramid_Equally_Inclined_45_Section.scr"
        desc = "all faces equally inclined to VP"
    else:
        h = side / 2.0
        tv_base = [(cx + h, cy - h), (cx + h, cy + h), (cx - h, cy + h), (cx - h, cy - h)]
        fname = "Q4_Square_Pyramid_Edge_Parallel_45_Section.scr"
        desc = "one edge parallel/perp to VP"

    fv_base = [(p[0], 0.0) for p in tv_base]
    fv_apex = (cx, axis)

    cut_fv: List[Point2D] = []
    cut_tv: List[Point2D] = []
    for i in range(4):
        t, p_int = line_intersect_section_45(fv_base[i], fv_apex, cx, y_mid)
        cut_fv.append(p_int)
        # Interpolate along slant edge in TV
        cut_tv.append((tv_base[i][0] + t * (cx - tv_base[i][0]),
                       tv_base[i][1] + t * (cy - tv_base[i][1])))

    ts_pts, x1y1_a, x1y1_b = project_true_shape(cut_fv, cut_tv, cx, y_mid, offset_dist=42.0)

    scr.xy_line(10.0, 150.0, 0.0)

    # TV + Sectional TV
    scr.polyline(tv_base, closed=True, layer="VISIBLE_EDGES")
    for p in tv_base:
        scr.line(p, (cx, cy), layer="VISIBLE_EDGES")
    scr.polyline(cut_tv, closed=True, layer="VISIBLE_EDGES")
    scr.hatch_polygon(cut_tv, spacing=2.5, angle_deg=45.0, layer="PROJECTORS_CONSTR")

    # Projectors
    for i in range(4):
        scr.line(tv_base[i], fv_base[i], layer="PROJECTORS_CONSTR")
        scr.line(cut_fv[i], cut_tv[i], layer="PROJECTORS_CONSTR")
        scr.line(cut_fv[i], ts_pts[i], layer="PROJECTORS_CONSTR")

    # FV
    x_min_fv = min(p[0] for p in fv_base)
    x_max_fv = max(p[0] for p in fv_base)
    scr.line((x_min_fv, 0.0), (x_max_fv, 0.0), layer="VISIBLE_EDGES")
    for p in fv_base:
        scr.line(p, fv_apex, layer="VISIBLE_EDGES")
    scr.line((cx, 0.0), fv_apex, layer="AXIS_CENTER")
    draw_cutting_plane(scr, (cx - 28.0, y_mid - 28.0), (cx + 28.0, y_mid + 28.0))

    # True Shape + X1Y1
    scr.line(x1y1_a, x1y1_b, layer="XY_LINE")
    scr.text((x1y1_a[0] - 4.0, x1y1_a[1] - 3.0), "X1", height=3.0)
    scr.text((x1y1_b[0] + 4.0, x1y1_b[1] + 3.0), "Y1", height=3.0)
    scr.polyline(ts_pts, closed=True, layer="VISIBLE_EDGES")
    scr.hatch_polygon(ts_pts, spacing=2.5, angle_deg=45.0, layer="PROJECTORS_CONSTR")
    scr.text((sum(p[0] for p in ts_pts) / 4.0, max(p[1] for p in ts_pts) + 7.0), "TRUE SHAPE", height=2.8)

    scr.text((cx, -85.0), f"Q{q_num}: Square Pyramid ({desc}) - 45 deg Section & True Shape", height=3.0)
    scr.save(OUT_DIR / fname)
    return {
        "file": f"Unit4_Ch1_Sections_of_Solids/{fname}",
        "logic": f"Square pyramid ({desc}) cut by 45-deg plane bisecting axis. Intersections projected to TV and perpendicularly to auxiliary X1Y1 for True Shape.",
        "values": f"Base edge = 30 mm, Axis = 50 mm, Section plane = 45 deg at y = 25 mm"
    }


def solve_q5_cone_45() -> Dict[str, str]:
    """Q5: Cone dia 50mm, axis 60mm, section plane 45 deg to HP bisecting axis."""
    scr = AutoCADScript("Unit IV Ch 1 Q5: Cone 45-deg Section")
    dia = 50.0
    r = dia / 2.0
    axis = 60.0
    cx, cy = 85.0, -45.0
    y_mid = axis / 2.0
    n_div = 24

    tv_pts = [(cx + r * math.cos(math.radians(i * 360.0 / n_div)), cy + r * math.sin(math.radians(i * 360.0 / n_div))) for i in range(n_div)]
    fv_pts = [(p[0], 0.0) for p in tv_pts]
    fv_apex = (cx, axis)

    cut_fv: List[Point2D] = []
    cut_tv: List[Point2D] = []
    for i in range(n_div):
        t, p_int = line_intersect_section_45(fv_pts[i], fv_apex, cx, y_mid)
        cut_fv.append(p_int)
        # Note: for i=6,18 (cos=0), t is still exact because p_int[1] = y_mid = 30 => t = 0.5!
        cut_tv.append((tv_pts[i][0] + t * (cx - tv_pts[i][0]),
                       tv_pts[i][1] + t * (cy - tv_pts[i][1])))

    ts_pts, x1y1_a, x1y1_b = project_true_shape(cut_fv, cut_tv, cx, y_mid, offset_dist=45.0)

    scr.xy_line(10.0, 155.0, 0.0)

    # TV
    scr.circle((cx, cy), r, layer="VISIBLE_EDGES")
    scr.line((cx - r - 4, cy), (cx + r + 4, cy), layer="AXIS_CENTER")
    scr.line((cx, cy - r - 4), (cx, cy + r + 4), layer="AXIS_CENTER")
    scr.polyline(cut_tv, closed=True, layer="VISIBLE_EDGES")
    scr.hatch_polygon(cut_tv, spacing=2.5, angle_deg=45.0, layer="PROJECTORS_CONSTR")

    # Projectors (every 2nd)
    for i in range(0, n_div, 2):
        scr.line(tv_pts[i], fv_pts[i], layer="PROJECTORS_CONSTR")
        scr.line(cut_fv[i], cut_tv[i], layer="PROJECTORS_CONSTR")
        scr.line(cut_fv[i], ts_pts[i], layer="PROJECTORS_CONSTR")

    # FV
    scr.line((cx - r, 0.0), (cx + r, 0.0), layer="VISIBLE_EDGES")
    scr.line((cx - r, 0.0), fv_apex, layer="VISIBLE_EDGES")
    scr.line((cx + r, 0.0), fv_apex, layer="VISIBLE_EDGES")
    scr.line((cx, 0.0), fv_apex, layer="AXIS_CENTER")
    draw_cutting_plane(scr, (cx - 30.0, y_mid - 30.0), (cx + 30.0, y_mid + 30.0))

    # True Shape
    scr.line(x1y1_a, x1y1_b, layer="XY_LINE")
    scr.text((x1y1_a[0] - 4.0, x1y1_a[1] - 3.0), "X1", height=3.0)
    scr.text((x1y1_b[0] + 4.0, x1y1_b[1] + 3.0), "Y1", height=3.0)
    scr.polyline(ts_pts, closed=True, layer="VISIBLE_EDGES")
    scr.hatch_polygon(ts_pts, spacing=2.5, angle_deg=45.0, layer="PROJECTORS_CONSTR")
    scr.text((sum(p[0] for p in ts_pts) / n_div, max(p[1] for p in ts_pts) + 7.0), "TRUE SHAPE (ELLIPSE)", height=2.8)

    maj_len = dist2d(cut_fv[0], cut_fv[12])
    scr.text((cx, -85.0), "Q5: Cone (Dia 50, Axis 60) - 45 deg Section & True Shape", height=3.0)
    scr.save(OUT_DIR / "Q5_Cone_45_Section.scr")
    return {
        "file": "Unit4_Ch1_Sections_of_Solids/Q5_Cone_45_Section.scr",
        "logic": "Cone divided into 24 generators; each generator intersected with 45-deg section plane at y = 30 mm, projected to TV and X1Y1 for True Shape ellipse.",
        "values": f"Base dia = 50 mm, Axis = 60 mm, True shape major axis = {maj_len:.2f} mm"
    }


def solve_q6_q7_hex_prism(q_num: int, edge_parallel: bool) -> Dict[str, str]:
    title = f"Unit IV Ch 1 Q{q_num}: Hexagonal Prism 45-deg Section"
    scr = AutoCADScript(title)
    side = 30.0
    axis = 60.0
    cx, cy = 90.0, -50.0
    y_mid = axis / 2.0

    start_ang = 0.0 if edge_parallel else 30.0
    tv_pts = regular_polygon(6, side, (cx, cy), start_angle_deg=start_ang)
    fv_bot = [(p[0], 0.0) for p in tv_pts]
    fv_top = [(p[0], axis) for p in tv_pts]

    cut_fv: List[Point2D] = []
    cut_tv: List[Point2D] = list(tv_pts)
    for i in range(6):
        _, p_int = line_intersect_section_45(fv_bot[i], fv_top[i], cx, y_mid)
        cut_fv.append(p_int)

    ts_pts, x1y1_a, x1y1_b = project_true_shape(cut_fv, cut_tv, cx, y_mid, offset_dist=48.0)

    scr.xy_line(10.0, 165.0, 0.0)

    # Sectional TV (full hexagon hatched)
    scr.polyline(tv_pts, closed=True, layer="VISIBLE_EDGES")
    scr.hatch_polygon(tv_pts, spacing=3.0, angle_deg=45.0, layer="PROJECTORS_CONSTR")

    # Projectors
    for i in range(6):
        scr.line(tv_pts[i], fv_top[i], layer="PROJECTORS_CONSTR")
        scr.line(cut_fv[i], ts_pts[i], layer="PROJECTORS_CONSTR")

    # FV
    x_min_fv = min(p[0] for p in fv_bot)
    x_max_fv = max(p[0] for p in fv_bot)
    scr.polyline([(x_min_fv, 0.0), (x_max_fv, 0.0), (x_max_fv, axis), (x_min_fv, axis)], closed=True, layer="VISIBLE_EDGES")
    for p in fv_bot:
        scr.line(p, (p[0], axis), layer="VISIBLE_EDGES")
    scr.line((cx, 0.0), (cx, axis), layer="AXIS_CENTER")
    draw_cutting_plane(scr, (cx - 35.0, y_mid - 35.0), (cx + 35.0, y_mid + 35.0))

    # True Shape
    scr.line(x1y1_a, x1y1_b, layer="XY_LINE")
    scr.text((x1y1_a[0] - 4.0, x1y1_a[1] - 3.0), "X1", height=3.0)
    scr.text((x1y1_b[0] + 4.0, x1y1_b[1] + 3.0), "Y1", height=3.0)
    scr.polyline(ts_pts, closed=True, layer="VISIBLE_EDGES")
    scr.hatch_polygon(ts_pts, spacing=3.0, angle_deg=45.0, layer="PROJECTORS_CONSTR")
    scr.text((sum(p[0] for p in ts_pts) / 6.0, max(p[1] for p in ts_pts) + 7.0), "TRUE SHAPE", height=2.8)

    fname = "Q6_Hexagonal_Prism_Parallel_45_Section.scr" if edge_parallel else "Q7_Hexagonal_Prism_Perp_45_Section.scr"
    desc = "one edge parallel to VP" if edge_parallel else "one edge perpendicular to VP"
    scr.text((cx, -95.0), f"Q{q_num}: Hexagonal Prism (Base 30, Axis 60, {desc}) - 45 deg Section", height=3.0)
    scr.save(OUT_DIR / fname)
    return {
        "file": f"Unit4_Ch1_Sections_of_Solids/{fname}",
        "logic": f"Hexagonal prism ({desc}) cut by 45-deg plane bisecting 60mm axis. Sectional TV is the full hexagon; True Shape projected onto X1Y1.",
        "values": f"Base edge = 30 mm, Axis = 60 mm, Cut height = 30 mm at axis"
    }


def solve_q8_cylinder_45() -> Dict[str, str]:
    """Q8: Cylinder base dia 50mm, axis 60mm, section plane 45 deg to HP bisecting axis."""
    scr = AutoCADScript("Unit IV Ch 1 Q8: Cylinder 45-deg Section")
    dia = 50.0
    r = dia / 2.0
    axis = 60.0
    cx, cy = 85.0, -45.0
    y_mid = axis / 2.0
    n_div = 24

    tv_pts = [(cx + r * math.cos(math.radians(i * 360.0 / n_div)), cy + r * math.sin(math.radians(i * 360.0 / n_div))) for i in range(n_div)]
    fv_bot = [(p[0], 0.0) for p in tv_pts]
    fv_top = [(p[0], axis) for p in tv_pts]

    cut_fv = [line_intersect_section_45(fv_bot[i], fv_top[i], cx, y_mid)[1] for i in range(n_div)]
    ts_pts, x1y1_a, x1y1_b = project_true_shape(cut_fv, tv_pts, cx, y_mid, offset_dist=45.0)

    scr.xy_line(10.0, 155.0, 0.0)

    # Sectional TV
    scr.circle((cx, cy), r, layer="VISIBLE_EDGES")
    scr.hatch_polygon(tv_pts, spacing=2.5, angle_deg=45.0, layer="PROJECTORS_CONSTR")
    scr.line((cx - r - 4, cy), (cx + r + 4, cy), layer="AXIS_CENTER")
    scr.line((cx, cy - r - 4), (cx, cy + r + 4), layer="AXIS_CENTER")

    for i in range(0, n_div, 2):
        scr.line(tv_pts[i], fv_top[i], layer="PROJECTORS_CONSTR")
        scr.line(cut_fv[i], ts_pts[i], layer="PROJECTORS_CONSTR")

    # FV
    scr.polyline([(cx - r, 0.0), (cx + r, 0.0), (cx + r, axis), (cx - r, axis)], closed=True, layer="VISIBLE_EDGES")
    scr.line((cx, 0.0), (cx, axis), layer="AXIS_CENTER")
    draw_cutting_plane(scr, (cx - 32.0, y_mid - 32.0), (cx + 32.0, y_mid + 32.0))

    # True Shape
    scr.line(x1y1_a, x1y1_b, layer="XY_LINE")
    scr.text((x1y1_a[0] - 4.0, x1y1_a[1] - 3.0), "X1", height=3.0)
    scr.text((x1y1_b[0] + 4.0, x1y1_b[1] + 3.0), "Y1", height=3.0)
    scr.polyline(ts_pts, closed=True, layer="VISIBLE_EDGES")
    scr.hatch_polygon(ts_pts, spacing=2.5, angle_deg=45.0, layer="PROJECTORS_CONSTR")
    scr.text((sum(p[0] for p in ts_pts) / n_div, max(p[1] for p in ts_pts) + 7.0), "TRUE SHAPE (ELLIPSE)", height=2.8)

    scr.text((cx, -85.0), "Q8: Cylinder (Dia 50, Axis 60) - 45 deg Section & True Shape", height=3.0)
    scr.save(OUT_DIR / "Q8_Cylinder_45_Section.scr")
    return {
        "file": "Unit4_Ch1_Sections_of_Solids/Q8_Cylinder_45_Section.scr",
        "logic": "Cylinder cut by 45-deg plane bisecting 60mm axis. Sectional TV is a 50mm circle; True Shape is an ellipse.",
        "values": f"Diameter = 50 mm, Axis = 60 mm, True shape major axis = {dia / math.cos(math.radians(45)):.2f} mm, minor axis = 50.00 mm"
    }


def run_all() -> List[Dict[str, str]]:
    return [
        solve_q1_q2_square_pyramid_horiz(1, rotated_45=True),
        solve_q1_q2_square_pyramid_horiz(2, rotated_45=False),
        solve_q3_q4_square_pyramid_45(3, rotated_45=True),
        solve_q3_q4_square_pyramid_45(4, rotated_45=False),
        solve_q5_cone_45(),
        solve_q6_q7_hex_prism(6, edge_parallel=True),
        solve_q6_q7_hex_prism(7, edge_parallel=False),
        solve_q8_cylinder_45(),
    ]


if __name__ == "__main__":
    for r in run_all():
        print(f"Generated {r['file']}: {r['values']}")
