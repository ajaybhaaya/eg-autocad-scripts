"""
Unit IV, Chapter II: Development of Surfaces (Questions 1 to 8)
First Angle Projection (FV + TV on left) + True Lateral Surface Development on right.
"""

import math
from pathlib import Path
from typing import List, Tuple, Dict
from eg_autocad_helper import (
    AutoCADScript, Point2D, regular_polygon, dist2d, fmt
)
from solve_unit4_ch1 import line_intersect_section_45

OUT_DIR = Path(__file__).parent / "Unit4_Ch2_Development_of_Surfaces"


def dev_square_pyramid(q_num: int, rotated_45: bool, angle_45: bool) -> Dict[str, str]:
    mode_str = "45 deg Section" if angle_45 else "Horizontal Section"
    ori_str = "equally inclined to VP" if rotated_45 else "edge parallel/perp to VP"
    scr = AutoCADScript(f"Unit IV Ch 2 Q{q_num}: Development of Square Pyramid ({ori_str}, {mode_str})")

    side = 30.0
    axis = 50.0
    cx, cy = 45.0, -45.0
    R = side / math.sqrt(2.0)
    L = math.hypot(R, axis)  # True slant edge length = 54.3139 mm

    if rotated_45:
        tv_base = [(cx + R, cy), (cx, cy + R), (cx - R, cy), (cx, cy - R)]
        ori_tag = "Equally_Inclined"
    else:
        h = side / 2.0
        tv_base = [(cx + h, cy - h), (cx + h, cy + h), (cx - h, cy + h), (cx - h, cy - h)]
        ori_tag = "Edge_Parallel"

    fv_base = [(p[0], 0.0) for p in tv_base]
    fv_apex = (cx, axis)
    y_mid = axis / 2.0

    # Compute cut parameter t along each slant edge (0=base, 1=apex)
    t_vals: List[float] = []
    cut_fv: List[Point2D] = []
    for i in range(4):
        if angle_45:
            t, p_int = line_intersect_section_45(fv_base[i], fv_apex, cx, y_mid)
        else:
            t = 0.5
            p_int = ((fv_base[i][0] + cx) * 0.5, y_mid)
        t_vals.append(t)
        cut_fv.append(p_int)

    # Development on the right, centered at dev_o = (165, 55)
    dev_o = (165.0, 55.0)
    # Chord angle for side 30 on radius L: 2 * asin(side / (2*L))
    chord_ang = 2.0 * math.degrees(math.asin(side / (2.0 * L)))
    start_ang = -90.0 - 2.0 * chord_ang
    dev_base: List[Point2D] = []
    dev_cut: List[Point2D] = []
    for i in range(5):
        ang = math.radians(start_ang + i * chord_ang)
        bx = dev_o[0] + L * math.cos(ang)
        by = dev_o[1] + L * math.sin(ang)
        dev_base.append((bx, by))
        t = t_vals[i % 4]
        r_cut = (1.0 - t) * L
        dev_cut.append((dev_o[0] + r_cut * math.cos(ang), dev_o[1] + r_cut * math.sin(ang)))

    scr.xy_line(10.0, 235.0, 0.0)

    # TV
    scr.polyline(tv_base, closed=True, layer="VISIBLE_EDGES")
    for p in tv_base:
        scr.line(p, (cx, cy), layer="VISIBLE_EDGES")

    # Projectors
    for i in range(4):
        scr.line(tv_base[i], fv_base[i], layer="PROJECTORS_CONSTR")

    # FV
    x_min_fv = min(p[0] for p in fv_base)
    x_max_fv = max(p[0] for p in fv_base)
    scr.line((x_min_fv, 0.0), (x_max_fv, 0.0), layer="VISIBLE_EDGES")
    for p in fv_base:
        scr.line(p, fv_apex, layer="VISIBLE_EDGES")
    scr.line((cx, 0.0), fv_apex, layer="AXIS_CENTER")

    if angle_45:
        scr.line((cx - 28.0, y_mid - 28.0), (cx + 28.0, y_mid + 28.0), layer="AXIS_CENTER")
    else:
        scr.line((x_min_fv - 10.0, y_mid), (x_max_fv + 10.0, y_mid), layer="AXIS_CENTER")

    # Development construction (full pyramid radial lines & arc)
    scr.arc_center(dev_o, dev_base[0], 4.0 * chord_ang, layer="PROJECTORS_CONSTR")
    for i in range(5):
        scr.line(dev_o, dev_cut[i], layer="PROJECTORS_CONSTR")
    # Retained lower frustum in VISIBLE_EDGES
    for i in range(4):
        scr.line(dev_base[i], dev_base[i + 1], layer="VISIBLE_EDGES")
        scr.line(dev_cut[i], dev_cut[i + 1], layer="VISIBLE_EDGES")
    for i in range(5):
        scr.line(dev_base[i], dev_cut[i], layer="VISIBLE_EDGES")

    scr.text((dev_o[0], dev_o[1] + 5.0), "O", height=3.0)
    for i in range(5):
        lbl = chr(65 + (i % 4))
        scr.text((dev_base[i][0], dev_base[i][1] - 4.0), lbl, height=2.5)
        scr.text((dev_cut[i][0], dev_cut[i][1] + 3.5), str((i % 4) + 1), height=2.5)

    sec_tag = "45_Section" if angle_45 else "Horiz_Section"
    fname = f"Q{q_num}_Dev_Square_Pyramid_{ori_tag}_{sec_tag}.scr"
    scr.text((115.0, -80.0), f"Q{q_num}: Dev. Square Pyramid ({ori_str}, {mode_str})", height=3.0)
    scr.save(OUT_DIR / fname)
    return {
        "file": f"Unit4_Ch2_Development_of_Surfaces/{fname}",
        "logic": f"Radial-line development of square pyramid ({ori_str}, {mode_str}). True slant edge L = sqrt(R^2 + H^2). Cut distances (1-t)*L stepped along each slant edge.",
        "values": f"Base edge = 30 mm, Axis = 50 mm, True slant edge L = {L:.2f} mm, Total sector angle = {4*chord_ang:.2f} deg"
    }


