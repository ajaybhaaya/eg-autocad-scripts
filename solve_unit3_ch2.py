"""
Unit III, Chapter II: Projections of Solids (Questions 1 to 7)
First Angle Projection: Front View (FV) above XY (y >= 0), Top View (TV) below XY (y <= 0).
"""

import math
from pathlib import Path
from typing import List, Tuple, Dict
from eg_autocad_helper import (
    AutoCADScript, Point2D, Point3D, rot2d, regular_polygon, dist2d, fmt
)

OUT_DIR = Path(__file__).parent / "Unit3_Ch2_Projections_of_Solids"


def draw_poly_edges_with_visibility(
    scr: AutoCADScript,
    pts_2d: List[Point2D],
    depths: List[float],
    edges: List[Tuple[int, int]],
    closed_faces: List[List[int]],
    view_dir: Tuple[float, float, float] = (0, 0, 1),
) -> None:
    """
    Determine edge visibility for a convex polyhedron given 3D vertices or
    2D projections + depth (higher depth = closer to viewer).
    For a convex solid, an edge is visible if at least one of its two adjacent faces
    is front-facing (signed area > 0 in 2D projection when faces are CCW outward).
    """
    # Compute which faces are front-facing using 2D signed area (assuming CCW outward from solid)
    # To be independent of winding, we can check centroid depth or just use 3D normals if 3D coords are available.
    pass


