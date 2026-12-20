"""
Unit V, Chapter II: Transformation of Projections (3D-2D) (Questions 1 to 5)
First Angle Projection:
  - Front View (FV) above XY
  - Top View (TV) below XY
  - Left Hand Side View (LHSV) to the right of FV (projected via 45-deg miter line)
"""

import math
from pathlib import Path
from typing import List, Tuple, Dict
from eg_autocad_helper import AutoCADScript, Point2D, fmt

OUT_DIR = Path(__file__).parent / "Unit5_Ch2_Transformation_3D_to_2D"


def draw_orthographic_axes(scr: AutoCADScript, x_start: float, x_end: float, x_vert: float, y_top: float, y_bot: float) -> Point2D:
    """Draw XY, X1Y1 (vertical divider between FV and SV), and 45-deg miter line in 4th quadrant."""
    scr.xy_line(x_start, x_end, 0.0)
    scr.line((x_vert, y_bot), (x_vert, y_top), layer="XY_LINE")
    scr.text((x_vert, y_top + 4.0), "X1", height=3.0)
    scr.text((x_vert, y_bot - 4.0), "Y1", height=3.0)
    # 45-deg miter line going down-right from (x_vert, 0)
    miter_len = min(x_end - x_vert, abs(y_bot)) - 5.0
    scr.line((x_vert, 0.0), (x_vert + miter_len, -miter_len), layer="PROJECTORS_CONSTR")
    return (x_vert, 0.0)