def dev_q5_cone() -> Dict[str, str]:
    scr = AutoCADScript("Unit IV Ch 2 Q5: Development of Cone (45 deg Section)")
    dia = 50.0
    r = dia / 2.0
    axis = 60.0
    L = math.hypot(r, axis)  # 65.00 mm
    theta_deg = (r / L) * 360.0  # 138.4615 deg
    cx, cy = 45.0, -45.0
    y_mid = axis / 2.0
    n_div = 24

    tv_pts = [(cx + r * math.cos(math.radians(i * 360.0 / n_div)), cy + r * math.sin(math.radians(i * 360.0 / n_div))) for i in range(n_div)]
    fv_pts = [(p[0], 0.0) for p in tv_pts]
    fv_apex = (cx, axis)

    t_vals: List[float] = []
    for i in range(n_div):
        t, _ = line_intersect_section_45(fv_pts[i], fv_apex, cx, y_mid)
        t_vals.append(t)

    dev_o = (170.0, 65.0)
    start_ang = -90.0 - theta_deg * 0.5
    dev_base: List[Point2D] = []
    dev_cut: List[Point2D] = []
    for i in range(n_div + 1):
        ang = math.radians(start_ang + i * (theta_deg / n_div))
        dev_base.append((dev_o[0] + L * math.cos(ang), dev_o[1] + L * math.sin(ang)))
        t = t_vals[i % n_div]
        rc = (1.0 - t) * L
        dev_cut.append((dev_o[0] + rc * math.cos(ang), dev_o[1] + rc * math.sin(ang)))

    scr.xy_line(10.0, 250.0, 0.0)

    # TV & FV
    scr.circle((cx, cy), r, layer="VISIBLE_EDGES")
    scr.line((cx - r, 0.0), (cx + r, 0.0), layer="VISIBLE_EDGES")
    scr.line((cx - r, 0.0), fv_apex, layer="VISIBLE_EDGES")
    scr.line((cx + r, 0.0), fv_apex, layer="VISIBLE_EDGES")
    scr.line((cx, 0.0), fv_apex, layer="AXIS_CENTER")
    scr.line((cx - 30.0, y_mid - 30.0), (cx + 30.0, y_mid + 30.0), layer="AXIS_CENTER")

    # Development
    scr.arc_center(dev_o, dev_base[0], theta_deg, layer="VISIBLE_EDGES")
    scr.line(dev_o, dev_cut[0], layer="PROJECTORS_CONSTR")
    scr.line(dev_o, dev_cut[-1], layer="PROJECTORS_CONSTR")
    scr.line(dev_base[0], dev_cut[0], layer="VISIBLE_EDGES")
    scr.line(dev_base[-1], dev_cut[-1], layer="VISIBLE_EDGES")
    scr.polyline(dev_cut, closed=False, layer="VISIBLE_EDGES")
    for i in range(0, n_div + 1, 2):
        scr.line(dev_base[i], dev_cut[i], layer="PROJECTORS_CONSTR")

    scr.text((dev_o[0], dev_o[1] + 5.0), "O", height=3.0)
    scr.text((dev_o[0], dev_o[1] - L - 6.0), f"Sector Angle = {theta_deg:.2f} deg", height=2.8)
    scr.text((120.0, -80.0), "Q5: Development of Cone (Dia 50, Axis 60, 45 deg Section)", height=3.0)
    scr.save(OUT_DIR / "Q5_Dev_Cone_45_Section.scr")
    return {
        "file": "Unit4_Ch2_Development_of_Surfaces/Q5_Dev_Cone_45_Section.scr",
        "logic": "Radial-line sector development of cone. Sector angle theta = (R/L)*360. Cut curve plotted using (1-t)*L along 24 generators.",
        "values": f"R = 25 mm, H = 60 mm, Slant L = {L:.2f} mm, Sector angle theta = {theta_deg:.2f} deg"
    }