def solve_q1_pentagonal_prism() -> Dict[str, str]:
    """
    Q1: Pentagonal prism, base 25mm side, axis 50mm long, resting on one rectangular face on HP,
    axis inclined at 45 deg to VP.
    """
    scr = AutoCADScript("Unit III Ch 2 Q1: Pentagonal Prism")
    side = 25.0
    axis = 50.0
    # Stage 1: Axis perp to VP, resting on rectangular face on HP.
    # Base pentagon in FV (above XY): bottom edge horizontal on XY (y=0).
    # Circumradius R = side / (2*sin(36))
    R = side / (2.0 * math.sin(math.radians(36.0)))
    apothem = R * math.cos(math.radians(36.0))
    cx1 = 45.0
    cy1 = apothem
    # Angles: bottom edge is at -90-36 = -126 and -90+36 = -54 deg
    base_angles = [-126.0, -54.0, 18.0, 90.0, 162.0]
    fv1_pts = [(cx1 + R * math.cos(math.radians(a)), cy1 + R * math.sin(math.radians(a))) for a in base_angles]
    # Shift slightly so min y is exact 0.0
    min_y = min(p[1] for p in fv1_pts)
    fv1_pts = [(p[0], p[1] - min_y) for p in fv1_pts]
    fv1_center = (cx1, cy1 - min_y)

    # Stage 1 TV: below XY. Back base at y = -15, Front base at y = -15 - 50 = -65
    y_back = -15.0
    y_front = y_back - axis
    tv1_back = [(p[0], y_back) for p in fv1_pts]
    tv1_front = [(p[0], y_front) for p in fv1_pts]

    # Stage 2 TV: Rotate Stage 1 TV by -45 deg (axis inclined at 45 deg to VP)
    # Pivot around a convenient point shifted right
    pivot = (cx1, y_back)
    shift_x = 115.0
    def xform_tv2(p: Point2D) -> Point2D:
        rp = rot2d(p, -45.0, pivot)
        return (rp[0] + shift_x, rp[1] - 10.0)

    tv2_back = [xform_tv2(p) for p in tv1_back]
    tv2_front = [xform_tv2(p) for p in tv1_front]
    tv2_c_back = xform_tv2((cx1, y_back))
    tv2_c_front = xform_tv2((cx1, y_front))

    # Stage 2 FV: x from tv2, y from fv1
    fv2_back = [(tv2_back[i][0], fv1_pts[i][1]) for i in range(5)]
    fv2_front = [(tv2_front[i][0], fv1_pts[i][1]) for i in range(5)]
    fv2_c_back = (tv2_c_back[0], fv1_center[1])
    fv2_c_front = (tv2_c_front[0], fv1_center[1])

    # XY line
    x_max = max(p[0] for p in tv2_back + tv2_front) + 25.0
    scr.xy_line(5.0, x_max, 0.0)

    # Draw Stage 1 FV
    scr.polyline(fv1_pts, closed=True, layer="VISIBLE_EDGES")
    for i, p in enumerate(fv1_pts):
        lbl = f"{chr(97+i)}'({i+1}')"
        off_y = -4.0 if i in (0, 1) else 4.0
        off_x = -5.0 if i == 4 else (5.0 if i == 2 else 0.0)
        scr.text((p[0] + off_x, p[1] + off_y), lbl, height=2.5)
    scr.text((fv1_center[0], fv1_center[1]), "o'", height=2.5)

    # Projectors Stage 1
    for i in range(5):
        scr.line(fv1_pts[i], tv1_front[i], layer="PROJECTORS_CONSTR")

    # Draw Stage 1 TV
    # Visible top edges: outer boundary (indices 4 to 2) and top ridge (index 3)
    # Bottom edges (0 and 1) are on HP, hidden behind top faces!
    scr.polyline([tv1_back[4], tv1_front[4], tv1_front[2], tv1_back[2]], closed=True, layer="VISIBLE_EDGES")
    scr.line(tv1_back[3], tv1_front[3], layer="VISIBLE_EDGES")
    scr.line(tv1_back[0], tv1_front[0], layer="HIDDEN_LINES")
    scr.line(tv1_back[1], tv1_front[1], layer="HIDDEN_LINES")
    scr.line((cx1, y_back), (cx1, y_front), layer="AXIS_CENTER")

    # Draw Stage 2 TV
    # Same visibility as Stage 1 TV (just rotated in HP)
    scr.line(tv2_back[4], tv2_back[3], layer="VISIBLE_EDGES")
    scr.line(tv2_back[3], tv2_back[2], layer="VISIBLE_EDGES")
    scr.line(tv2_back[2], tv2_back[1], layer="VISIBLE_EDGES")
    scr.line(tv2_back[1], tv2_back[0], layer="VISIBLE_EDGES")
    scr.line(tv2_back[0], tv2_back[4], layer="VISIBLE_EDGES")
    scr.line(tv2_front[4], tv2_front[3], layer="VISIBLE_EDGES")
    scr.line(tv2_front[3], tv2_front[2], layer="VISIBLE_EDGES")
    scr.line(tv2_front[2], tv2_front[1], layer="VISIBLE_EDGES")
    scr.line(tv2_front[1], tv2_front[0], layer="VISIBLE_EDGES")
    scr.line(tv2_front[0], tv2_front[4], layer="VISIBLE_EDGES")
    for i in (2, 3, 4):
        scr.line(tv2_back[i], tv2_front[i], layer="VISIBLE_EDGES")
    for i in (0, 1):
        scr.line(tv2_back[i], tv2_front[i], layer="HIDDEN_LINES")
    scr.line(tv2_c_back, tv2_c_front, layer="AXIS_CENTER")

    # Projectors Stage 2
    for i in range(5):
        scr.line(tv2_back[i], fv2_back[i], layer="PROJECTORS_CONSTR")
        scr.line(tv2_front[i], fv2_front[i], layer="PROJECTORS_CONSTR")
        scr.line(fv1_pts[i], fv2_front[i], layer="PROJECTORS_CONSTR")

    # Draw Stage 2 FV with exact visibility:
    # Front base (tv2_front, further from XY -> smaller y_tv) is closer to viewer -> all 5 edges visible!
    # Back base (tv2_back): edge 3-2, 2-1, 1-0, 0-4, 4-3. Since axis goes down-right (-45 deg),
    # looking from bottom-up: right-side of back base (2,1) is visible on boundary, left-side (4,0,3) is behind!
    # Let's check: x of back base is to the LEFT of front base, wait: rotating (x, -65) by -45 around (45, -15):
    # dx=0, dy=-50 -> rotated: (-50*sin(-45), -50*cos(-45)) -> (-35.35, -35.35)!
    # So front base is to the LEFT of back base!
    # Therefore in FV2, front base is on the LEFT (closer to viewer -> fully visible).
    # Back base is on the RIGHT (further from viewer): its rightmost edges (2-1, 1-0? wait: 2 is right-most in FV1, 3 is top, 4 is left).
    # In FV2, back base is shifted RIGHT, so its RIGHTMOST edges (3-2, 2-1) are on the outer boundary -> VISIBLE!
    # Its LEFTMOST edges (3-4, 4-0, 0-1) are inside the solid behind the front face -> HIDDEN!
    scr.polyline(fv2_front, closed=True, layer="VISIBLE_EDGES")
    # Back base visible: 3-2, 2-1, 1-0 (0-1 is bottom on XY, visible on boundary)
    scr.line(fv2_back[3], fv2_back[2], layer="VISIBLE_EDGES")
    scr.line(fv2_back[2], fv2_back[1], layer="VISIBLE_EDGES")
    scr.line(fv2_back[1], fv2_back[0], layer="VISIBLE_EDGES")
    # Back base hidden: 3-4, 4-0
    scr.line(fv2_back[3], fv2_back[4], layer="HIDDEN_LINES")
    scr.line(fv2_back[4], fv2_back[0], layer="HIDDEN_LINES")
    # Long edges: 3, 2, 1, 0 visible; 4 is on the left-back -> hidden!
    for i in (0, 1, 2, 3):
        scr.line(fv2_front[i], fv2_back[i], layer="VISIBLE_EDGES")
    scr.line(fv2_front[4], fv2_back[4], layer="HIDDEN_LINES")
    scr.line(fv2_c_front, fv2_c_back, layer="AXIS_CENTER")

    for i in range(5):
        scr.text((fv2_front[i][0] - 4.0, fv2_front[i][1] + 2.5), f"{chr(97+i)}'", height=2.5)
        scr.text((fv2_back[i][0] + 4.0, fv2_back[i][1] + 2.5), f"{i+1}'", height=2.5)

    scr.text((cx1, -85.0), "Q1: Pentagonal Prism (Base 25, Axis 50, Face on HP, Axis 45 deg to VP)", height=3.2)
    scr.save(OUT_DIR / "Q1_Pentagonal_Prism.scr")
    return {
        "file": "Unit3_Ch2_Projections_of_Solids/Q1_Pentagonal_Prism.scr",
        "logic": "Stage 1: Axis perp to VP, bottom rectangular face on HP (FV=pentagon, TV=rectangle). Stage 2: Rotate TV by 45 deg to XY, project up to FV.",
        "values": f"Base side = 25 mm, Axis = 50 mm, Circumradius R = {R:.2f} mm, Pentagon height = {max(p[1] for p in fv1_pts):.2f} mm, Axis incl. to VP = 45 deg"
    }


