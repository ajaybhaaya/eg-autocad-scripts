"""Generate README.md Verification Index from all 5 chapter solvers."""

from pathlib import Path
import solve_unit3_ch2
import solve_unit4_ch1
import solve_unit4_ch2
import solve_unit5_ch1
import solve_unit5_ch2


def main() -> None:
    sections = [
        ("UNIT-III, CHAPTER - II: PROJECTIONS OF SOLIDS (Q1–Q7)", solve_unit3_ch2.run_all()),
        ("UNIT-IV, CHAPTER - I: SECTIONS OF SOLIDS (Q1–Q8)", solve_unit4_ch1.run_all()),
        ("UNIT-IV, CHAPTER - II: DEVELOPMENT OF SURFACES (Q1–Q8)", solve_unit4_ch2.run_all()),
        ("UNIT-V, CHAPTER - I: ISOMETRIC PROJECTIONS (Q1–Q8)", solve_unit5_ch1.run_all()),
        ("UNIT-V, CHAPTER - II: TRANSFORMATION OF PROJECTIONS (3D–2D) (Q1–Q5)", solve_unit5_ch2.run_all()),
    ]

    lines = [
        "# Engineering Graphics AutoCAD Script (`.scr`) Verification Index",
        "",
        "Generated from `25-26 LATEST EG UNIT WISE QUESTION BANK (1).pdf` (Unit III Ch II through Unit V Ch II).",
        "",
        "## Drafting & Script Standards",
        "- **Projection Method:** First Angle Projection (Front View above `XY`, Top View below `XY`, Side View to the right of Front View).",
        "- **Units & Snaps:** Millimeters (`INSUNITS 4`, `-UNITS` Decimal), `OSMODE 0` at start, `ZOOM E` and `OSMODE 4133` at end.",
        "- **Layers:** `XY_LINE` (White, 0.50 mm), `VISIBLE_EDGES` (Cyan, 0.35 mm), `HIDDEN_LINES` (Yellow, `HIDDEN`), `AXIS_CENTER` (Red, `CENTER`), `PROJECTORS_CONSTR` (Gray, 0.13 mm), `DIMENSIONS_TEXT` (Green, `EG_TEXT`).",
        "- **Isometric Convention (Unit V Ch I):** **Isometric View** uses true scale `1:1`; **Isometric Projection** uses isometric scale `sqrt(2/3) = 0.8165`.",
        "",
    ]

    for title, items in sections:
        lines.append(f"## {title}")
        lines.append("")
        lines.append("| # | Script File | Construction Logic | Key Calculated Values |")
        lines.append("|---|---|---|---|")
        for idx, item in enumerate(items, 1):
            lines.append(f"| Q{idx} | `{item['file']}` | {item['logic']} | {item['values']} |")
        lines.append("")

    out_path = Path(__file__).parent / "README.md"
    out_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {out_path} with {sum(len(s[1]) for s in sections)} entries.")


if __name__ == "__main__":
    main()
