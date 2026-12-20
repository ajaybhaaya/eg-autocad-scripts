"""
Engineering Graphics AutoCAD Script (.scr) Helper & Geometry Library
Supports First Angle Projection, Auxiliary Views, Sectioning, Development of Surfaces,
Isometric Views/Projections, and 3D-to-2D Orthographic Transformations.
"""

import math
from pathlib import Path
from typing import List, Tuple, Optional

Point2D = Tuple[float, float]
Point3D = Tuple[float, float, float]

ISO_SCALE = math.sqrt(2.0 / 3.0)  # 0.81649658...


def fmt(val: float) -> str:
    """Format float cleanly for AutoCAD scripts."""
    if abs(val) < 1e-6:
        val = 0.0
    return f"{val:.4f}".rstrip("0").rstrip(".") if "." in f"{val:.4f}" else f"{val:.4f}"


def pt_str(p: Point2D) -> str:
    return f"{fmt(p[0])},{fmt(p[1])}"


def dist2d(a: Point2D, b: Point2D) -> float:
    return math.hypot(b[0] - a[0], b[1] - a[1])


def rot2d(p: Point2D, angle_deg: float, origin: Point2D = (0.0, 0.0)) -> Point2D:
    rad = math.radians(angle_deg)
    c, s = math.cos(rad), math.sin(rad)
    dx, dy = p[0] - origin[0], p[1] - origin[1]
    return (origin[0] + dx * c - dy * s, origin[1] + dx * s + dy * c)


def regular_polygon(n: int, side: float, center: Point2D = (0.0, 0.0), start_angle_deg: float = 0.0) -> List[Point2D]:
    """Return vertices of a regular n-gon with given side length."""
    r = side / (2.0 * math.sin(math.pi / n))
    pts = []
    for i in range(n):
        ang = math.radians(start_angle_deg + i * (360.0 / n))
        pts.append((center[0] + r * math.cos(ang), center[1] + r * math.sin(ang)))
    return pts


def iso_to_2d(x: float, y: float, z: float, scale: float = 1.0, origin: Point2D = (0.0, 0.0)) -> Point2D:
    """
    Convert 3D (X, Y, Z) to 2D isometric coordinates.
    +X goes at +30 deg (right-up), +Y goes at +150 deg (left-up), +Z goes +90 deg (vertical up).
    scale = 1.0 for Isometric View; scale = ISO_SCALE (0.8165) for Isometric Projection.
    """
    c30 = math.cos(math.radians(30.0))
    s30 = 0.5
    u = origin[0] + scale * (x * c30 - y * c30)
    v = origin[1] + scale * (x * s30 + y * s30 + z)
    return (u, v)


def clip_hatch_lines(poly: List[Point2D], spacing: float = 3.0, angle_deg: float = 45.0) -> List[Tuple[Point2D, Point2D]]:
    """Generate clipped 2D hatch line segments inside a closed polygon."""
    if len(poly) < 3:
        return []
    # Rotate polygon by -angle_deg so hatch lines are horizontal (y = const)
    rpoly = [rot2d(p, -angle_deg) for p in poly]
    ys = [p[1] for p in rpoly]
    y_min, y_max = min(ys), max(ys)
    segments: List[Tuple[Point2D, Point2D]] = []
    n = len(rpoly)
    y = y_min + spacing * 0.5
    while y < y_max - 1e-6:
        xs: List[float] = []
        for i in range(n):
            p1 = rpoly[i]
            p2 = rpoly[(i + 1) % n]
            if (p1[1] <= y < p2[1]) or (p2[1] <= y < p1[1]):
                t = (y - p1[1]) / (p2[1] - p1[1])
                xs.append(p1[0] + t * (p2[0] - p1[0]))
        xs.sort()
        for k in range(0, len(xs) - 1, 2):
            if xs[k + 1] - xs[k] > 1e-4:
                a = rot2d((xs[k], y), angle_deg)
                b = rot2d((xs[k + 1], y), angle_deg)
                segments.append((a, b))
        y += spacing
    return segments