def solve_q2_cylinder() -> Dict[str, str]:
    """
    Q2: Cylinder 75mm diameter, 100mm long, lying on ground with axis inclined at 30 deg to VP
    and parallel to ground.
    """
    scr = AutoCADScript("Unit III Ch 2 Q2: Cylinder")
    dia = 75.0
    r = dia / 2.0
    axis = 100.0
    cx1, cy1 = 50.0, r
    n_div = 12
    # Points 1..12 around circle in FV1
    fv1_pts = [
        (cx1 + r * math.cos(math.radians(i * 360.0 / n_div)), cy1 + r * math.sin(math.radians(i * 360.0 / n_div)))
        for i in range(n_div)
    ]
    y_back = -15.0
    y_front = y_back - axis
    tv1_back = [(p[0], y_back) for p in fv1_pts]
    tv1_front = [(p[0], y_front) for p in fv1_pts]

    # Stage 2 TV: rotate by -30 deg around (cx1, y_back) + shift
    pivot = (cx1, y_back)
    shift_x = 140.0
    def xform_tv2(p: Point2D) -> Point2D:
        rp = rot2d(p, -30.0, pivot)
        return (rp[0] + shift_x, rp[1] - 10.0)

    tv2_back = [xform_tv2(p) for p in tv1_back]
    tv2_front = [xform_tv2(p) for p in tv1_front]
    tv2_c_back = xform_tv2((cx1, y_back))
    tv2_c_front = xform_tv2((cx1, y_front))

    # Stage 2 FV
    fv2_back = [(tv2_back[i][0], fv1_pts[i][1]) for i in range(n_div)]
    fv2_front = [(tv2_front[i][0], fv1_pts[i][1]) for i in range(n_div)]
    fv2_c_back = (tv2_c_back[0], cy1)
    fv2_c_front = (tv2_c_front[0], cy1)

    x_max = max(p[0] for p in tv2_back + tv2_front) + 25.0
    scr.xy_line(5.0, x_max, 0.0)

    # Stage 1 FV
    scr.circle((cx1, cy1), r, layer="VISIBLE_EDGES")
    scr.line((cx1 - r - 5, cy1), (cx1 + r + 5, cy1), layer="AXIS_CENTER")
    scr.line((cx1, -5), (cx1, dia + 5), layer="AXIS_CENTER")

    # Stage 1 TV
    scr.polyline([tv1_back[6], tv1_front[6], tv1_front[0], tv1_back[0]], closed=True, layer="VISIBLE_EDGES")
    scr.line((cx1, y_back), (cx1, y_front), layer="AXIS_CENTER")
    for i in (0, 3, 6):
        scr.line(fv1_pts[i], tv1_front[i], layer="PROJECTORS_CONSTR")

    # Stage 2 TV
    scr.polyline([tv2_back[6], tv2_front[6], tv2_front[0], tv2_back[0]], closed=True, layer="VISIBLE_EDGES")
    scr.line(tv2_c_back, tv2_c_front, layer="AXIS_CENTER")

    # Projectors Stage 2 (every 3rd point for clarity)
    for i in (0, 3, 6, 9):
        scr.line(tv2_back[i], fv2_back[i], layer="PROJECTORS_CONSTR")
        scr.line(tv2_front[i], fv2_front[i], layer="PROJECTORS_CONSTR")

    # Stage 2 FV: Front ellipse (closer to viewer -> fully visible)
    # Using exact dense polyline (48 pts) for smooth curve
    pts_front_dense = []
    pts_back_vis = []
    pts_back_hid = []
    for k in range(49):
        ang = math.radians(k * 360.0 / 48.0)
        px1 = cx1 + r * math.cos(ang)
        py1 = cy1 + r * math.sin(ang)
        pf_tv = xform_tv2((px1, y_front))
        pb_tv = xform_tv2((px1, y_back))
        pts_front_dense.append((pf_tv[0], py1))
        # Back ellipse: since rotated -30 deg, front is to the LEFT, back is to the RIGHT.
        # On back ellipse, right half (cos(ang) >= 0, i.e., -90 to +90) is visible; left half is hidden!
        if math.cos(ang) >= -1e-6:
            pts_back_vis.append((pb_tv[0], py1))
        else:
            pts_back_hid.append((pb_tv[0], py1))

    scr.polyline(pts_front_dense, closed=True, layer="VISIBLE_EDGES")
    # Sort back visible/hidden by angle around -90..90 and 90..270
    pts_back_vis_sorted = []
    for k in range(-12, 13):
        ang = math.radians(k * 360.0 / 48.0)
        pb_tv = xform_tv2((cx1 + r * math.cos(ang), y_back))
        pts_back_vis_sorted.append((pb_tv[0], cy1 + r * math.sin(ang)))
    pts_back_hid_sorted = []
    for k in range(12, 37):
        ang = math.radians(k * 360.0 / 48.0)
        pb_tv = xform_tv2((cx1 + r * math.cos(ang), y_back))
        pts_back_hid_sorted.append((pb_tv[0], cy1 + r * math.sin(ang)))

    scr.polyline(pts_back_vis_sorted, closed=False, layer="VISIBLE_EDGES")
    scr.polyline(pts_back_hid_sorted, closed=False, layer="HIDDEN_LINES")
    # Top and bottom extreme generators (indices 3 and 9)
    scr.line(fv2_front[3], fv2_back[3], layer="VISIBLE_EDGES")
    scr.line(fv2_front[9], fv2_back[9], layer="VISIBLE_EDGES")
    scr.line(fv2_c_front, fv2_c_back, layer="AXIS_CENTER")

    scr.text((cx1 + 80.0, -135.0), "Q2: Cylinder (Dia 75, Axis 100, Lying on HP, Axis 30 deg to VP)", height=3.2)
    scr.save(OUT_DIR / "Q2_Cylinder.scr")
    return {
        "file": "Unit3_Ch2_Projections_of_Solids/Q2_Cylinder.scr",
        "logic": "Stage 1: Axis perp to VP, lying on HP (FV=circle dia 75, TV=rectangle 100x75). Stage 2: Rotate TV 30 deg to XY, project up to FV ellipses.",
        "values": f"Diameter = 75 mm, Axis = 100 mm, Ellipse major axis = 75.00 mm, minor axis = {75.0 * math.cos(math.radians(30)):.2f} mm"
    }