def dev_q6_q7_hex_prism(q_num: int, edge_parallel: bool) -> Dict[str, str]:
    desc = "one edge parallel to VP" if edge_parallel else "one edge perpendicular to VP"
    scr = AutoCADScript(f"Unit IV Ch 2 Q{q_num}: Development of Hexagonal Prism ({desc})")
    side = 30.0
    axis = 60.0
    cx, cy = 45.0, -50.0
    y_mid = axis / 2.0

    start_ang = 0.0 if edge_parallel else 30.0
    tv_pts = regular_polygon(6, side, (cx, cy), start_angle_deg=start_ang)
    fv_bot = [(p[0], 0.0) for p in tv_pts]
    fv_top = [(p[0], axis) for p in tv_pts]

    cut_h: List[float] = []
    for i in range(6):
        _, p_int = line_intersect_section_45(fv_bot[i], fv_top[i], cx, y_mid)
        cut_h.append(p_int[1])

    # Parallel-line development starting at x0 = 100, y = 0
    x0 = 100.0
    dev_bot = [(x0 + i * side, 0.0) for i in range(7)]
    dev_top = [(x0 + i * side, axis) for i in range(7)]
    dev_cut = [(x0 + i * side, cut_h[i % 6]) for i in range(7)]

    scr.xy_line(10.0, x0 + 6 * side + 20.0, 0.0)

    # TV & FV
    scr.polyline(tv_pts, closed=True, layer="VISIBLE_EDGES")
    x_min_fv = min(p[0] for p in fv_bot)
    x_max_fv = max(p[0] for p in fv_bot)
    scr.polyline([(x_min_fv, 0.0), (x_max_fv, 0.0), (x_max_fv, axis), (x_min_fv, axis)], closed=True, layer="VISIBLE_EDGES")
    for p in fv_bot:
        scr.line(p, (p[0], axis), layer="VISIBLE_EDGES")
    scr.line((cx, 0.0), (cx, axis), layer="AXIS_CENTER")
    scr.line((cx - 35.0, y_mid - 35.0), (cx + 35.0, y_mid + 35.0), layer="AXIS_CENTER")

    # Development
    scr.polyline([dev_bot[0], dev_top[0], dev_top[-1], dev_bot[-1]], closed=True, layer="PROJECTORS_CONSTR")
    scr.line(dev_bot[0], dev_bot[-1], layer="VISIBLE_EDGES")
    scr.polyline(dev_cut, closed=False, layer="VISIBLE_EDGES")
    for i in range(7):
        scr.line(dev_bot[i], dev_cut[i], layer="VISIBLE_EDGES")
        scr.text((dev_bot[i][0], -4.0), chr(65 + (i % 6)), height=2.5)
        scr.text((dev_cut[i][0], dev_cut[i][1] + 3.5), str((i % 6) + 1), height=2.5)

    fname = "Q6_Dev_Hex_Prism_Parallel_45.scr" if edge_parallel else "Q7_Dev_Hex_Prism_Perp_45.scr"
    scr.text((135.0, -90.0), f"Q{q_num}: Dev. Hexagonal Prism ({desc}, 45 deg Section)", height=3.0)
    scr.save(OUT_DIR / fname)
    return {
        "file": f"Unit4_Ch2_Development_of_Surfaces/{fname}",
        "logic": f"Parallel-line development of hexagonal prism ({desc}). 6 panels of width 30 mm (total 180 mm), cut heights transferred horizontally from FV.",
        "values": f"Stretch-out = 180.00 mm, Height = 60.00 mm, Cut heights = {[round(h, 2) for h in cut_h]}"
    }


