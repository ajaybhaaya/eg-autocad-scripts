# Engineering Graphics AutoCAD Script (`.scr`) Verification Index

> **Live Web Portal:** [eg-autocad-exam-portal.netlify.app](https://eg-autocad-exam-portal.netlify.app) · [Netlify Dashboard](https://app.netlify.com/projects/eg-autocad-exam-portal)

Interactive web portal (`eg-portal/`) and verified AutoCAD `.scr` script generators generated from `25-26 LATEST EG UNIT WISE QUESTION BANK (1).pdf` (Unit III Ch II through Unit V Ch II).

## Drafting & Script Standards
- **Projection Method:** First Angle Projection (Front View above `XY`, Top View below `XY`, Side View to the right of Front View).
- **Units & Snaps:** Millimeters (`INSUNITS 4`, `-UNITS` Decimal), `OSMODE 0` at start, `ZOOM E` and `OSMODE 4133` at end.
- **Layers:** `XY_LINE` (White, 0.50 mm), `VISIBLE_EDGES` (Cyan, 0.35 mm), `HIDDEN_LINES` (Yellow, `HIDDEN`), `AXIS_CENTER` (Red, `CENTER`), `PROJECTORS_CONSTR` (Gray, 0.13 mm), `DIMENSIONS_TEXT` (Green, `EG_TEXT`).
- **Isometric Convention (Unit V Ch I):** **Isometric View** uses true scale `1:1`; **Isometric Projection** uses isometric scale `sqrt(2/3) = 0.8165`.

## UNIT-III, CHAPTER - II: PROJECTIONS OF SOLIDS (Q1–Q7)

| # | Script File | Construction Logic | Key Calculated Values |
|---|---|---|---|
| Q1 | `Unit3_Ch2_Projections_of_Solids/Q1_Pentagonal_Prism.scr` | Stage 1: Axis perp to VP, bottom rectangular face on HP (FV=pentagon, TV=rectangle). Stage 2: Rotate TV by 45 deg to XY, project up to FV. | Base side = 25 mm, Axis = 50 mm, Circumradius R = 21.27 mm, Pentagon height = 38.47 mm, Axis incl. to VP = 45 deg |
| Q2 | `Unit3_Ch2_Projections_of_Solids/Q2_Cylinder.scr` | Stage 1: Axis perp to VP, lying on HP (FV=circle dia 75, TV=rectangle 100x75). Stage 2: Rotate TV 30 deg to XY, project up to FV ellipses. | Diameter = 75 mm, Axis = 100 mm, Ellipse major axis = 75.00 mm, minor axis = 64.95 mm |
| Q3 | `Unit3_Ch2_Projections_of_Solids/Q3_Hexagonal_Pyramid.scr` | Stage 1: Base on HP with one edge perp to VP (TV=hexagon, FV=triangle). Stage 2: Tilt FV so axis is 30 deg to XY (base 60 deg to XY), project down to TV. | Base side = 25 mm, Axis = 50 mm, Base incl. to HP = 60 deg, Apex height above HP = 43.75 mm |
| Q4 | `Unit3_Ch2_Projections_of_Solids/Q4_Cone_Axis_30_HP.scr` | Stage 1: Cone base on HP. Stage 2: Tilt FV so axis is 30 deg to XY (base 60 deg to XY), project down to TV ellipse with exact tangent generators. | Diameter = 50 mm, Axis = 60 mm, Base incl. = 60 deg, TV ellipse rx = 12.50 mm, ry = 25.00 mm |
| Q5 | `Unit3_Ch2_Projections_of_Solids/Q5_Cone_On_Generator.scr` | Stage 1: Cone base on HP. Stage 2: Tilt FV so extreme slant generator lies flat on XY, project down to TV ellipse. | Semi-vertical angle = 22.62 deg, Base incl. = 67.38 deg, Slant height = 65.00 mm |
| Q6 | `Unit3_Ch2_Projections_of_Solids/Q6_Pentagonal_Pyramid_Face_HP.scr` | Stage 1: Base on HP with one edge perp to VP (rightmost face appears as edge view in FV). Stage 2: Tilt FV so rightmost face lies on XY, project down to TV. | Base side = 25 mm, Axis = 50 mm, Face angle to base = 71.01 deg |
| Q7 | `Unit3_Ch2_Projections_of_Solids/Q7_Pentagonal_Pyramid_Slant_Edge_HP.scr` | Stage 1: Base on HP with one corner pointing right (rightmost slant edge is true length in FV). Stage 2: Tilt FV so rightmost slant edge lies on XY, project down to TV. | Base side = 25 mm, Axis = 50 mm, True slant edge length = 54.33 mm, Slant edge angle to base = 66.96 deg |

## UNIT-IV, CHAPTER - I: SECTIONS OF SOLIDS (Q1–Q8)

| # | Script File | Construction Logic | Key Calculated Values |
|---|---|---|---|
| Q1 | `Unit4_Ch1_Sections_of_Solids/Q1_Square_Pyramid_Equally_Inclined_Horiz_Section.scr` | Square pyramid (all faces equally inclined to VP) cut by horizontal section plane at y = 25 mm. Sectional TV is a concentric square of half size. | Base edge = 30 mm, Axis = 50 mm, Cut height = 25 mm, Section square side = 15.00 mm |
| Q2 | `Unit4_Ch1_Sections_of_Solids/Q2_Square_Pyramid_Edge_Parallel_Horiz_Section.scr` | Square pyramid (one edge parallel/perp to VP) cut by horizontal section plane at y = 25 mm. Sectional TV is a concentric square of half size. | Base edge = 30 mm, Axis = 50 mm, Cut height = 25 mm, Section square side = 15.00 mm |
| Q3 | `Unit4_Ch1_Sections_of_Solids/Q3_Square_Pyramid_Equally_Inclined_45_Section.scr` | Square pyramid (all faces equally inclined to VP) cut by 45-deg plane bisecting axis. Intersections projected to TV and perpendicularly to auxiliary X1Y1 for True Shape. | Base edge = 30 mm, Axis = 50 mm, Section plane = 45 deg at y = 25 mm |
| Q4 | `Unit4_Ch1_Sections_of_Solids/Q4_Square_Pyramid_Edge_Parallel_45_Section.scr` | Square pyramid (one edge parallel/perp to VP) cut by 45-deg plane bisecting axis. Intersections projected to TV and perpendicularly to auxiliary X1Y1 for True Shape. | Base edge = 30 mm, Axis = 50 mm, Section plane = 45 deg at y = 25 mm |
| Q5 | `Unit4_Ch1_Sections_of_Solids/Q5_Cone_45_Section.scr` | Cone divided into 24 generators; each generator intersected with 45-deg section plane at y = 30 mm, projected to TV and X1Y1 for True Shape ellipse. | Base dia = 50 mm, Axis = 60 mm, True shape major axis = 42.78 mm |
| Q6 | `Unit4_Ch1_Sections_of_Solids/Q6_Hexagonal_Prism_Parallel_45_Section.scr` | Hexagonal prism (one edge parallel to VP) cut by 45-deg plane bisecting 60mm axis. Sectional TV is the full hexagon; True Shape projected onto X1Y1. | Base edge = 30 mm, Axis = 60 mm, Cut height = 30 mm at axis |
| Q7 | `Unit4_Ch1_Sections_of_Solids/Q7_Hexagonal_Prism_Perp_45_Section.scr` | Hexagonal prism (one edge perpendicular to VP) cut by 45-deg plane bisecting 60mm axis. Sectional TV is the full hexagon; True Shape projected onto X1Y1. | Base edge = 30 mm, Axis = 60 mm, Cut height = 30 mm at axis |
| Q8 | `Unit4_Ch1_Sections_of_Solids/Q8_Cylinder_45_Section.scr` | Cylinder cut by 45-deg plane bisecting 60mm axis. Sectional TV is a 50mm circle; True Shape is an ellipse. | Diameter = 50 mm, Axis = 60 mm, True shape major axis = 70.71 mm, minor axis = 50.00 mm |

## UNIT-IV, CHAPTER - II: DEVELOPMENT OF SURFACES (Q1–Q8)

| # | Script File | Construction Logic | Key Calculated Values |
|---|---|---|---|
| Q1 | `Unit4_Ch2_Development_of_Surfaces/Q1_Dev_Square_Pyramid_Equally_Inclined_Horiz_Section.scr` | Radial-line development of square pyramid (equally inclined to VP, Horizontal Section). True slant edge L = sqrt(R^2 + H^2). Cut distances (1-t)*L stepped along each slant edge. | Base edge = 30 mm, Axis = 50 mm, True slant edge L = 54.31 mm, Total sector angle = 128.26 deg |
| Q2 | `Unit4_Ch2_Development_of_Surfaces/Q2_Dev_Square_Pyramid_Edge_Parallel_Horiz_Section.scr` | Radial-line development of square pyramid (edge parallel/perp to VP, Horizontal Section). True slant edge L = sqrt(R^2 + H^2). Cut distances (1-t)*L stepped along each slant edge. | Base edge = 30 mm, Axis = 50 mm, True slant edge L = 54.31 mm, Total sector angle = 128.26 deg |
| Q3 | `Unit4_Ch2_Development_of_Surfaces/Q3_Dev_Square_Pyramid_Equally_Inclined_45_Section.scr` | Radial-line development of square pyramid (equally inclined to VP, 45 deg Section). True slant edge L = sqrt(R^2 + H^2). Cut distances (1-t)*L stepped along each slant edge. | Base edge = 30 mm, Axis = 50 mm, True slant edge L = 54.31 mm, Total sector angle = 128.26 deg |
| Q4 | `Unit4_Ch2_Development_of_Surfaces/Q4_Dev_Square_Pyramid_Edge_Parallel_45_Section.scr` | Radial-line development of square pyramid (edge parallel/perp to VP, 45 deg Section). True slant edge L = sqrt(R^2 + H^2). Cut distances (1-t)*L stepped along each slant edge. | Base edge = 30 mm, Axis = 50 mm, True slant edge L = 54.31 mm, Total sector angle = 128.26 deg |
| Q5 | `Unit4_Ch2_Development_of_Surfaces/Q5_Dev_Cone_45_Section.scr` | Radial-line sector development of cone. Sector angle theta = (R/L)*360. Cut curve plotted using (1-t)*L along 24 generators. | R = 25 mm, H = 60 mm, Slant L = 65.00 mm, Sector angle theta = 138.46 deg |
| Q6 | `Unit4_Ch2_Development_of_Surfaces/Q6_Dev_Hex_Prism_Parallel_45.scr` | Parallel-line development of hexagonal prism (one edge parallel to VP). 6 panels of width 30 mm (total 180 mm), cut heights transferred horizontally from FV. | Stretch-out = 180.00 mm, Height = 60.00 mm, Cut heights = [60.0, 45.0, 15.0, -0.0, 15.0, 45.0] |
| Q7 | `Unit4_Ch2_Development_of_Surfaces/Q7_Dev_Hex_Prism_Perp_45.scr` | Parallel-line development of hexagonal prism (one edge perpendicular to VP). 6 panels of width 30 mm (total 180 mm), cut heights transferred horizontally from FV. | Stretch-out = 180.00 mm, Height = 60.00 mm, Cut heights = [55.98, 30.0, 4.02, 4.02, 30.0, 55.98] |
| Q8 | `Unit4_Ch2_Development_of_Surfaces/Q8_Dev_Cylinder_45_Section.scr` | Parallel-line development of cylinder. Stretch-out length = pi*D = 157.08 mm divided into 24 strips, cut curve is a full-period sinusoid. | Stretch-out = 157.08 mm, Min cut height = 5.00 mm, Max cut height = 55.00 mm |

## UNIT-V, CHAPTER - I: ISOMETRIC PROJECTIONS (Q1–Q8)

| # | Script File | Construction Logic | Key Calculated Values |
|---|---|---|---|
| Q1 | `Unit5_Ch1_Isometric_Projections/Q1_Cone_Isometric_View_Vertical.scr` | Isometric View (scale 1:1). Base circle (dia 50) constructed in XY isometric rhombus at z=0, apex at z=60, tangent generators drawn to extreme ellipse points. | Scale = 1.0000 (Isometric View), Base dia = 50 mm, Axis = 60 mm |
| Q2 | `Unit5_Ch1_Isometric_Projections/Q2_Cone_Isometric_Projection_Horizontal.scr` | Isometric Projection (scale 0.8165). Base circle in YZ isometric rhombus at x=0, horizontal axis along +X to apex at x=60. | Scale = 0.8165 (Isometric Projection), Iso axis = 48.99 mm, Iso dia = 40.82 mm |
| Q3 | `Unit5_Ch1_Isometric_Projections/Q3_Pentagonal_Pyramid_Iso_View_Vertical.scr` | Isometric View (scale 1:1). Pentagon enclosed in bounding rectangle, corners transferred by offset coordinates onto XY plane, apex at z=60. | Scale = 1.0000, Base edge = 30 mm, Axis = 60 mm, Bounding box = 48.54 x 46.17 mm |
| Q4 | `Unit5_Ch1_Isometric_Projections/Q4_Pentagonal_Pyramid_Iso_Proj_Horizontal.scr` | Isometric Projection (scale 0.8165). Pentagon enclosed in YZ bounding box at x=0, horizontal axis along +X to apex at x=60. | Scale = 0.8165, Iso base edge = 24.49 mm, Iso axis = 48.99 mm |
| Q5 | `Unit5_Ch1_Isometric_Projections/Q5_Cylinder_Isometric_View_Vertical.scr` | Isometric View (scale 1:1). Top and bottom ellipses at z=60 and z=0 connected by extreme vertical tangent generators. | Scale = 1.0000, Diameter = 50 mm, Axis = 60 mm |
| Q6 | `Unit5_Ch1_Isometric_Projections/Q6_Cylinder_Isometric_Projection_Horizontal.scr` | Isometric Projection (scale 0.8165). Two YZ ellipses at x=0 and x=60 connected by 30-deg tangent generators. | Scale = 0.8165, Iso dia = 40.82 mm, Iso axis = 48.99 mm |
| Q7 | `Unit5_Ch1_Isometric_Projections/Q7_Frustum_Square_Pyramid_Sphere_Iso_View.scr` | Isometric View (scale 1:1). Base 50x50 at z=0, top 30x30 at z=60, sphere center at z=70 with apparent Isometric View radius R/0.8165 = 12.25 mm. | Scale = 1.0000, Base = 50 mm, Top = 30 mm, H = 60 mm, Sphere apparent R = 12.25 mm |
| Q8 | `Unit5_Ch1_Isometric_Projections/Q8_Frustum_Cone_Sphere_Iso_View.scr` | Isometric View (scale 1:1). Bottom ellipse D50 at z=0, top ellipse D30 at z=60, sphere center at z=70 with apparent radius 12.25 mm. | Scale = 1.0000, Base D = 50 mm, Top D = 30 mm, H = 60 mm, Sphere apparent R = 12.25 mm |

## UNIT-V, CHAPTER - II: TRANSFORMATION OF PROJECTIONS (3D–2D) (Q1–Q5)

| # | Script File | Construction Logic | Key Calculated Values |
|---|---|---|---|
| Q1 | `Unit5_Ch2_Transformation_3D_to_2D/Q1_Cradle_Block_Orthographic.scr` | First Angle Projection of Q1 Cradle Block: FV (75x49) above XY, TV (75x52) below XY, LHSV (52x49) to right of FV. | W = 75 mm, D = 52 mm, Base H = 9 mm, Cradle R_in = 15 mm, R_out = 22 mm, Center H = 49 mm |
| Q2 | `Unit5_Ch2_Transformation_3D_to_2D/Q2_Stepped_Rib_Block_Orthographic.scr` | First Angle Projection of Q2 Stepped Rib Block: FV (56x32), TV (56x48), Side View (48x32). | W = 56 mm (18+20+18), D = 48 mm (16+32), Base H = 8 mm, Total H = 32 mm |
| Q3 | `Unit5_Ch2_Transformation_3D_to_2D/Q3_Clevis_Fork_Bracket_Orthographic.scr` | First Angle Projection of Q3 Clevis Fork Bracket: FV (118x60), TV (118x44 with R22 rounded end & 24x16 slot), Side View (44x60). | L = 118 mm, W = 44 mm, Base H = 16 mm, Lug R = 20 mm, Hole dia = 20 mm, Slot = 24x16 mm |
| Q4 | `Unit5_Ch2_Transformation_3D_to_2D/Q4_Slotted_Housing_Orthographic.scr` | First Angle Projection of Q4 Slotted Housing: FV (100x75), TV (100x75), Side View (75x75). | W = 100 mm, D = 75 mm (50+25), H = 75 mm, Base = 9 mm, Wings = 32 mm |
| Q5 | `Unit5_Ch2_Transformation_3D_to_2D/Q5_Lug_Base_Plate_Orthographic.scr` | First Angle Projection of Q5 Lug Base Plate: FV (56x28), TV (56x32 with 16x12 through-hole), Side View (32x28). | W = 56 mm, D = 32 mm, Base = 8 mm, Lugs = 16x8x20 mm, Hole = 16x12 mm |
