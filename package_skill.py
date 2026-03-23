#!/usr/bin/env python3
"""
Packages a skill folder into a .skill zip file.
Usage: python package_skill.py <skill-folder> <output-dir>
"""

import sys
import zipfile
from pathlib import Path


def package_skill(skill_path: str, output_dir: str) -> Path:
    skill = Path(skill_path)
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)

    skill_file = out / f"{skill.name}.skill"

    skill_md = skill / "SKILL.md"
    if not skill_md.exists():
        raise FileNotFoundError(f"SKILL.md not found in {skill}")

    with zipfile.ZipFile(skill_file, "w", zipfile.ZIP_DEFLATED) as zf:
        for file in sorted(skill.rglob("*")):
            if file.is_file():
                zf.write(file, file.relative_to(skill.parent))
                print(f"  Added: {file.relative_to(skill.parent)}")

    print(f"\nPackaged: {skill_file}")
    return skill_file


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python package_skill.py <skill-folder> <output-dir>")
        sys.exit(1)

    package_skill(sys.argv[1], sys.argv[2])