def solve_q3_hexagonal_pyramid() -> Dict[str, str]:
    """
    Q3: Hexagonal pyramid, base 25mm side, axis 50mm long, edge of base on ground,
    axis inclined at 30 deg to ground and parallel to VP.
    """
    scr = AutoCADScript("Unit III Ch 2 Q3: Hexagonal Pyramid")
    side = 25.0
    axis = 50.0
    cx1, cy1 = 45.0, -45.0
    # Regular hexagon with one edge vertical on the right (angles 30, 90, 150, 210, 270, 330)
    tv1_base = regular_polygon(6, side, (cx1, cy1), start_angle_deg=30.0)
    tv1_apex = (cx1, cy1)

    # Stage 1 FV: base on XY (y=0), apex at y=50
    fv1_base = [(p[0], 0.0) for p in tv1_base]
    fv1_apex = (cx1, axis)

    # Stage 2 FV: tilt about rightmost base edge (indices 0 and 5, which have max x)
    # Axis inclined at 30 deg to HP => base inclined at 60 deg to HP!
    # Rotating CCW or CW? If we tilt to the right (CW by 60 deg around rightmost point), base goes up-left at 60 deg, axis goes up-right at 30 deg.
    pivot = fv1_base[0]  # rightmost x
    shift_x = 105.0
    def xform_fv2(p: Point2D) -> Point2D:
        rp = rot2d(p, 60.0, pivot)  # wait: +60 deg rotates (-dx, 0) to (-dx*cos60, -dx*sin60) which goes BELOW XY!
        # We want base to go ABOVE XY! So rotate by -60 deg!
        rp = rot2d(p, -60.0, pivot)
        return (rp[0] + shift_x, rp[1])

    fv2_base = [xform_fv2(p) for p in fv1_base]
    fv2_apex = xform_fv2(fv1_apex)
    fv2_base_center = xform_fv2((cx1, 0.0))

    # Stage 2 TV: x from fv2, y from tv1
    tv2_base = [(fv2_base[i][0], tv1_base[i][1]) for i in range(6)]
    tv2_apex = (fv2_apex[0], tv1_apex[1])
    tv2_base_center = (fv2_base_center[0], cy1)

    x_max = max(p[0] for p in fv2_base + [fv2_apex]) + 25.0
    scr.xy_line(5.0, x_max, 0.0)

    # Stage 1 TV
    scr.polyline(tv1_base, closed=True, layer="VISIBLE_EDGES")
    for i, p in enumerate(tv1_base):
        scr.line(p, tv1_apex, layer="VISIBLE_EDGES")
        scr.text((p[0] + 3.5 * math.cos(math.radians(30 + i * 60)), p[1] + 3.5 * math.sin(math.radians(30 + i * 60))), chr(97 + i), height=2.5)
    scr.text((tv1_apex[0], tv1_apex[1] - 4.0), "o", height=2.5)

    # Projectors Stage 1
    for i in range(6):
        scr.line(tv1_base[i], fv1_base[i], layer="PROJECTORS_CONSTR")
    scr.line(tv1_apex, (cx1, 0.0), layer="PROJECTORS_CONSTR")

    # Stage 1 FV
    scr.line(fv1_base[2], fv1_base[0], layer="VISIBLE_EDGES")
    for p in fv1_base:
        scr.line(p, fv1_apex, layer="VISIBLE_EDGES")
    scr.line((cx1, 0.0), fv1_apex, layer="AXIS_CENTER")

    # Projectors Stage 2
    for i in range(6):
        scr.line(fv2_base[i], tv2_base[i], layer="PROJECTORS_CONSTR")
        scr.line(tv1_base[i], tv2_base[i], layer="PROJECTORS_CONSTR")
    scr.line(fv2_apex, tv2_apex, layer="PROJECTORS_CONSTR")
    scr.line(tv1_apex, tv2_apex, layer="PROJECTORS_CONSTR")

    # Stage 2 FV
    scr.line(fv2_base[2], fv2_base[0], layer="VISIBLE_EDGES")
    for p in fv2_base:
        scr.line(p, fv2_apex, layer="VISIBLE_EDGES")
    scr.line(fv2_base_center, fv2_apex, layer="AXIS_CENTER")

    # Stage 2 TV visibility:
    # Base is tilted up-left (60 deg to HP), apex is to the right.
    # Looking from top: the entire base hexagon is visible!
    # Slant edges: edges to top/left/bottom-left corners (1, 2, 3, 4) are visible;
    # Wait: base edge 0-5 is ON the ground (lowest z = 0), while apex is at z = 50*sin(30) = 25mm,
    # and corners 2,3 are at z = 43.3*sin(60) = 37.5mm!
    # Looking from top (+Z): slant edges o-0 and o-5 go to the bottom-most edge on HP underneath the base!
    # Wait: in TV2, o is to the RIGHT of the base!
    # Specifically, base center x = cx1 + shift_x - 21.65*cos(60) = cx1 + shift_x - 10.825
    # apex x = cx1 + shift_x - 21.65*cos(60) + 50*cos(30) = cx1 + shift_x + 32.47!
    # Base edge 0-5 is at x = cx1 + shift_x (which is BETWEEN base center and apex, at z=0!).
    # So looking from top, the pyramid body covers edge 0-5? No! The slant faces o-0-1 and o-5-4 slope DOWN to edge 0-5,
    # and the base slopes UP to the left! Wait: edge 0-5 is at x = pivot_x, z = 0. Apex is at x = pivot_x + 32.47, z = 25.
    # So nothing is ABOVE edge 0-5! Edge 0-5 is in the open between the base (x < pivot_x) and apex (x > pivot_x)!
    # Let's double check! All points of the base have x <= pivot_x (since base goes up-left).
    # Apex has x > pivot_x. So all slant edges from apex go LEFT to the base, and none of them pass under the base!
    # Thus ALL 6 base edges and ALL 6 slant edges are visible? Wait: slant edges o-1, o-5, o-0, o-4, o-2, o-3:
    # o-2 and o-3 go to the highest points (z=37.5) -> visible!
    # o-1 and o-4 are extreme outer boundary edges -> visible!
    # o-0 and o-5 go to z=0, which is BELOW the plane of o-1-2-3-4!
    # Wait: in 2D TV, o-0 and o-5 lie INSIDE the polygon o-1-2-3-4-o! Since z(0)=z(5)=0 is LOWER than z(1)=z(4)=18.75 and z(2)=z(3)=37.5,
    # the upper faces o-1-2, o-2-3, o-3-4 are ABOVE o-0 and o-5!
    # Therefore, slant edges o-0 and o-5 are HIDDEN in Top View!
    scr.polyline(tv2_base, closed=True, layer="VISIBLE_EDGES")
    for i in (1, 2, 3, 4):
        scr.line(tv2_base[i], tv2_apex, layer="VISIBLE_EDGES")
    for i in (0, 5):
        scr.line(tv2_base[i], tv2_apex, layer="HIDDEN_LINES")
    scr.line(tv2_base_center, tv2_apex, layer="AXIS_CENTER")

    for i, p in enumerate(tv2_base):
        scr.text((p[0] - 3.0, p[1] + 2.5), chr(97 + i), height=2.5)
    scr.text((tv2_apex[0] + 4.0, tv2_apex[1]), "o", height=2.5)

    scr.text((cx1 + 55.0, -90.0), "Q3: Hexagonal Pyramid (Base 25, Axis 50, Axis 30 deg to HP)", height=3.2)
    scr.save(OUT_DIR / "Q3_Hexagonal_Pyramid.scr")
    return {
        "file": "Unit3_Ch2_Projections_of_Solids/Q3_Hexagonal_Pyramid.scr",
        "logic": "Stage 1: Base on HP with one edge perp to VP (TV=hexagon, FV=triangle). Stage 2: Tilt FV so axis is 30 deg to XY (base 60 deg to XY), project down to TV.",
        "values": f"Base side = 25 mm, Axis = 50 mm, Base incl. to HP = 60 deg, Apex height above HP = {fv2_apex[1]:.2f} mm"
    }


