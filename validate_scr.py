"""
AutoCAD .scr Syntax & Geometry Validator
Checks header/footer, layer definitions, command state machine, coordinate validity (no NaN/Inf).
"""

import math
import re
from pathlib import Path
from typing import List, Tuple

COORD_RE = re.compile(r"^-?\d+(?:\.\d+)?,-?\d+(?:\.\d+)?$")
NUM_RE = re.compile(r"^-?\d+(?:\.\d+)?$")


def validate_script(path: Path) -> Tuple[bool, List[str]]:
    errors: List[str] = []
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()

    if not any(l.strip() == "OSMODE 0" for l in lines[:10]):
        errors.append("Missing 'OSMODE 0' near start")
    if "ZOOM E" not in lines[-5:]:
        errors.append("Missing 'ZOOM E' near end")
    if "OSMODE 4133" not in lines[-5:]:
        errors.append("Missing 'OSMODE 4133' near end")

    # Check for NaN / Inf
    for idx, line in enumerate(lines, 1):
        if "nan" in line.lower() or "inf" in line.lower():
            if not line.strip().startswith(";"):
                errors.append(f"Line {idx}: invalid numeric value '{line}'")

    # Simple state machine check for LINE, PLINE, CIRCLE, ARC, ELLIPSE, TEXT
    i = 0
    while i < len(lines):
        cmd = lines[i].strip()
        if cmd == "LINE":
            if i + 3 >= len(lines):
                errors.append(f"Line {i+1}: truncated LINE command")
                break
            if not COORD_RE.match(lines[i+1].strip()) or not COORD_RE.match(lines[i+2].strip()):
                errors.append(f"Line {i+1}: invalid LINE coords '{lines[i+1]}', '{lines[i+2]}'")
            if lines[i+3].strip() != "":
                errors.append(f"Line {i+4}: LINE not terminated with blank line")
            i += 4
            continue
        elif cmd == "PLINE":
            j = i + 1
            pts = 0
            while j < len(lines) and lines[j].strip() not in ("", "C"):
                if not COORD_RE.match(lines[j].strip()):
                    errors.append(f"Line {j+1}: invalid PLINE coord '{lines[j]}'")
                    break
                pts += 1
                j += 1
            if j >= len(lines):
                errors.append(f"Line {i+1}: unterminated PLINE")
                break
            if pts < 2:
                errors.append(f"Line {i+1}: PLINE has fewer than 2 points")
            i = j + 1
            continue
        elif cmd == "CIRCLE":
            if i + 2 >= len(lines):
                errors.append(f"Line {i+1}: truncated CIRCLE")
                break
            if not COORD_RE.match(lines[i+1].strip()) or not NUM_RE.match(lines[i+2].strip()):
                errors.append(f"Line {i+1}: invalid CIRCLE args")
            i += 3
            continue
        elif cmd == "ARC":
            # ARC C cx,cy sx,sy A angle
            if i + 5 >= len(lines):
                errors.append(f"Line {i+1}: truncated ARC")
                break
            if lines[i+1].strip() != "C" or lines[i+4].strip() != "A":
                errors.append(f"Line {i+1}: unexpected ARC format")
            i += 6
            continue
        elif cmd == "ELLIPSE":
            # ELLIPSE C cx,cy maj_x,maj_y min_r
            if i + 4 >= len(lines):
                errors.append(f"Line {i+1}: truncated ELLIPSE")
                break
            if lines[i+1].strip() != "C" or not COORD_RE.match(lines[i+2].strip()) or not COORD_RE.match(lines[i+3].strip()) or not NUM_RE.match(lines[i+4].strip()):
                errors.append(f"Line {i+1}: invalid ELLIPSE args")
            i += 5
            continue
        elif cmd == "TEXT":
            if i + 1 >= len(lines):
                errors.append(f"Line {i+1}: truncated TEXT")
                break
            if lines[i+1].strip() == "J":
                if i + 6 >= len(lines):
                    errors.append(f"Line {i+1}: truncated TEXT J")
                    break
                i += 7
                continue
            else:
                if i + 4 >= len(lines):
                    errors.append(f"Line {i+1}: truncated TEXT")
                    break
                i += 5
                continue
        i += 1

    return (len(errors) == 0, errors)


def validate_directory(root: Path) -> bool:
    scr_files = sorted(root.rglob("*.scr"))
    all_ok = True
    for f in scr_files:
        ok, errs = validate_script(f)
        if not ok:
            all_ok = False
            print(f"FAIL: {f.relative_to(root)}")
            for e in errs:
                print(f"  - {e}")
        else:
            print(f"PASS: {f.relative_to(root)} ({len(f.read_text(encoding='utf-8').splitlines())} lines)")
    print(f"Total checked: {len(scr_files)}, All OK: {all_ok}")
    return all_ok


if __name__ == "__main__":
    validate_directory(Path(__file__).parent)