def solve_q1_cradle_block() -> Dict[str, str]:
    """
    Q1 (Page 7): Base 75 x 52 x 9, central U-cradle (R_in=15, R_out=22, height to center=49),
    side web thickness=9, gusset ribs=8.
    """
    scr = AutoCADScript("Unit V Ch 2 Q1: 3D-to-2D Cradle Block")
    W, D, H_base = 75.0, 52.0, 9.0
    R_in, R_out = 15.0, 22.0
    H_center = H_base + 40.0  # 49 mm
    x0, y_fv, y_tv = 15.0, 10.0, -10.0
    x_vert = 110.0
    x_sv = x_vert + 15.0

    draw_orthographic_axes(scr, 5.0, x_sv + D + 20.0, x_vert, y_fv + H_center + 20.0, y_tv - D - 20.0)

    # --- FRONT VIEW (width W=75, height H_center=49) ---
    # Base rectangle
    scr.polyline([(x0, y_fv), (x0 + W, y_fv), (x0 + W, y_fv + H_base), (x0, y_fv + H_base)], closed=True, layer="VISIBLE_EDGES")
    # Central web & U-cradle
    cx_fv = x0 + W * 0.5
    cy_fv = y_fv + H_center
    # Outer semicircle (bottom half from 180 to 360 deg)
    outer_arc = [(cx_fv + R_out * math.cos(math.radians(a)), cy_fv + R_out * math.sin(math.radians(a))) for a in range(180, 361, 10)]
    inner_arc = [(cx_fv + R_in * math.cos(math.radians(a)), cy_fv + R_in * math.sin(math.radians(a))) for a in range(180, 361, 10)]
    scr.polyline(outer_arc, closed=False, layer="VISIBLE_EDGES")
    scr.polyline(inner_arc, closed=False, layer="VISIBLE_EDGES")
    scr.line((cx_fv - R_out, cy_fv), (cx_fv - R_in, cy_fv), layer="VISIBLE_EDGES")
    scr.line((cx_fv + R_in, cy_fv), (cx_fv + R_out, cy_fv), layer="VISIBLE_EDGES")
    # Vertical support neck below cradle (width 9)
    scr.line((cx_fv - 4.5, y_fv + H_base), (cx_fv - 4.5, cy_fv - R_out + 1.0), layer="VISIBLE_EDGES")
    scr.line((cx_fv + 4.5, y_fv + H_base), (cx_fv + 4.5, cy_fv - R_out + 1.0), layer="VISIBLE_EDGES")
    # Sloped side ribs from (x0 + 22, y_fv + H_base) up to cradle outer edge
    scr.line((x0 + 15.5, y_fv + H_base), (cx_fv - R_out, cy_fv), layer="VISIBLE_EDGES")
    scr.line((x0 + W - 15.5, y_fv + H_base), (cx_fv + R_out, cy_fv), layer="VISIBLE_EDGES")
    scr.line((cx_fv, y_fv - 3.0), (cx_fv, cy_fv + 5.0), layer="AXIS_CENTER")

    # --- TOP VIEW (width W=75, depth D=52) ---
    scr.polyline([(x0, y_tv), (x0 + W, y_tv), (x0 + W, y_tv - D), (x0, y_tv - D)], closed=True, layer="VISIBLE_EDGES")
    # Cradle top edges
    scr.line((cx_fv - R_out, y_tv), (cx_fv - R_out, y_tv - D), layer="VISIBLE_EDGES")
    scr.line((cx_fv + R_out, y_tv), (cx_fv + R_out, y_tv - D), layer="VISIBLE_EDGES")
    scr.line((cx_fv - R_in, y_tv), (cx_fv - R_in, y_tv - D), layer="VISIBLE_EDGES")
    scr.line((cx_fv + R_in, y_tv), (cx_fv + R_in, y_tv - D), layer="VISIBLE_EDGES")
    # Side ribs (thickness 8 at center of depth)
    scr.polyline([(x0 + 15.5, y_tv - D * 0.5 + 4.0), (cx_fv - R_out, y_tv - D * 0.5 + 4.0),
                  (cx_fv - R_out, y_tv - D * 0.5 - 4.0), (x0 + 15.5, y_tv - D * 0.5 - 4.0)], closed=True, layer="VISIBLE_EDGES")
    scr.polyline([(cx_fv + R_out, y_tv - D * 0.5 + 4.0), (x0 + W - 15.5, y_tv - D * 0.5 + 4.0),
                  (x0 + W - 15.5, y_tv - D * 0.5 - 4.0), (cx_fv + R_out, y_tv - D * 0.5 - 4.0)], closed=True, layer="VISIBLE_EDGES")
    scr.line((cx_fv, y_tv + 3.0), (cx_fv, y_tv - D - 3.0), layer="AXIS_CENTER")

    # --- LEFT HAND SIDE VIEW (depth D=52, height H_center=49) ---
    scr.polyline([(x_sv, y_fv), (x_sv + D, y_fv), (x_sv + D, y_fv + H_base), (x_sv, y_fv + H_base)], closed=True, layer="VISIBLE_EDGES")
    scr.polyline([(x_sv, y_fv + H_base), (x_sv + D, y_fv + H_base), (x_sv + D, cy_fv), (x_sv, cy_fv)], closed=True, layer="VISIBLE_EDGES")
    # Hidden line for bottom of U-slot (at cy_fv - R_in) and outer bottom (cy_fv - R_out)
    scr.line((x_sv, cy_fv - R_in), (x_sv + D, cy_fv - R_in), layer="HIDDEN_LINES")
    scr.line((x_sv, cy_fv - R_out), (x_sv + D, cy_fv - R_out), layer="VISIBLE_EDGES")

    # Projectors
    scr.line((x0, y_fv), (x0, y_tv), layer="PROJECTORS_CONSTR")
    scr.line((x0 + W, y_fv), (x0 + W, y_tv), layer="PROJECTORS_CONSTR")
    scr.line((x0 + W, y_fv), (x_sv, y_fv), layer="PROJECTORS_CONSTR")
    scr.line((cx_fv + R_out, cy_fv), (x_sv, cy_fv), layer="PROJECTORS_CONSTR")

    scr.dim_note((x0, y_fv), (x0 + W, y_fv), "75", offset=-6.0)
    scr.dim_note((x0, y_tv), (x0, y_tv - D), "52", offset=-6.0)
    scr.text((x0 + 35.0, y_fv + H_center + 10.0), "FRONT VIEW", height=3.0)
    scr.text((x0 + 35.0, y_tv - D - 10.0), "TOP VIEW", height=3.0)
    scr.text((x_sv + D * 0.5, y_fv + H_center + 10.0), "L.H.S.V.", height=3.0)
    scr.save(OUT_DIR / "Q1_Cradle_Block_Orthographic.scr")
    return {
        "file": "Unit5_Ch2_Transformation_3D_to_2D/Q1_Cradle_Block_Orthographic.scr",
        "logic": "First Angle Projection of Q1 Cradle Block: FV (75x49) above XY, TV (75x52) below XY, LHSV (52x49) to right of FV.",
        "values": "W = 75 mm, D = 52 mm, Base H = 9 mm, Cradle R_in = 15 mm, R_out = 22 mm, Center H = 49 mm"
    }