def solve_q4_cone_inclined() -> Dict[str, str]:
    """
    Q4: Cone, base 50mm dia, axis 60mm long, resting on a point on its base circle
    with its axis inclined at 30 deg to HP.
    """
    scr = AutoCADScript("Unit III Ch 2 Q4: Cone Axis 30 deg to HP")
    dia = 50.0
    r = dia / 2.0
    axis = 60.0
    cx1, cy1 = 40.0, -40.0
    n_div = 12
    tv1_pts = [
        (cx1 + r * math.cos(math.radians(i * 360.0 / n_div)), cy1 + r * math.sin(math.radians(i * 360.0 / n_div)))
        for i in range(n_div)
    ]
    fv1_pts = [(p[0], 0.0) for p in tv1_pts]
    fv1_apex = (cx1, axis)

    pivot = (cx1 + r, 0.0)
    shift_x = 110.0
    def xform_fv2(p: Point2D) -> Point2D:
        rp = rot2d(p, -60.0, pivot)
        return (rp[0] + shift_x, rp[1])

    fv2_pts = [xform_fv2(p) for p in fv1_pts]
    fv2_apex = xform_fv2(fv1_apex)
    fv2_center = xform_fv2((cx1, 0.0))

    tv2_pts = [(fv2_pts[i][0], tv1_pts[i][1]) for i in range(n_div)]
    tv2_apex = (fv2_apex[0], cy1)
    tv2_center = (fv2_center[0], cy1)

    x_max = max(p[0] for p in fv2_pts + [fv2_apex]) + 25.0
    scr.xy_line(5.0, x_max, 0.0)

    # Stage 1
    scr.circle((cx1, cy1), r, layer="VISIBLE_EDGES")
    scr.line((cx1 - r - 4, cy1), (cx1 + r + 4, cy1), layer="AXIS_CENTER")
    scr.line((cx1, cy1 - r - 4), (cx1, cy1 + r + 4), layer="AXIS_CENTER")
    scr.line((cx1 - r, 0.0), (cx1 + r, 0.0), layer="VISIBLE_EDGES")
    scr.line((cx1 - r, 0.0), fv1_apex, layer="VISIBLE_EDGES")
    scr.line((cx1 + r, 0.0), fv1_apex, layer="VISIBLE_EDGES")
    scr.line((cx1, 0.0), fv1_apex, layer="AXIS_CENTER")

    for i in (0, 3, 6):
        scr.line(tv1_pts[i], fv1_pts[i], layer="PROJECTORS_CONSTR")

    # Stage 2 FV
    scr.line(fv2_pts[6], fv2_pts[0], layer="VISIBLE_EDGES")
    scr.line(fv2_pts[6], fv2_apex, layer="VISIBLE_EDGES")
    scr.line(fv2_pts[0], fv2_apex, layer="VISIBLE_EDGES")
    scr.line(fv2_center, fv2_apex, layer="AXIS_CENTER")

    for i in (0, 3, 6, 9):
        scr.line(fv2_pts[i], tv2_pts[i], layer="PROJECTORS_CONSTR")
    scr.line(fv2_apex, tv2_apex, layer="PROJECTORS_CONSTR")

    # Stage 2 TV: Base ellipse + tangent generators
    # In TV2, base is tilted up-left (left half is higher z, right half is lower z).
    # Wait: since base goes up-left, all of the base ellipse is visible from top!
    # Wait: is the rightmost portion of the base ellipse hidden?
    # Apex is at x = pivot_x + shift_x + 60*cos(30) - 25*cos(60) = pivot_x + shift_x + 39.46, z = 60*sin(30) = 30.
    # Base center is at x = pivot_x + shift_x - 12.5, z = 25*sin(60) = 21.65.
    # Rightmost point of base (0) is at x = pivot_x + shift_x, z = 0.
    # Since tangent generators from apex touch the ellipse at points where the cone surface wraps underneath,
    # the arc of the base ellipse on the apex-side (right half, from top tangent to bottom tangent) is HIDDEN under the cone!
    # Let's draw dense 48-pt ellipse, split at cos(ang) >= 0 (right half = hidden) vs cos(ang) < 0 (left half = visible).
    # Actually exact tangent angle on ellipse: let's compute tangent points from tv2_apex to the ellipse!
    # Ellipse center (cx_e, cy1), rx = r * cos(60) = 12.5, ry = r = 25.0
    rx = r * math.cos(math.radians(60.0))
    ry = r
    cx_e = tv2_center[0]
    dx_a = tv2_apex[0] - cx_e  # > rx
    # Tangent condition: (x_t - cx_e)/rx^2 * dx_a = 1 => cos(t_tan) = rx / dx_a
    cos_t = min(1.0, max(-1.0, rx / dx_a))
    t_tan = math.acos(cos_t)  # in (0, pi/2)
    # Visible arc: t from t_tan to 2*pi - t_tan
    vis_arc = []
    for k in range(37):
        t = t_tan + (2 * math.pi - 2 * t_tan) * k / 36.0
        vis_arc.append((cx_e + rx * math.cos(t), cy1 + ry * math.sin(t)))
    hid_arc = []
    for k in range(25):
        t = -t_tan + (2 * t_tan) * k / 24.0
        hid_arc.append((cx_e + rx * math.cos(t), cy1 + ry * math.sin(t)))

    scr.polyline(vis_arc, closed=False, layer="VISIBLE_EDGES")
    scr.polyline(hid_arc, closed=False, layer="HIDDEN_LINES")
    # Extreme tangent generators
    scr.line((cx_e + rx * math.cos(t_tan), cy1 + ry * math.sin(t_tan)), tv2_apex, layer="VISIBLE_EDGES")
    scr.line((cx_e + rx * math.cos(-t_tan), cy1 + ry * math.sin(-t_tan)), tv2_apex, layer="VISIBLE_EDGES")
    scr.line(tv2_center, tv2_apex, layer="AXIS_CENTER")

    scr.text((cx1 + 60.0, -85.0), "Q4: Cone (Dia 50, Axis 60, Axis 30 deg to HP)", height=3.2)
    scr.save(OUT_DIR / "Q4_Cone_Axis_30_HP.scr")
    return {
        "file": "Unit3_Ch2_Projections_of_Solids/Q4_Cone_Axis_30_HP.scr",
        "logic": "Stage 1: Cone base on HP. Stage 2: Tilt FV so axis is 30 deg to XY (base 60 deg to XY), project down to TV ellipse with exact tangent generators.",
        "values": f"Diameter = 50 mm, Axis = 60 mm, Base incl. = 60 deg, TV ellipse rx = {rx:.2f} mm, ry = {ry:.2f} mm"
    }