def dev_q8_cylinder() -> Dict[str, str]:
    scr = AutoCADScript("Unit IV Ch 2 Q8: Development of Cylinder (45 deg Section)")
    dia = 50.0
    r = dia / 2.0
    axis = 60.0
    circ = math.pi * dia  # 157.0796 mm
    cx, cy = 45.0, -45.0
    y_mid = axis / 2.0
    n_div = 24

    x0 = 95.0
    dev_cut: List[Point2D] = []
    for i in range(n_div + 1):
        ang = math.radians(i * 360.0 / n_div)
        h = y_mid + r * math.cos(ang)
        dev_cut.append((x0 + i * (circ / n_div), h))

    scr.xy_line(10.0, x0 + circ + 20.0, 0.0)

    # TV & FV
    scr.circle((cx, cy), r, layer="VISIBLE_EDGES")
    scr.polyline([(cx - r, 0.0), (cx + r, 0.0), (cx + r, axis), (cx - r, axis)], closed=True, layer="VISIBLE_EDGES")
    scr.line((cx, 0.0), (cx, axis), layer="AXIS_CENTER")
    scr.line((cx - 32.0, y_mid - 32.0), (cx + 32.0, y_mid + 32.0), layer="AXIS_CENTER")

    # Development
    scr.polyline([(x0, 0.0), (x0, axis), (x0 + circ, axis), (x0 + circ, 0.0)], closed=True, layer="PROJECTORS_CONSTR")
    scr.line((x0, 0.0), (x0 + circ, 0.0), layer="VISIBLE_EDGES")
    scr.line((x0, 0.0), dev_cut[0], layer="VISIBLE_EDGES")
    scr.line((x0 + circ, 0.0), dev_cut[-1], layer="VISIBLE_EDGES")
    scr.polyline(dev_cut, closed=False, layer="VISIBLE_EDGES")

    scr.text((120.0, -80.0), "Q8: Development of Cylinder (Dia 50, Axis 60, 45 deg Section)", height=3.0)
    scr.save(OUT_DIR / "Q8_Dev_Cylinder_45_Section.scr")
    return {
        "file": "Unit4_Ch2_Development_of_Surfaces/Q8_Dev_Cylinder_45_Section.scr",
        "logic": "Parallel-line development of cylinder. Stretch-out length = pi*D = 157.08 mm divided into 24 strips, cut curve is a full-period sinusoid.",
        "values": f"Stretch-out = {circ:.2f} mm, Min cut height = 5.00 mm, Max cut height = 55.00 mm"
    }


def run_all() -> List[Dict[str, str]]:
    return [
        dev_square_pyramid(1, rotated_45=True, angle_45=False),
        dev_square_pyramid(2, rotated_45=False, angle_45=False),
        dev_square_pyramid(3, rotated_45=True, angle_45=True),
        dev_square_pyramid(4, rotated_45=False, angle_45=True),
        dev_q5_cone(),
        dev_q6_q7_hex_prism(6, edge_parallel=True),
        dev_q6_q7_hex_prism(7, edge_parallel=False),
        dev_q8_cylinder(),
    ]


if __name__ == "__main__":
    for r in run_all():
        print(f"Generated {r['file']}: {r['values']}")
