"""
Inject full verbatim question text (from the EG Question Bank PDF) + chapter header
as a clean framed text block above the drawing in every .scr file, then re-verify.
"""

import re
import textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parent
COORD_RE = re.compile(r"^(-?\d+(?:\.\d+)?),(-?\d+(?:\.\d+)?)$")

QUESTIONS: dict[str, tuple[str, str]] = {
    # Unit III Ch II
    "Unit3_Ch2_Projections_of_Solids/Q1_Pentagonal_Prism.scr": (
        "UNIT-III CH-II Q1: Projections of Solids",
        "Draw the projections of a pentagonal prism, base 25mm side and axis 50mm long, resting on one of its rectangular faces on the HP, with the axis inclined at 45 deg to the VP."
    ),
    "Unit3_Ch2_Projections_of_Solids/Q2_Cylinder.scr": (
        "UNIT-III CH-II Q2: Projections of Solids",
        "Draw the projections of the cylinder 75mm diameter and 100mm long, lying on the ground with its axis inclined at 30 deg to the VP and parallel to the ground."
    ),
    "Unit3_Ch2_Projections_of_Solids/Q3_Hexagonal_Pyramid.scr": (
        "UNIT-III CH-II Q3: Projections of Solids",
        "A hexagonal pyramid, base 25mm side and axis 50mm long, has an edge of its base on the ground. Its axis is inclined at 30 deg to the ground and parallel to the VP. Draw its projections."
    ),
    "Unit3_Ch2_Projections_of_Solids/Q4_Cone_Axis_30_HP.scr": (
        "UNIT-III CH-II Q4: Projections of Solids",
        "Draw the projections of a cone, base 50mm diameter and axis 60mm long is resting on a point on its base circle with its axis inclined at 30 deg to H.P."
    ),
    "Unit3_Ch2_Projections_of_Solids/Q5_Cone_On_Generator.scr": (
        "UNIT-III CH-II Q5: Projections of Solids",
        "Draw the projections of a cone, base 50mm diameter and axis 60mm long, lying on the HP on one of its generators with the axis parallel to VP."
    ),
    "Unit3_Ch2_Projections_of_Solids/Q6_Pentagonal_Pyramid_Face_HP.scr": (
        "UNIT-III CH-II Q6: Projections of Solids",
        "Draw the projections of a pentagonal pyramid base 25mm side and axis 50mm long lying on one of its triangular faces on the ground."
    ),
    "Unit3_Ch2_Projections_of_Solids/Q7_Pentagonal_Pyramid_Slant_Edge_HP.scr": (
        "UNIT-III CH-II Q7: Projections of Solids",
        "Draw the projections of a pentagonal pyramid base 25mm side and axis 50mm long lying on one slant edge on the ground."
    ),

    # Unit IV Ch I
    "Unit4_Ch1_Sections_of_Solids/Q1_Square_Pyramid_Equally_Inclined_Horiz_Section.scr": (
        "UNIT-IV CH-I Q1: Sections of Solids",
        "A square pyramid having base edge 30 mm axis height 50mm long is resting on its base on the ground with all faces equally inclined to VP. It is cut by a section plane parallel to the H.P and bisect the axis of the pyramid. Draw sectional top view of the section."
    ),
    "Unit4_Ch1_Sections_of_Solids/Q2_Square_Pyramid_Edge_Parallel_Horiz_Section.scr": (
        "UNIT-IV CH-I Q2: Sections of Solids",
        "A square pyramid having base edge 30 mm axis height 50mm long is resting on its base on the ground with one edge parallel or perpendicular to V.P. It is cut by a section plane parallel to the H.P and bisect the axis of the pyramid. Draw sectional top view of the section."
    ),
    "Unit4_Ch1_Sections_of_Solids/Q3_Square_Pyramid_Equally_Inclined_45_Section.scr": (
        "UNIT-IV CH-I Q3: Sections of Solids",
        "A square pyramid having base edge 30 mm axis height 50mm long is resting on its base on the ground with all faces equally inclined to VP. It is cut by a section plane at an angle 45 deg to the H.P and bisect the axis of the pyramid. Draw sectional top view and true shape of the section."
    ),
    "Unit4_Ch1_Sections_of_Solids/Q4_Square_Pyramid_Edge_Parallel_45_Section.scr": (
        "UNIT-IV CH-I Q4: Sections of Solids",
        "A square pyramid having base edge 30 mm axis height 50mm long is resting on its base on the ground with one edge parallel or perpendicular to V.P. It is cut by a section plane at an angle 45 deg to the H.P and bisect the axis of the pyramid. Draw sectional top view and true shape of the section."
    ),
    "Unit4_Ch1_Sections_of_Solids/Q5_Cone_45_Section.scr": (
        "UNIT-IV CH-I Q5: Sections of Solids",
        "A cone base diameter 50mm axis height 60mm long is resting on its base on the ground. It is cut by section plane perpendicular to V.P and bisect the axis of cone at an angle 45 deg to the HP. Draw sectional top view and true shape of the section."
    ),
    "Unit4_Ch1_Sections_of_Solids/Q6_Hexagonal_Prism_Parallel_45_Section.scr": (
        "UNIT-IV CH-I Q6: Sections of Solids",
        "A Hexagonal prism base edge 30 mm axis height 60 mm long is resting on its base on the ground with one edge parallel to VP. It is cut by a section plane perpendicular to VP and bisect the axis of prism at an angle 45 deg to the HP. Draw sectional top view and true shape of the section."
    ),
    "Unit4_Ch1_Sections_of_Solids/Q7_Hexagonal_Prism_Perp_45_Section.scr": (
        "UNIT-IV CH-I Q7: Sections of Solids",
        "A Hexagonal prism base edge 30 mm axis height 60 mm long is resting on its base on the ground with one edge perpendicular to VP. It is cut by a section plane perpendicular to VP and bisect the axis of prism at an angle 45 deg to the HP. Draw sectional top view and true shape of the section."
    ),
    "Unit4_Ch1_Sections_of_Solids/Q8_Cylinder_45_Section.scr": (
        "UNIT-IV CH-I Q8: Sections of Solids",
        "A cylinder base diameter 50 mm axis height 60 mm long is resting on its base on the ground. It is cut by a section plane perpendicular to VP and bisect the axis of cylinder at an angle of 45 deg to HP. Draw sectional top view and true shape of the section."
    ),

    # Unit IV Ch II
    "Unit4_Ch2_Development_of_Surfaces/Q1_Dev_Square_Pyramid_Equally_Inclined_Horiz_Section.scr": (
        "UNIT-IV CH-II Q1: Development of Surfaces",
        "A square pyramid having base edge 30 mm axis height 50mm long is resting on its base on the ground with all faces equally inclined to VP. It is cut by a section plane parallel to the H.P and bisect the axis of the pyramid. Develop the Lateral surface of the Pyramid."
    ),
    "Unit4_Ch2_Development_of_Surfaces/Q2_Dev_Square_Pyramid_Edge_Parallel_Horiz_Section.scr": (
        "UNIT-IV CH-II Q2: Development of Surfaces",
        "A square pyramid having base edge 30 mm axis height 50mm long is resting on its base on the ground with one edge parallel or perpendicular to V.P. It is cut by a section plane parallel to the H.P and bisect the axis of the pyramid. Develop the Lateral surface of the Pyramid."
    ),
    "Unit4_Ch2_Development_of_Surfaces/Q3_Dev_Square_Pyramid_Equally_Inclined_45_Section.scr": (
        "UNIT-IV CH-II Q3: Development of Surfaces",
        "A square pyramid having base edge 30 mm axis height 50mm long is resting on its base on the ground with all faces equally inclined to VP. It is cut by a section plane at an angle 45 deg to the H.P and bisect the axis of the pyramid. Develop the Lateral surface of the Pyramid."
    ),
    "Unit4_Ch2_Development_of_Surfaces/Q4_Dev_Square_Pyramid_Edge_Parallel_45_Section.scr": (
        "UNIT-IV CH-II Q4: Development of Surfaces",
        "A square pyramid having base edge 30 mm axis height 50mm long is resting on its base on the ground with one edge parallel or perpendicular to V.P. It is cut by a section plane at an angle 45 deg to the H.P and bisect the axis of the pyramid. Develop the Lateral surface of the Pyramid."
    ),
    "Unit4_Ch2_Development_of_Surfaces/Q5_Dev_Cone_45_Section.scr": (
        "UNIT-IV CH-II Q5: Development of Surfaces",
        "A cone base diameter 50mm axis height 60mm long is resting on its base on the ground. It is cut by section plane perpendicular to V.P and bisect the axis of cone at an angle 45 deg to the HP. Develop the Lateral surface of the cone."
    ),
    "Unit4_Ch2_Development_of_Surfaces/Q6_Dev_Hex_Prism_Parallel_45.scr": (
        "UNIT-IV CH-II Q6: Development of Surfaces",
        "A Hexagonal prism base edge 30 mm axis height 60 mm long is resting on its base on the ground with one edge parallel to VP. It is cut by a section plane perpendicular to VP and bisect the axis of prism at an angle 45 deg to the HP. Develop the Lateral surface of the prism."
    ),
    "Unit4_Ch2_Development_of_Surfaces/Q7_Dev_Hex_Prism_Perp_45.scr": (
        "UNIT-IV CH-II Q7: Development of Surfaces",
        "A Hexagonal prism base edge 30 mm axis height 60 mm long is resting on its base on the ground with one edge perpendicular to VP. It is cut by a section plane perpendicular to VP and bisect the axis of prism at an angle 45 deg to the HP. Develop the Lateral surface of the prism."
    ),
    "Unit4_Ch2_Development_of_Surfaces/Q8_Dev_Cylinder_45_Section.scr": (
        "UNIT-IV CH-II Q8: Development of Surfaces",
        "A cylinder base diameter 50 mm axis height 60 mm long is resting on its base on the ground. It is cut by a section plane perpendicular to VP and bisect the axis of cylinder at an angle of 45 deg to HP. Develop the Lateral surface of the cylinder."
    ),

    # Unit V Ch I
    "Unit5_Ch1_Isometric_Projections/Q1_Cone_Isometric_View_Vertical.scr": (
        "UNIT-V CH-I Q1: Isometric Projections",
        "A cone base diameter 50 mm axis height 60 mm long. Draw Isometric view (1:1 scale) when the axis is vertical in position."
    ),
    "Unit5_Ch1_Isometric_Projections/Q2_Cone_Isometric_Projection_Horizontal.scr": (
        "UNIT-V CH-I Q2: Isometric Projections",
        "A cone base diameter 50 mm axis height 60 mm long. Draw Isometric Projection (0.8165 scale) when the axis is horizontal in position."
    ),
    "Unit5_Ch1_Isometric_Projections/Q3_Pentagonal_Pyramid_Iso_View_Vertical.scr": (
        "UNIT-V CH-I Q3: Isometric Projections",
        "A Pentagonal pyramid base edge 30 mm axis height 60 mm long. Draw isometric view (1:1 scale) when the axis is vertical in position."
    ),
    "Unit5_Ch1_Isometric_Projections/Q4_Pentagonal_Pyramid_Iso_Proj_Horizontal.scr": (
        "UNIT-V CH-I Q4: Isometric Projections",
        "A Pentagonal pyramid base edge 30 mm axis height 60 mm long. Draw Isometric Projection (0.8165 scale) when the axis is horizontal in position."
    ),
    "Unit5_Ch1_Isometric_Projections/Q5_Cylinder_Isometric_View_Vertical.scr": (
        "UNIT-V CH-I Q5: Isometric Projections",
        "A cylinder base dia 50 mm axis height 60 mm long. Draw isometric view (1:1 scale) when the axis is vertical in position."
    ),
    "Unit5_Ch1_Isometric_Projections/Q6_Cylinder_Isometric_Projection_Horizontal.scr": (
        "UNIT-V CH-I Q6: Isometric Projections",
        "A cylinder base dia 50 mm axis height 60 mm long. Draw Isometric Projection (0.8165 scale) when the axis is horizontal in position."
    ),
    "Unit5_Ch1_Isometric_Projections/Q7_Frustum_Square_Pyramid_Sphere_Iso_View.scr": (
        "UNIT-V CH-I Q7: Isometric Projections",
        "A frustum of square pyramid base edge 50 mm axis height 60 mm long and top edge 30 mm, a sphere having radius 10 mm located centrally on and above it. Draw isometric view (1:1 scale) of given solids."
    ),
    "Unit5_Ch1_Isometric_Projections/Q8_Frustum_Cone_Sphere_Iso_View.scr": (
        "UNIT-V CH-I Q8: Isometric Projections",
        "A frustum of cone base diameter 50 mm axis height 60 mm long and top diameter 30 mm, a sphere having radius 10 mm located centrally on and above it. Draw isometric view (1:1 scale) of given solids."
    ),

    # Unit V Ch II
    "Unit5_Ch2_Transformation_3D_to_2D/Q1_Cradle_Block_Orthographic.scr": (
        "UNIT-V CH-II Q1: Transformation of Projections (3D-2D)",
        "Draw the Front View, Top View and Left Hand Side View for the Cradle Block part (Base 75x52x9, Cradle R_in=15, R_out=22, Center H=49)."
    ),
    "Unit5_Ch2_Transformation_3D_to_2D/Q2_Stepped_Rib_Block_Orthographic.scr": (
        "UNIT-V CH-II Q2: Transformation of Projections (3D-2D)",
        "Draw the Front View, Top View and Side View for the Stepped Rib Block part (W=56, D=48, Base H=8, Total H=32)."
    ),
    "Unit5_Ch2_Transformation_3D_to_2D/Q3_Clevis_Fork_Bracket_Orthographic.scr": (
        "UNIT-V CH-II Q3: Transformation of Projections (3D-2D)",
        "Draw the Front View, Top View and Side View for the Clevis Fork Bracket part (L=118, W=44, Base H=16, Lug R=20, Hole Dia=20, Slot=24x16)."
    ),
    "Unit5_Ch2_Transformation_3D_to_2D/Q4_Slotted_Housing_Orthographic.scr": (
        "UNIT-V CH-II Q4: Transformation of Projections (3D-2D)",
        "Draw the Front View, Top View and Side View for the Slotted Housing part (W=100, D=75, H=75, Base=9, Wings=32)."
    ),
    "Unit5_Ch2_Transformation_3D_to_2D/Q5_Lug_Base_Plate_Orthographic.scr": (
        "UNIT-V CH-II Q5: Transformation of Projections (3D-2D)",
        "Draw the Front View, Top View and Side View for the Lug Base Plate part (W=56, D=32, Base=8, Lugs=16x8x20, Hole=16x12)."
    ),
}