class AutoCADScript:
    """Builder for clean, drag-and-drop AutoCAD .scr files."""

    LAYERS = [
        ("XY_LINE", 7, "0.50", "Continuous"),
        ("VISIBLE_EDGES", 4, "0.35", "Continuous"),
        ("HIDDEN_LINES", 2, "0.25", "HIDDEN"),
        ("AXIS_CENTER", 1, "0.18", "CENTER"),
        ("PROJECTORS_CONSTR", 8, "0.13", "Continuous"),
        ("DIMENSIONS_TEXT", 3, "0.18", "Continuous"),
    ]

    def __init__(self, title: str = ""):
        self.lines: List[str] = []
        self.current_layer: Optional[str] = None
        if title:
            self.lines.append(f"; {title}")
        self._init_header()

    def _init_header(self) -> None:
        self.lines.extend([
            "OSMODE 0",
            "INSUNITS 4",
            "-UNITS",
            "2",
            "2",
            "1",
            "2",
            "0",
            "N",
            "LWDISPLAY 1",
            "LTSCALE 8",
            '(setq _ltf (cond ((findfile "acadiso.lin")) ((findfile "acad.lin")) (t "acad.lin")))',
            '(if (not (tblsearch "LTYPE" "HIDDEN")) (command "_.-LINETYPE" "_L" "HIDDEN" _ltf ""))',
            '(if (not (tblsearch "LTYPE" "CENTER")) (command "_.-LINETYPE" "_L" "CENTER" _ltf ""))',
            "-LAYER",
        ])
        for name, color, lw, ltype in self.LAYERS:
            self.lines.append(f"M {name} C {color} {name} LW {lw} {name} L {ltype} {name}")
        self.lines.append("")  # exit -LAYER
        self.lines.extend([
            "-STYLE",
            "EG_TEXT",
            "txt.shx",
            "0",
            "1",
            "0",
            "N",
            "N",
            "N",
        ])

    def set_layer(self, layer: str) -> None:
        if layer != self.current_layer:
            self.lines.append(f"CLAYER {layer}")
            self.current_layer = layer

    def line(self, p1: Point2D, p2: Point2D, layer: Optional[str] = None) -> None:
        if layer:
            self.set_layer(layer)
        self.lines.extend([
            "LINE",
            pt_str(p1),
            pt_str(p2),
            "",
        ])

    def polyline(self, pts: List[Point2D], closed: bool = False, layer: Optional[str] = None) -> None:
        if len(pts) < 2:
            return
        if layer:
            self.set_layer(layer)
        self.lines.append("PLINE")
        for p in pts:
            self.lines.append(pt_str(p))
        self.lines.append("C" if closed else "")

    def circle(self, center: Point2D, radius: float, layer: Optional[str] = None) -> None:
        if layer:
            self.set_layer(layer)
        self.lines.extend([
            "CIRCLE",
            pt_str(center),
            fmt(radius),
        ])

    def arc_center(self, center: Point2D, start_pt: Point2D, angle_deg: float, layer: Optional[str] = None) -> None:
        if layer:
            self.set_layer(layer)
        self.lines.extend([
            "ARC",
            "C",
            pt_str(center),
            pt_str(start_pt),
            "A",
            fmt(angle_deg),
        ])

    def ellipse(self, center: Point2D, major_end: Point2D, minor_radius: float, layer: Optional[str] = None) -> None:
        if layer:
            self.set_layer(layer)
        self.lines.extend([
            "ELLIPSE",
            "C",
            pt_str(center),
            pt_str(major_end),
            fmt(minor_radius),
        ])

    def text(
        self,
        pos: Point2D,
        label: str,
        height: float = 3.0,
        rotation: float = 0.0,
        layer: str = "DIMENSIONS_TEXT",
        justify: str = "MC",
    ) -> None:
        if not label:
            return
        self.set_layer(layer)
        if justify:
            self.lines.extend([
                "TEXT",
                "J",
                justify,
                pt_str(pos),
                fmt(height),
                fmt(rotation),
                label,
            ])
        else:
            self.lines.extend([
                "TEXT",
                pt_str(pos),
                fmt(height),
                fmt(rotation),
                label,
            ])

    def xy_line(self, x_start: float, x_end: float, y: float = 0.0) -> None:
        self.line((x_start, y), (x_end, y), layer="XY_LINE")
        self.text((x_start - 5.0, y), "X", height=3.5, layer="DIMENSIONS_TEXT")
        self.text((x_end + 5.0, y), "Y", height=3.5, layer="DIMENSIONS_TEXT")

    def hatch_polygon(
        self,
        poly: List[Point2D],
        spacing: float = 3.0,
        angle_deg: float = 45.0,
        layer: str = "PROJECTORS_CONSTR",
    ) -> None:
        segs = clip_hatch_lines(poly, spacing=spacing, angle_deg=angle_deg)
        for a, b in segs:
            self.line(a, b, layer=layer)

    def dim_note(self, p1: Point2D, p2: Point2D, label: str, offset: float = 6.0, text_height: float = 2.8) -> None:
        """Draw a clean dimension extension + line + centered text."""
        dx, dy = p2[0] - p1[0], p2[1] - p1[1]
        length = math.hypot(dx, dy)
        if length < 1e-6:
            return
        nx, ny = -dy / length, dx / length
        d1 = (p1[0] + nx * offset, p1[1] + ny * offset)
        d2 = (p2[0] + nx * offset, p2[1] + ny * offset)
        ext = 2.0 if offset >= 0 else -2.0
        self.line(p1, (d1[0] + nx * ext, d1[1] + ny * ext), layer="DIMENSIONS_TEXT")
        self.line(p2, (d2[0] + nx * ext, d2[1] + ny * ext), layer="DIMENSIONS_TEXT")
        self.line(d1, d2, layer="DIMENSIONS_TEXT")
        mid = ((d1[0] + d2[0]) * 0.5 + nx * 2.2, (d1[1] + d2[1]) * 0.5 + ny * 2.2)
        ang = math.degrees(math.atan2(dy, dx))
        if ang > 90 or ang < -90:
            ang += 180
        self.text(mid, label, height=text_height, rotation=ang, layer="DIMENSIONS_TEXT")

    def save(self, path: Path) -> None:
        out = list(self.lines)
        out.extend([
            "ZOOM E",
            "OSMODE 4133",
            "",
        ])
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("\n".join(out), encoding="utf-8")
