"""Render every profile SVG in dark and light.

Run from the repo root:
    uv run --with fonttools --with brotli python scripts/profile_svg/build.py [module ...]

With no arguments every module is built; otherwise only the named modules.
"""

from __future__ import annotations

import importlib
import sys
from pathlib import Path

from core import PALETTES, Doc, Fonts

OUT_DIR = Path(__file__).resolve().parents[2] / "assets" / "svg"
MODULES = ("hero", "pipeline", "cards", "upstream", "method", "sections")


def specs_for(module_names: tuple[str, ...]) -> list[dict]:
    specs: list[dict] = []
    for name in module_names:
        module = importlib.import_module(name)
        specs.extend(getattr(module, "SPECS", None) or [module.SPEC])
    return specs


def main(argv: list[str]) -> int:
    unknown = [a for a in argv if a not in MODULES]
    if unknown:
        print(f"unknown module(s) {unknown}; known: {list(MODULES)}", file=sys.stderr)
        return 1
    fonts = Fonts()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for spec in specs_for(tuple(argv) or MODULES):
        for theme, pal in PALETTES.items():
            w, h = spec["size"]
            doc = Doc(fonts, pal, w, h, spec["title"], spec["desc"])
            spec["build"](doc)
            out = OUT_DIR / f"{spec['name']}-{theme}.svg"
            out.write_text(doc.render(), encoding="utf-8")
            print(f"assets/svg/{out.name}  {out.stat().st_size / 1024:.1f} KB")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