def find_bbox(lines: list[str]) -> tuple[float, float, float, float]:
    xs: list[float] = []
    ys: list[float] = []
    for line in lines:
        m = COORD_RE.match(line.strip())
        if m:
            xs.append(float(m.group(1)))
            ys.append(float(m.group(2)))
    if not xs:
        return (0.0, 0.0, 100.0, 100.0)
    return (min(xs), min(ys), max(xs), max(ys))


def main() -> None:
    updated = 0
    for rel_path, (header, question) in QUESTIONS.items():
        scr_path = ROOT / rel_path
        raw = scr_path.read_text(encoding="utf-8")
        # Remove any previous injected question block if re-run
        marker = "; --- INTEGRATED QUESTION BLOCK ---"
        if marker in raw:
            before, after = raw.split(marker, 1)
            end_marker = "; --- END QUESTION BLOCK ---"
            if end_marker in after:
                _, tail = after.split(end_marker, 1)
                raw = before.rstrip("\n") + "\n" + tail.lstrip("\n")

        lines = raw.splitlines()
        # Strip trailing ZOOM E / OSMODE 4133 / blanks to re-append cleanly
        while lines and lines[-1].strip() in ("", "ZOOM E", "OSMODE 4133"):
            lines.pop()

        x_min, _, x_max, y_max = find_bbox(lines)
        wrapped = textwrap.wrap(question, width=78)
        all_text = [header] + wrapped

        text_h = 3.2
        line_gap = 5.4
        box_pad_x = 4.0
        box_pad_y = 4.0
        # Place box cleanly above the highest drawing element
        box_bottom = y_max + 14.0
        box_top = box_bottom + box_pad_y * 2 + (len(all_text) - 1) * line_gap + text_h
        box_left = x_min
        box_right = max(x_max, x_min + 175.0)

        inject: list[str] = [
            marker,
            "CLAYER PROJECTORS_CONSTR",
            "PLINE",
            f"{box_left:.2f},{box_bottom:.2f}",
            f"{box_right:.2f},{box_bottom:.2f}",
            f"{box_right:.2f},{box_top:.2f}",
            f"{box_left:.2f},{box_top:.2f}",
            "C",
            "CLAYER DIMENSIONS_TEXT",
        ]

        y_cur = box_top - box_pad_y - text_h * 0.5
        for idx, tline in enumerate(all_text):
            h = 3.6 if idx == 0 else text_h
            inject.extend([
                "TEXT",
                "J",
                "ML",
                f"{box_left + box_pad_x:.2f},{y_cur:.2f}",
                f"{h:.2f}",
                "0",
                tline,
            ])
            y_cur -= line_gap

        inject.append("; --- END QUESTION BLOCK ---")
        inject.extend(["ZOOM E", "OSMODE 4133", ""])

        scr_path.write_text("\n".join(lines + inject), encoding="utf-8")
        updated += 1

    print(f"Injected integrated questions into {updated} .scr files.")


if __name__ == "__main__":
    main()