def solve_q2_stepped_rib_block() -> Dict[str, str]:
    """
    Q2 (Page 8 top): Width 56 (18+20+18), Depth 48 (16+32), Base H=8, Upper rib H=16+8=24, total H=32.
    """
    scr = AutoCADScript("Unit V Ch 2 Q2: 3D-to-2D Stepped Rib Block")
    W, D, H_base, H_tot = 56.0, 48.0, 8.0, 32.0
    x0, y_fv, y_tv = 15.0, 10.0, -10.0
    x_vert = 95.0
    x_sv = x_vert + 15.0

    draw_orthographic_axes(scr, 5.0, x_sv + D + 20.0, x_vert, y_fv + H_tot + 20.0, y_tv - D - 20.0)

    # FV
    scr.polyline([(x0, y_fv), (x0 + W, y_fv), (x0 + W, y_fv + H_base), (x0, y_fv + H_base)], closed=True, layer="VISIBLE_EDGES")
    # Central raised block (width 20, height 24 total)
    scr.polyline([(x0 + 18.0, y_fv + H_base), (x0 + 38.0, y_fv + H_base),
                  (x0 + 38.0, y_fv + H_tot), (x0 + 18.0, y_fv + H_tot)], closed=True, layer="VISIBLE_EDGES")
    # Left & right steps (height 16)
    scr.line((x0 + 10.0, y_fv + H_base), (x0 + 10.0, y_fv + 16.0), layer="VISIBLE_EDGES")
    scr.line((x0 + 10.0, y_fv + 16.0), (x0 + 18.0, y_fv + 16.0), layer="VISIBLE_EDGES")
    scr.line((x0 + 38.0, y_fv + 24.0), (x0 + 46.0, y_fv + 24.0), layer="VISIBLE_EDGES")
    scr.line((x0 + 46.0, y_fv + 24.0), (x0 + 46.0, y_fv + H_base), layer="VISIBLE_EDGES")

    # TV
    scr.polyline([(x0, y_tv), (x0 + W, y_tv), (x0 + W, y_tv - D), (x0, y_tv - D)], closed=True, layer="VISIBLE_EDGES")
    scr.polyline([(x0 + 18.0, y_tv), (x0 + 38.0, y_tv), (x0 + 38.0, y_tv - D), (x0 + 18.0, y_tv - D)], closed=True, layer="VISIBLE_EDGES")
    scr.polyline([(x0 + 10.0, y_tv - 16.0), (x0 + 18.0, y_tv - 16.0), (x0 + 18.0, y_tv - 32.0), (x0 + 10.0, y_tv - 32.0)], closed=True, layer="VISIBLE_EDGES")
    scr.polyline([(x0 + 38.0, y_tv - 24.0), (x0 + 46.0, y_tv - 24.0), (x0 + 46.0, y_tv - 48.0), (x0 + 38.0, y_tv - 48.0)], closed=True, layer="VISIBLE_EDGES")

    # Side View
    scr.polyline([(x_sv, y_fv), (x_sv + D, y_fv), (x_sv + D, y_fv + H_base), (x_sv, y_fv + H_base)], closed=True, layer="VISIBLE_EDGES")
    scr.polyline([(x_sv, y_fv + H_base), (x_sv + D, y_fv + H_base), (x_sv + D, y_fv + H_tot), (x_sv + 16.0, y_fv + H_tot),
                  (x_sv, y_fv + 16.0)], closed=True, layer="VISIBLE_EDGES")

    scr.dim_note((x0, y_fv), (x0 + W, y_fv), "56", offset=-6.0)
    scr.dim_note((x0, y_tv), (x0, y_tv - D), "48", offset=-6.0)
    scr.text((x0 + 28.0, y_fv + H_tot + 10.0), "FRONT VIEW", height=3.0)
    scr.text((x0 + 28.0, y_tv - D - 10.0), "TOP VIEW", height=3.0)
    scr.text((x_sv + D * 0.5, y_fv + H_tot + 10.0), "SIDE VIEW", height=3.0)
    scr.save(OUT_DIR / "Q2_Stepped_Rib_Block_Orthographic.scr")
    return {
        "file": "Unit5_Ch2_Transformation_3D_to_2D/Q2_Stepped_Rib_Block_Orthographic.scr",
        "logic": "First Angle Projection of Q2 Stepped Rib Block: FV (56x32), TV (56x48), Side View (48x32).",
        "values": "W = 56 mm (18+20+18), D = 48 mm (16+32), Base H = 8 mm, Total H = 32 mm"
    }