def solve_q5_cone_generator() -> Dict[str, str]:
    """
    Q5: Cone, base 50mm dia, axis 60mm long, lying on HP on one of its generators with axis parallel to VP.
    """
    scr = AutoCADScript("Unit III Ch 2 Q5: Cone on Generator")
    dia = 50.0
    r = dia / 2.0
    axis = 60.0
    cx1, cy1 = 40.0, -40.0
    tv1_pts = [
        (cx1 + r * math.cos(math.radians(i * 360.0 / 12.0)), cy1 + r * math.sin(math.radians(i * 360.0 / 12.0)))
        for i in range(12)
    ]
    fv1_apex = (cx1, axis)
    # Semi-vertical angle alpha: tan(alpha) = r / axis
    alpha_deg = math.degrees(math.atan2(r, axis))
    # Rightmost generator goes from (cx1 + r, 0) to (cx1, axis).
    # Angle of this generator with horizontal (from right base point to apex) is 180 - (90 - alpha) = 90 + alpha?
    # Vector from (cx1+r, 0) to (cx1, axis) is (-r, axis). Angle = 90 + alpha_deg.
    # To lay it flat on XY pointing right (angle = 0), rotate by -(90 + alpha_deg) around (cx1+r, 0)!
    # Wait: if we rotate by -(90 + alpha_deg), the base goes up-left at angle (90 - alpha_deg) and apex goes to right on XY!
    pivot = (cx1 + r, 0.0)
    rot_ang = -(90.0 + alpha_deg)
    shift_x = 110.0
    def xform_fv2(p: Point2D) -> Point2D:
        rp = rot2d(p, rot_ang, pivot)
        return (rp[0] + shift_x, rp[1])

    fv2_right = xform_fv2((cx1 + r, 0.0))
    fv2_left = xform_fv2((cx1 - r, 0.0))
    fv2_apex = xform_fv2(fv1_apex)
    fv2_center = xform_fv2((cx1, 0.0))

    tv2_apex = (fv2_apex[0], cy1)
    tv2_center = (fv2_center[0], cy1)

    x_max = max(fv2_right[0], fv2_left[0], fv2_apex[0]) + 25.0
    scr.xy_line(5.0, x_max, 0.0)

    # Stage 1
    scr.circle((cx1, cy1), r, layer="VISIBLE_EDGES")
    scr.line((cx1 - r - 4, cy1), (cx1 + r + 4, cy1), layer="AXIS_CENTER")
    scr.line((cx1, cy1 - r - 4), (cx1, cy1 + r + 4), layer="AXIS_CENTER")
    scr.line((cx1 - r, 0.0), (cx1 + r, 0.0), layer="VISIBLE_EDGES")
    scr.line((cx1 - r, 0.0), fv1_apex, layer="VISIBLE_EDGES")
    scr.line((cx1 + r, 0.0), fv1_apex, layer="VISIBLE_EDGES")
    scr.line((cx1, 0.0), fv1_apex, layer="AXIS_CENTER")

    # Stage 2 FV
    scr.line(fv2_left, fv2_right, layer="VISIBLE_EDGES")
    scr.line(fv2_left, fv2_apex, layer="VISIBLE_EDGES")
    scr.line(fv2_right, fv2_apex, layer="VISIBLE_EDGES")
    scr.line(fv2_center, fv2_apex, layer="AXIS_CENTER")

    # Projectors Stage 2
    scr.line(fv2_left, (fv2_left[0], cy1), layer="PROJECTORS_CONSTR")
    scr.line(fv2_right, (fv2_right[0], cy1), layer="PROJECTORS_CONSTR")
    scr.line(fv2_apex, tv2_apex, layer="PROJECTORS_CONSTR")

    # Stage 2 TV ellipse: base inclined at (90 - alpha_deg) to HP => rx = r * cos(90 - alpha_deg) = r * sin(alpha_deg)
    rx = r * math.sin(math.radians(alpha_deg))
    ry = r
    cx_e = tv2_center[0]
    dx_a = tv2_apex[0] - cx_e
    cos_t = min(1.0, max(-1.0, rx / dx_a))
    t_tan = math.acos(cos_t)
    vis_arc = [(cx_e + rx * math.cos(t_tan + (2 * math.pi - 2 * t_tan) * k / 36.0), cy1 + ry * math.sin(t_tan + (2 * math.pi - 2 * t_tan) * k / 36.0)) for k in range(37)]
    hid_arc = [(cx_e + rx * math.cos(-t_tan + (2 * t_tan) * k / 24.0), cy1 + ry * math.sin(-t_tan + (2 * t_tan) * k / 24.0)) for k in range(25)]
    scr.polyline(vis_arc, closed=False, layer="VISIBLE_EDGES")
    scr.polyline(hid_arc, closed=False, layer="HIDDEN_LINES")
    scr.line((cx_e + rx * math.cos(t_tan), cy1 + ry * math.sin(t_tan)), tv2_apex, layer="VISIBLE_EDGES")
    scr.line((cx_e + rx * math.cos(-t_tan), cy1 + ry * math.sin(-t_tan)), tv2_apex, layer="VISIBLE_EDGES")
    scr.line(tv2_center, tv2_apex, layer="AXIS_CENTER")

    scr.text((cx1 + 65.0, -85.0), "Q5: Cone (Dia 50, Axis 60, Lying on Generator on HP)", height=3.2)
    scr.save(OUT_DIR / "Q5_Cone_On_Generator.scr")
    return {
        "file": "Unit3_Ch2_Projections_of_Solids/Q5_Cone_On_Generator.scr",
        "logic": "Stage 1: Cone base on HP. Stage 2: Tilt FV so extreme slant generator lies flat on XY, project down to TV ellipse.",
        "values": f"Semi-vertical angle = {alpha_deg:.2f} deg, Base incl. = {90 - alpha_deg:.2f} deg, Slant height = {math.hypot(r, axis):.2f} mm"
    }


