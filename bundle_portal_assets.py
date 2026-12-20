"""Bundle AutoCAD .scr scripts, zip archives, and typed chapter metadata for eg-portal."""

from __future__ import annotations

import json
import re
import shutil
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PORTAL_DIR = ROOT / "eg-portal"
PUBLIC_DIR = PORTAL_DIR / "public"
SCRIPTS_DIR = PUBLIC_DIR / "scripts"
ZIPS_DIR = PUBLIC_DIR / "zips"
DATA_FILE = PORTAL_DIR / "src" / "data" / "chapters.ts"
README_SRC = ROOT / "README.md"

CHAPTER_CONFIG = [
    {
        "folder": "Unit3_Ch2_Projections_of_Solids",
        "unit": "UNIT-III, CHAPTER - II",
        "title": "Projections of Solids",
        "artPreset": "aurora",
    },
    {
        "folder": "Unit4_Ch1_Sections_of_Solids",
        "unit": "UNIT-IV, CHAPTER - I",
        "title": "Sections of Solids",
        "artPreset": "ember",
    },
    {
        "folder": "Unit4_Ch2_Development_of_Surfaces",
        "unit": "UNIT-IV, CHAPTER - II",
        "title": "Development of Surfaces",
        "artPreset": "dusk",
    },
    {
        "folder": "Unit5_Ch1_Isometric_Projections",
        "unit": "UNIT-V, CHAPTER - I",
        "title": "Isometric Projections",
        "artPreset": "glacier",
    },
    {
        "folder": "Unit5_Ch2_Transformation_3D_to_2D",
        "unit": "UNIT-V, CHAPTER - II",
        "title": "Transformation of Projections (3D–2D)",
        "artPreset": "verdant",
    },
]

ROW_RE = re.compile(
    r"^\|\s*(Q\d+)\s*\|\s*`([^`]+)`\s*\|\s*(.*?)\s*\|\s*(.*?)\s*\|$"
)


def parse_readme_rows(readme_text: str) -> dict[str, list[dict[str, str]]]:
    """Parse script rows grouped by folder name from README.md."""
    grouped: dict[str, list[dict[str, str]]] = {}
    for line in readme_text.splitlines():
        match = ROW_RE.match(line.strip())
        if not match:
            continue
        qid, rel_path, logic, values = match.groups()
        parts = rel_path.split("/", 1)
        if len(parts) != 2:
            continue
        folder, filename = parts
        grouped.setdefault(folder, []).append(
            {
                "id": qid,
                "name": filename,
                "url": f"/scripts/{folder}/{filename}",
                "logic": logic.strip(),
                "values": values.strip(),
            }
        )
    return grouped


def main() -> None:
    if not README_SRC.exists():
        raise FileNotFoundError(f"Missing {README_SRC}")

    # 1. Copy all 36 .scr files and README.md into eg-portal/public/
    if SCRIPTS_DIR.exists():
        shutil.rmtree(SCRIPTS_DIR)
    SCRIPTS_DIR.mkdir(parents=True, exist_ok=True)
    ZIPS_DIR.mkdir(parents=True, exist_ok=True)

    shutil.copy2(README_SRC, PUBLIC_DIR / "README.md")

    total_copied = 0
    master_zip_path = ZIPS_DIR / "ALL_36_EG_AutoCAD_Scripts.zip"

    with zipfile.ZipFile(master_zip_path, "w", compression=zipfile.ZIP_DEFLATED) as master_zip:
        master_zip.write(README_SRC, arcname="README.md")

        for cfg in CHAPTER_CONFIG:
            folder = cfg["folder"]
            src_folder = ROOT / folder
            dst_folder = SCRIPTS_DIR / folder
            dst_folder.mkdir(parents=True, exist_ok=True)

            scr_files = sorted(src_folder.glob("*.scr"))
            if not scr_files:
                raise RuntimeError(f"No .scr files found in {src_folder}")

            chapter_zip_path = ZIPS_DIR / f"{folder}.zip"
            with zipfile.ZipFile(
                chapter_zip_path, "w", compression=zipfile.ZIP_DEFLATED
            ) as chapter_zip:
                for scr in scr_files:
                    shutil.copy2(scr, dst_folder / scr.name)
                    arcname = f"{folder}/{scr.name}"
                    chapter_zip.write(scr, arcname=arcname)
                    master_zip.write(scr, arcname=arcname)
                    total_copied += 1

    # 2. Parse README.md and build chapters.ts
    readme_text = README_SRC.read_text(encoding="utf-8")
    parsed_by_folder = parse_readme_rows(readme_text)

    chapters_payload = []
    total_parsed = 0
    for cfg in CHAPTER_CONFIG:
        folder = cfg["folder"]
        files = parsed_by_folder.get(folder, [])
        if not files:
            raise RuntimeError(f"No README rows parsed for {folder}")

        # Verify every parsed file exists in public/scripts/<folder>/
        for f in files:
            target = SCRIPTS_DIR / folder / f["name"]
            if not target.exists():
                raise FileNotFoundError(f"Missing copied script: {target}")
            total_parsed += 1

        q_range = f"{files[0]['id']}–{files[-1]['id']}"
        chapters_payload.append(
            {
                "id": folder,
                "folderName": folder,
                "unit": cfg["unit"],
                "title": cfg["title"],
                "subtitle": f"{q_range} · {len(files)} Scripts",
                "artPreset": cfg["artPreset"],
                "zipUrl": f"/zips/{folder}.zip",
                "zipName": f"{folder}.zip",
                "files": files,
            }
        )

    if total_copied != 36 or total_parsed != 36:
        raise RuntimeError(
            f"Expected 36 scripts, got copied={total_copied}, parsed={total_parsed}"
        )

    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    ts_content = (
        "// Auto-generated by bundle_portal_assets.py from README.md\n\n"
        "export type ArtPreset = 'aurora' | 'ember' | 'dusk' | 'glacier' | 'verdant';\n\n"
        "export interface ScriptFile {\n"
        "  id: string;\n"
        "  name: string;\n"
        "  url: string;\n"
        "  logic: string;\n"
        "  values: string;\n"
        "}\n\n"
        "export interface ChapterData {\n"
        "  id: string;\n"
        "  folderName: string;\n"
        "  unit: string;\n"
        "  title: string;\n"
        "  subtitle: string;\n"
        "  artPreset: ArtPreset;\n"
        "  zipUrl: string;\n"
        "  zipName: string;\n"
        "  files: ScriptFile[];\n"
        "}\n\n"
        "export const MASTER_ZIP_URL = '/zips/ALL_36_EG_AutoCAD_Scripts.zip';\n\n"
        f"export const chapters: ChapterData[] = {json.dumps(chapters_payload, indent=2, ensure_ascii=False)};\n\n"
        "export default chapters;\n"
    )
    DATA_FILE.write_text(ts_content, encoding="utf-8")

    print(
        f"Bundled {total_copied} .scr files, 6 zip archives, README.md, and {DATA_FILE.relative_to(ROOT)}."
    )


if __name__ == "__main__":
    main()