def solve_q3_clevis_fork_bracket() -> Dict[str, str]:
    """
    Q3 (Page 8 middle): Total length 118, width 44 (R22 rounded end), base H=16,
    two clevis lugs (outer R20, hole dia 20, thickness 12 each, gap 12).
    """
    scr = AutoCADScript("Unit V Ch 2 Q3: 3D-to-2D Clevis Fork Bracket")
    L, W, H_base = 118.0, 44.0, 16.0
    R_lug, R_hole = 20.0, 10.0
    cy_lug = 40.0  # height of lug center above XY
    cx_lug = 22.0  # center x of lug from left end
    x0, y_fv, y_tv = 15.0, 10.0, -10.0
    x_vert = 150.0
    x_sv = x_vert + 15.0

    draw_orthographic_axes(scr, 5.0, x_sv + W + 20.0, x_vert, y_fv + cy_lug + R_lug + 20.0, y_tv - W - 20.0)

    # FV
    scr.polyline([(x0, y_fv), (x0 + L, y_fv), (x0 + L, y_fv + H_base), (x0, y_fv + H_base)], closed=True, layer="VISIBLE_EDGES")
    # Lug outer arc & vertical sides
    arc_pts = [(x0 + cx_lug + R_lug * math.cos(math.radians(a)), y_fv + cy_lug + R_lug * math.sin(math.radians(a))) for a in range(0, 181, 10)]
    scr.polyline(arc_pts, closed=False, layer="VISIBLE_EDGES")
    scr.line((x0 + cx_lug - R_lug, y_fv + H_base), (x0 + cx_lug - R_lug, y_fv + cy_lug), layer="VISIBLE_EDGES")
    scr.line((x0 + cx_lug + R_lug, y_fv + H_base), (x0 + cx_lug + R_lug, y_fv + cy_lug), layer="VISIBLE_EDGES")
    scr.circle((x0 + cx_lug, y_fv + cy_lug), R_hole, layer="VISIBLE_EDGES")
    # Slot in right base (hidden)
    scr.line((x0 + L - 34.0, y_fv), (x0 + L - 34.0, y_fv + H_base), layer="HIDDEN_LINES")
    scr.line((x0 + L - 10.0, y_fv), (x0 + L - 10.0, y_fv + H_base), layer="HIDDEN_LINES")

    # TV (left rectangle + right semicircle R=22)
    r_end = W * 0.5
    cx_end = x0 + L - r_end
    cy_tv = y_tv - r_end
    semi_tv = [(cx_end + r_end * math.cos(math.radians(a)), cy_tv + r_end * math.sin(math.radians(a))) for a in range(-90, 91, 10)]
    scr.polyline([(x0, y_tv), (cx_end, y_tv)] + list(reversed(semi_tv)) + [(cx_end, y_tv - W), (x0, y_tv - W)], closed=True, layer="VISIBLE_EDGES")
    # Two lugs in TV (thickness 12, gap 12, centered)
    for y_off in (-18.0, 6.0):
        scr.polyline([(x0 + cx_lug - R_lug, cy_tv + y_off), (x0 + cx_lug + R_lug, cy_tv + y_off),
                      (x0 + cx_lug + R_lug, cy_tv + y_off + 12.0), (x0 + cx_lug - R_lug, cy_tv + y_off + 12.0)], closed=True, layer="VISIBLE_EDGES")
        scr.line((x0 + cx_lug - R_hole, cy_tv + y_off), (x0 + cx_lug - R_hole, cy_tv + y_off + 12.0), layer="HIDDEN_LINES")
        scr.line((x0 + cx_lug + R_hole, cy_tv + y_off), (x0 + cx_lug + R_hole, cy_tv + y_off + 12.0), layer="HIDDEN_LINES")
    # Slot in TV (24 x 16)
    scr.polyline([(cx_end - 12.0, cy_tv - 8.0), (cx_end + 12.0, cy_tv - 8.0),
                  (cx_end + 12.0, cy_tv + 8.0), (cx_end - 12.0, cy_tv + 8.0)], closed=True, layer="VISIBLE_EDGES")

    # Side View
    scr.polyline([(x_sv, y_fv), (x_sv + W, y_fv), (x_sv + W, y_fv + H_base), (x_sv, y_fv + H_base)], closed=True, layer="VISIBLE_EDGES")
    for x_off in (4.0, 28.0):
        scr.polyline([(x_sv + x_off, y_fv + H_base), (x_sv + x_off + 12.0, y_fv + H_base),
                      (x_sv + x_off + 12.0, y_fv + cy_lug + R_lug), (x_sv + x_off, y_fv + cy_lug + R_lug)], closed=True, layer="VISIBLE_EDGES")
        scr.line((x_sv + x_off, y_fv + cy_lug - R_hole), (x_sv + x_off + 12.0, y_fv + cy_lug - R_hole), layer="HIDDEN_LINES")
        scr.line((x_sv + x_off, y_fv + cy_lug + R_hole), (x_sv + x_off + 12.0, y_fv + cy_lug + R_hole), layer="HIDDEN_LINES")

    scr.dim_note((x0, y_fv), (x0 + L, y_fv), "118", offset=-6.0)
    scr.dim_note((x0, y_tv), (x0, y_tv - W), "44", offset=-6.0)
    scr.text((x0 + L * 0.5, y_fv + cy_lug + R_lug + 10.0), "FRONT VIEW", height=3.0)
    scr.text((x0 + L * 0.5, y_tv - W - 10.0), "TOP VIEW", height=3.0)
    scr.text((x_sv + W * 0.5, y_fv + cy_lug + R_lug + 10.0), "SIDE VIEW", height=3.0)
    scr.save(OUT_DIR / "Q3_Clevis_Fork_Bracket_Orthographic.scr")
    return {
        "file": "Unit5_Ch2_Transformation_3D_to_2D/Q3_Clevis_Fork_Bracket_Orthographic.scr",
        "logic": "First Angle Projection of Q3 Clevis Fork Bracket: FV (118x60), TV (118x44 with R22 rounded end & 24x16 slot), Side View (44x60).",
        "values": "L = 118 mm, W = 44 mm, Base H = 16 mm, Lug R = 20 mm, Hole dia = 20 mm, Slot = 24x16 mm"
    }