def solve_q6_pentagonal_pyramid_face() -> Dict[str, str]:
    """
    Q6: Pentagonal pyramid, base 25mm side, axis 50mm long, lying on one of its triangular faces on ground.
    """
    scr = AutoCADScript("Unit III Ch 2 Q6: Pentagonal Pyramid on Triangular Face")
    side = 25.0
    axis = 50.0
    cx1, cy1 = 45.0, -45.0
    # Regular pentagon with rightmost edge vertical (angles -36, 36, 108, 180, 252)
    R = side / (2.0 * math.sin(math.radians(36.0)))
    tv1_base = [
        (cx1 + R * math.cos(math.radians(-36.0 + i * 72.0)), cy1 + R * math.sin(math.radians(-36.0 + i * 72.0)))
        for i in range(5)
    ]
    tv1_apex = (cx1, cy1)
    fv1_base = [(p[0], 0.0) for p in tv1_base]
    fv1_apex = (cx1, axis)

    # Rightmost edge in TV1 is between idx 0 (-36 deg) and idx 1 (+36 deg), x = cx1 + R*cos(36)
    x_right = fv1_base[0][0]
    # Vector from (x_right, 0) to (cx1, axis)
    ang_face = math.degrees(math.atan2(axis, cx1 - x_right))  # > 90 deg
    rot_ang = -ang_face
    pivot = (x_right, 0.0)
    shift_x = 100.0
    def xform_fv2(p: Point2D) -> Point2D:
        rp = rot2d(p, rot_ang, pivot)
        return (rp[0] + shift_x, rp[1])

    fv2_base = [xform_fv2(p) for p in fv1_base]
    fv2_apex = xform_fv2(fv1_apex)
    fv2_center = xform_fv2((cx1, 0.0))

    tv2_base = [(fv2_base[i][0], tv1_base[i][1]) for i in range(5)]
    tv2_apex = (fv2_apex[0], tv1_apex[1])
    tv2_center = (fv2_center[0], cy1)

    x_max = max(p[0] for p in fv2_base + [fv2_apex]) + 25.0
    scr.xy_line(5.0, x_max, 0.0)

    # Stage 1
    scr.polyline(tv1_base, closed=True, layer="VISIBLE_EDGES")
    for p in tv1_base:
        scr.line(p, tv1_apex, layer="VISIBLE_EDGES")
    scr.line(fv1_base[3], fv1_base[0], layer="VISIBLE_EDGES")
    for p in fv1_base:
        scr.line(p, fv1_apex, layer="VISIBLE_EDGES")
    scr.line((cx1, 0.0), fv1_apex, layer="AXIS_CENTER")

    for i in range(5):
        scr.line(tv1_base[i], fv1_base[i], layer="PROJECTORS_CONSTR")

    # Stage 2 FV
    scr.line(fv2_base[3], fv2_base[0], layer="VISIBLE_EDGES")
    for p in fv2_base:
        scr.line(p, fv2_apex, layer="VISIBLE_EDGES")
    scr.line(fv2_center, fv2_apex, layer="AXIS_CENTER")

    for i in range(5):
        scr.line(fv2_base[i], tv2_base[i], layer="PROJECTORS_CONSTR")
        scr.line(tv1_base[i], tv2_base[i], layer="PROJECTORS_CONSTR")
    scr.line(fv2_apex, tv2_apex, layer="PROJECTORS_CONSTR")

    # Stage 2 TV: Base is visible; slant edges o-2, o-3, o-4 are visible;
    # slant edges o-0 and o-1 lie on HP underneath the upper faces -> HIDDEN!
    scr.polyline(tv2_base, closed=True, layer="VISIBLE_EDGES")
    for i in (2, 3, 4):
        scr.line(tv2_base[i], tv2_apex, layer="VISIBLE_EDGES")
    for i in (0, 1):
        scr.line(tv2_base[i], tv2_apex, layer="HIDDEN_LINES")
    scr.line(tv2_center, tv2_apex, layer="AXIS_CENTER")

    scr.text((cx1 + 55.0, -85.0), "Q6: Pentagonal Pyramid (Base 25, Axis 50, Triangular Face on HP)", height=3.2)
    scr.save(OUT_DIR / "Q6_Pentagonal_Pyramid_Face_HP.scr")
    return {
        "file": "Unit3_Ch2_Projections_of_Solids/Q6_Pentagonal_Pyramid_Face_HP.scr",
        "logic": "Stage 1: Base on HP with one edge perp to VP (rightmost face appears as edge view in FV). Stage 2: Tilt FV so rightmost face lies on XY, project down to TV.",
        "values": f"Base side = 25 mm, Axis = 50 mm, Face angle to base = {180 - ang_face:.2f} deg"
    }