def solve_q4_slotted_housing() -> Dict[str, str]:
    """
    Q4 (Page 8 bottom): Total W=100 (32+36+32), Total D=75 (50+25, or 12+63), Total H=75 (base 9, step 38, front boss 25).
    """
    scr = AutoCADScript("Unit V Ch 2 Q4: 3D-to-2D Slotted Housing")
    W, D, H = 100.0, 75.0, 75.0
    x0, y_fv, y_tv = 15.0, 10.0, -10.0
    x_vert = 135.0
    x_sv = x_vert + 15.0

    draw_orthographic_axes(scr, 5.0, x_sv + D + 20.0, x_vert, y_fv + H + 20.0, y_tv - D - 20.0)

    # FV
    scr.polyline([(x0, y_fv), (x0 + W, y_fv), (x0 + W, y_fv + 9.0), (x0, y_fv + 9.0)], closed=True, layer="VISIBLE_EDGES")
    scr.polyline([(x0, y_fv + 9.0), (x0, y_fv + H), (x0 + 32.0, y_fv + H), (x0 + 32.0, y_fv + H - 38.0),
                  (x0 + 68.0, y_fv + H - 38.0), (x0 + 68.0, y_fv + H), (x0 + W, y_fv + H), (x0 + W, y_fv + 9.0)], closed=False, layer="VISIBLE_EDGES")
    # Front boss on right (width 32, height 25 above base)
    scr.polyline([(x0 + 68.0, y_fv + 9.0), (x0 + 68.0, y_fv + 34.0), (x0 + W, y_fv + 34.0)], closed=False, layer="VISIBLE_EDGES")

    # TV
    scr.polyline([(x0, y_tv), (x0 + W, y_tv), (x0 + W, y_tv - D), (x0, y_tv - D)], closed=True, layer="VISIBLE_EDGES")
    # Back top wings (depth 25 from back)
    scr.line((x0, y_tv - 25.0), (x0 + W, y_tv - 25.0), layer="VISIBLE_EDGES")
    scr.line((x0 + 32.0, y_tv), (x0 + 32.0, y_tv - 50.0), layer="VISIBLE_EDGES")
    scr.line((x0 + 68.0, y_tv), (x0 + 68.0, y_tv - 50.0), layer="VISIBLE_EDGES")
    scr.line((x0 + 32.0, y_tv - 50.0), (x0 + 68.0, y_tv - 50.0), layer="VISIBLE_EDGES")

    # Side View
    scr.polyline([(x_sv, y_fv), (x_sv + D, y_fv), (x_sv + D, y_fv + 9.0), (x_sv, y_fv + 9.0)], closed=True, layer="VISIBLE_EDGES")
    scr.polyline([(x_sv, y_fv + 9.0), (x_sv, y_fv + H), (x_sv + 25.0, y_fv + H), (x_sv + 25.0, y_fv + H - 38.0),
                  (x_sv + 50.0, y_fv + H - 38.0), (x_sv + 50.0, y_fv + 34.0), (x_sv + D, y_fv + 34.0), (x_sv + D, y_fv + 9.0)], closed=False, layer="VISIBLE_EDGES")

    scr.dim_note((x0, y_fv), (x0 + W, y_fv), "100", offset=-6.0)
    scr.dim_note((x0, y_tv), (x0, y_tv - D), "75", offset=-6.0)
    scr.text((x0 + W * 0.5, y_fv + H + 10.0), "FRONT VIEW", height=3.0)
    scr.text((x0 + W * 0.5, y_tv - D - 10.0), "TOP VIEW", height=3.0)
    scr.text((x_sv + D * 0.5, y_fv + H + 10.0), "SIDE VIEW", height=3.0)
    scr.save(OUT_DIR / "Q4_Slotted_Housing_Orthographic.scr")
    return {
        "file": "Unit5_Ch2_Transformation_3D_to_2D/Q4_Slotted_Housing_Orthographic.scr",
        "logic": "First Angle Projection of Q4 Slotted Housing: FV (100x75), TV (100x75), Side View (75x75).",
        "values": "W = 100 mm, D = 75 mm (50+25), H = 75 mm, Base = 9 mm, Wings = 32 mm"
    }