def solve_q7_pentagonal_pyramid_slant_edge() -> Dict[str, str]:
    """
    Q7: Pentagonal pyramid, base 25mm side, axis 50mm long, lying on one slant edge on ground.
    """
    scr = AutoCADScript("Unit III Ch 2 Q7: Pentagonal Pyramid on Slant Edge")
    side = 25.0
    axis = 50.0
    cx1, cy1 = 45.0, -45.0
    # Regular pentagon with rightmost corner at 0 deg (angles 0, 72, 144, 216, 288)
    R = side / (2.0 * math.sin(math.radians(36.0)))
    tv1_base = [
        (cx1 + R * math.cos(math.radians(i * 72.0)), cy1 + R * math.sin(math.radians(i * 72.0)))
        for i in range(5)
    ]
    tv1_apex = (cx1, cy1)
    fv1_base = [(p[0], 0.0) for p in tv1_base]
    fv1_apex = (cx1, axis)

    # Rightmost corner is idx 0 at x = cx1 + R
    x_right = fv1_base[0][0]
    ang_edge = math.degrees(math.atan2(axis, cx1 - x_right))
    rot_ang = -ang_edge
    pivot = (x_right, 0.0)
    shift_x = 100.0
    def xform_fv2(p: Point2D) -> Point2D:
        rp = rot2d(p, rot_ang, pivot)
        return (rp[0] + shift_x, rp[1])

    fv2_base = [xform_fv2(p) for p in fv1_base]
    fv2_apex = xform_fv2(fv1_apex)
    fv2_center = xform_fv2((cx1, 0.0))

    tv2_base = [(fv2_base[i][0], tv1_base[i][1]) for i in range(5)]
    tv2_apex = (fv2_apex[0], tv1_apex[1])
    tv2_center = (fv2_center[0], cy1)

    x_max = max(p[0] for p in fv2_base + [fv2_apex]) + 25.0
    scr.xy_line(5.0, x_max, 0.0)

    # Stage 1
    scr.polyline(tv1_base, closed=True, layer="VISIBLE_EDGES")
    for p in tv1_base:
        scr.line(p, tv1_apex, layer="VISIBLE_EDGES")
    scr.line(fv1_base[2], fv1_base[0], layer="VISIBLE_EDGES")
    for p in fv1_base:
        scr.line(p, fv1_apex, layer="VISIBLE_EDGES")
    scr.line((cx1, 0.0), fv1_apex, layer="AXIS_CENTER")

    for i in range(5):
        scr.line(tv1_base[i], fv1_base[i], layer="PROJECTORS_CONSTR")

    # Stage 2 FV
    scr.line(fv2_base[2], fv2_base[0], layer="VISIBLE_EDGES")
    for p in fv2_base:
        scr.line(p, fv2_apex, layer="VISIBLE_EDGES")
    scr.line(fv2_center, fv2_apex, layer="AXIS_CENTER")

    for i in range(5):
        scr.line(fv2_base[i], tv2_base[i], layer="PROJECTORS_CONSTR")
        scr.line(tv1_base[i], tv2_base[i], layer="PROJECTORS_CONSTR")
    scr.line(fv2_apex, tv2_apex, layer="PROJECTORS_CONSTR")

    # Stage 2 TV: Base is visible; slant edge o-0 is on HP underneath -> HIDDEN!
    # Slant edges o-1, o-2, o-3, o-4 are visible.
    scr.polyline(tv2_base, closed=True, layer="VISIBLE_EDGES")
    for i in (1, 2, 3, 4):
        scr.line(tv2_base[i], tv2_apex, layer="VISIBLE_EDGES")
    scr.line(tv2_base[0], tv2_apex, layer="HIDDEN_LINES")
    scr.line(tv2_center, tv2_apex, layer="AXIS_CENTER")

    scr.text((cx1 + 55.0, -85.0), "Q7: Pentagonal Pyramid (Base 25, Axis 50, Slant Edge on HP)", height=3.2)
    scr.save(OUT_DIR / "Q7_Pentagonal_Pyramid_Slant_Edge_HP.scr")
    return {
        "file": "Unit3_Ch2_Projections_of_Solids/Q7_Pentagonal_Pyramid_Slant_Edge_HP.scr",
        "logic": "Stage 1: Base on HP with one corner pointing right (rightmost slant edge is true length in FV). Stage 2: Tilt FV so rightmost slant edge lies on XY, project down to TV.",
        "values": f"Base side = 25 mm, Axis = 50 mm, True slant edge length = {math.hypot(R, axis):.2f} mm, Slant edge angle to base = {180 - ang_edge:.2f} deg"
    }


def run_all() -> List[Dict[str, str]]:
    return [
        solve_q1_pentagonal_prism(),
        solve_q2_cylinder(),
        solve_q3_hexagonal_pyramid(),
        solve_q4_cone_inclined(),
        solve_q5_cone_generator(),
        solve_q6_pentagonal_pyramid_face(),
        solve_q7_pentagonal_pyramid_slant_edge(),
    ]


if __name__ == "__main__":
    results = run_all()
    for r in results:
        print(f"Generated {r['file']}: {r['values']}")