def solve_q5_lug_base_plate() -> Dict[str, str]:
    """
    Q5 (Page 9): Length 56, Depth 32, Base H=8, two end lugs (width 16, thickness 8, H=20),
    central rectangular hole 16 x 12 (20 from left, 10 from back).
    """
    scr = AutoCADScript("Unit V Ch 2 Q5: 3D-to-2D Lug Base Plate")
    W, D, H_base, H_lug = 56.0, 32.0, 8.0, 20.0
    H_tot = H_base + H_lug  # 28 mm (or 20 mm total if measured from bottom; 20mm is shown on side of lug!)
    x0, y_fv, y_tv = 15.0, 10.0, -10.0
    x_vert = 90.0
    x_sv = x_vert + 15.0

    draw_orthographic_axes(scr, 5.0, x_sv + D + 20.0, x_vert, y_fv + H_tot + 20.0, y_tv - D - 20.0)

    # FV
    scr.polyline([(x0, y_fv), (x0 + W, y_fv), (x0 + W, y_fv + H_base), (x0, y_fv + H_base)], closed=True, layer="VISIBLE_EDGES")
    scr.polyline([(x0, y_fv + H_base), (x0 + 8.0, y_fv + H_base), (x0 + 8.0, y_fv + H_tot), (x0, y_fv + H_tot)], closed=True, layer="VISIBLE_EDGES")
    scr.polyline([(x0 + W - 8.0, y_fv + H_base), (x0 + W, y_fv + H_base), (x0 + W, y_fv + H_tot), (x0 + W - 8.0, y_fv + H_tot)], closed=True, layer="VISIBLE_EDGES")
    # Hidden hole (x from 20 to 36)
    scr.line((x0 + 20.0, y_fv), (x0 + 20.0, y_fv + H_base), layer="HIDDEN_LINES")
    scr.line((x0 + 36.0, y_fv), (x0 + 36.0, y_fv + H_base), layer="HIDDEN_LINES")

    # TV
    scr.polyline([(x0, y_tv), (x0 + W, y_tv), (x0 + W, y_tv - D), (x0, y_tv - D)], closed=True, layer="VISIBLE_EDGES")
    # Left lug (back-left: 8 x 16) and Right lug (front-right: 8 x 16)
    scr.polyline([(x0, y_tv), (x0 + 8.0, y_tv), (x0 + 8.0, y_tv - 16.0), (x0, y_tv - 16.0)], closed=True, layer="VISIBLE_EDGES")
    scr.polyline([(x0 + W - 8.0, y_tv - 16.0), (x0 + W, y_tv - 16.0), (x0 + W, y_tv - D), (x0 + W - 8.0, y_tv - D)], closed=True, layer="VISIBLE_EDGES")
    # Central hole 16 x 12 (20 from left, 10 from back)
    scr.polyline([(x0 + 20.0, y_tv - 10.0), (x0 + 36.0, y_tv - 10.0),
                  (x0 + 36.0, y_tv - 22.0), (x0 + 20.0, y_tv - 22.0)], closed=True, layer="VISIBLE_EDGES")

    # Side View
    scr.polyline([(x_sv, y_fv), (x_sv + D, y_fv), (x_sv + D, y_fv + H_base), (x_sv, y_fv + H_base)], closed=True, layer="VISIBLE_EDGES")
    scr.polyline([(x_sv, y_fv + H_base), (x_sv + 16.0, y_fv + H_base), (x_sv + 16.0, y_fv + H_tot), (x_sv, y_fv + H_tot)], closed=True, layer="VISIBLE_EDGES")
    scr.polyline([(x_sv + 16.0, y_fv + H_base), (x_sv + D, y_fv + H_base), (x_sv + D, y_fv + H_tot), (x_sv + 16.0, y_fv + H_tot)], closed=True, layer="VISIBLE_EDGES")
    scr.line((x_sv + 10.0, y_fv), (x_sv + 10.0, y_fv + H_base), layer="HIDDEN_LINES")
    scr.line((x_sv + 22.0, y_fv), (x_sv + 22.0, y_fv + H_base), layer="HIDDEN_LINES")

    scr.dim_note((x0, y_fv), (x0 + W, y_fv), "56", offset=-6.0)
    scr.dim_note((x0, y_tv), (x0, y_tv - D), "32", offset=-6.0)
    scr.text((x0 + W * 0.5, y_fv + H_tot + 10.0), "FRONT VIEW", height=3.0)
    scr.text((x0 + W * 0.5, y_tv - D - 10.0), "TOP VIEW", height=3.0)
    scr.text((x_sv + D * 0.5, y_fv + H_tot + 10.0), "SIDE VIEW", height=3.0)
    scr.save(OUT_DIR / "Q5_Lug_Base_Plate_Orthographic.scr")
    return {
        "file": "Unit5_Ch2_Transformation_3D_to_2D/Q5_Lug_Base_Plate_Orthographic.scr",
        "logic": "First Angle Projection of Q5 Lug Base Plate: FV (56x28), TV (56x32 with 16x12 through-hole), Side View (32x28).",
        "values": "W = 56 mm, D = 32 mm, Base = 8 mm, Lugs = 16x8x20 mm, Hole = 16x12 mm"
    }


def run_all() -> List[Dict[str, str]]:
    return [
        solve_q1_cradle_block(),
        solve_q2_stepped_rib_block(),
        solve_q3_clevis_fork_bracket(),
        solve_q4_slotted_housing(),
        solve_q5_lug_base_plate(),
    ]


if __name__ == "__main__":
    for r in run_all():
        print(f"Generated {r['file']}: {r['values']}")
