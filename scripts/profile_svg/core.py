"""Shared pieces for the profile SVGs: palettes, fonts, and a small document builder.

Every SVG is rendered by GitHub as an <img>, so no JavaScript runs. Motion comes from
CSS @keyframes and SMIL only. Fonts are subset per file and embedded as base64 WOFF2,
because an <img> SVG cannot fetch anything.
"""

from __future__ import annotations

import base64
import hashlib
import io
import itertools
import logging
import math
from collections import defaultdict
from dataclasses import dataclass, field
from html import escape
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont

logging.getLogger("fontTools.subset").setLevel(logging.ERROR)

FONT_DIR = Path(__file__).parent / "fonts"

FONT_FILES = {
    "display": "BigShoulders-Bold.ttf",
    "mono": "IBMPlexMono-Regular.ttf",
    "monob": "IBMPlexMono-Bold.ttf",
    "serif": "InstrumentSerif-Italic.ttf",
}

PALETTES = {
    "dark": {
        "bg": "#0C0E0D",
        "panel": "#131615",
        "line": "#2A2F2C",
        "grid": "#1D211F",
        "text": "#ECE7DA",
        "muted": "#8C918A",
        "accent": "#FF5B1F",
        "onaccent": "#0C0E0D",
        "ok": "#7FD1B9",
    },
    "light": {
        "bg": "#F3EFE4",
        "panel": "#EBE6D8",
        "line": "#CFC8B6",
        "grid": "#E2DCCB",
        "text": "#121413",
        "muted": "#62665F",
        "accent": "#E0450B",
        "onaccent": "#121413",
        "ok": "#1E7A5F",
    },
}

REDUCED_MOTION = "@media (prefers-reduced-motion: reduce){*{animation:none!important}}"


class Fonts:
    """Loads the TTFs once; measures text and builds per-document subsets."""

    def __init__(self) -> None:
        self._fonts = {key: TTFont(FONT_DIR / name) for key, name in FONT_FILES.items()}

    def width(self, key: str, text: str, size: float, letter_spacing: float = 0.0) -> float:
        font = self._fonts[key]
        cmap = font.getBestCmap()
        hmtx = font["hmtx"]
        upem = font["head"].unitsPerEm
        total = 0
        for ch in text:
            glyph = cmap.get(ord(ch))
            if glyph is None:
                raise ValueError(f"{FONT_FILES[key]} has no glyph for {ch!r} in {text!r}")
            total += hmtx[glyph][0]
        return total * size / upem + letter_spacing * len(text)

    def woff2_b64(self, key: str, chars: set[str]) -> str:
        font = TTFont(FONT_DIR / FONT_FILES[key])
        options = subset.Options()
        options.flavor = "woff2"
        options.layout_features = ["kern", "liga"]
        options.name_IDs = []
        subsetter = subset.Subsetter(options)
        subsetter.populate(text="".join(sorted(chars | {" "})))
        subsetter.subset(font)
        buf = io.BytesIO()
        subset.save_font(font, buf, options)
        return base64.b64encode(buf.getvalue()).decode("ascii")


@dataclass
class Doc:
    fonts: Fonts
    pal: dict
    w: int
    h: int
    title: str
    desc: str
    parts: list[str] = field(default_factory=list)
    css: list[str] = field(default_factory=list)
    used: dict = field(default_factory=lambda: defaultdict(set))

    def c(self, name: str) -> str:
        return self.pal.get(name, name)

    def add(self, *chunks: str) -> None:
        self.parts.extend(chunks)

    def style(self, rule: str) -> None:
        self.css.append(rule)

    def text(
        self,
        x: float,
        y: float,
        s: str,
        font: str = "mono",
        size: float = 12,
        fill: str = "text",
        anchor: str | None = None,
        ls: float = 0,
        cls: str | None = None,
        style: str | None = None,
        extra: str = "",
    ) -> str:
        self.used[font].update(s)
        self.fonts.width(font, s, size)  # fails fast on a missing glyph
        attrs = [f'x="{x:.1f}"', f'y="{y:.1f}"', f'font-family="F{font}"', f'font-size="{size}"']
        attrs.append(f'fill="{self.c(fill)}"')
        if anchor:
            attrs.append(f'text-anchor="{anchor}"')
        if ls:
            attrs.append(f'letter-spacing="{ls}"')
        if cls:
            attrs.append(f'class="{cls}"')
        if style:
            attrs.append(f'style="{style}"')
        if extra:
            attrs.append(extra)
        return f"<text {' '.join(attrs)}>{escape(s)}</text>"

    def width(self, s: str, font: str = "mono", size: float = 12, ls: float = 0) -> float:
        return self.fonts.width(font, s, size, ls)

    def render(self) -> str:
        faces = [
            f"@font-face{{font-family:'F{key}';src:url(data:font/woff2;base64,"
            f"{self.fonts.woff2_b64(key, chars)}) format('woff2')}}"
            for key, chars in sorted(self.used.items())
        ]
        css = "\n".join([*faces, "text{white-space:pre}", *self.css, REDUCED_MOTION])
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" '
            f'width="{self.w}" height="{self.h}" role="img" aria-labelledby="t d">'
            f'<title id="t">{escape(self.title)}</title><desc id="d">{escape(self.desc)}</desc>'
            f"<style>{css}</style>"
            f'<rect width="{self.w}" height="{self.h}" fill="{self.c("bg")}"/>'
            + "".join(self.parts)
            + "</svg>\n"
        )


def short_hash(s: str) -> str:
    digest = hashlib.sha256(s.encode()).hexdigest()
    return f"{digest[:4]}:{digest[4:8]}"


def discrete(attr: str, intervals: list[tuple[float, float]], dur: float, on: str = "1", off: str = "0") -> str:
    """SMIL step animation: `attr` is `on` inside each (start, end) second interval, else `off`."""
    points = {0.0: off}
    for start, end in intervals:
        points[round(start / dur, 4)] = on
        points[round(end / dur, 4)] = off
    keys = sorted(k for k in points if k < 1.0)
    key_times = ";".join(f"{k:.4f}" for k in keys)
    values = ";".join(points[k] for k in keys)
    return (
        f'<animate attributeName="{attr}" dur="{dur}s" repeatCount="indefinite" '
        f'calcMode="discrete" keyTimes="{key_times}" values="{values}"/>'
    )


def polyline_motion(points: list[tuple[float, float]], stops: list[tuple[float, int]], dur: float) -> str:
    """animateMotion along a polyline; `stops` maps a time in seconds to the vertex index reached then."""
    seg = [math.dist(a, b) for a, b in itertools.pairwise(points)]
    total = sum(seg)
    at = [sum(seg[:i]) / total for i in range(len(points))]
    key_times = ";".join(f"{t / dur:.4f}" for t, _ in stops)
    key_points = ";".join(f"{at[i]:.4f}" for _, i in stops)
    path = "M" + "L".join(f"{x:.0f} {y:.0f}" for x, y in points)
    return (
        f'<animateMotion dur="{dur}s" repeatCount="indefinite" calcMode="linear" path="{path}" '
        f'keyTimes="{key_times}" keyPoints="{key_points}"/>'
    )


def timed_text(doc: Doc, x: float, y: float, s: str, visible, dur: float, color: str = "accent",
               font: str = "monob", size: float = 12, anchor: str | None = None) -> str:
    """Text that is only shown inside the given (start, end) second intervals of a looping timeline."""
    return doc.text(x, y, s, font, size, color, anchor, extra='opacity="0"').replace(
        "</text>", discrete("opacity", visible, dur) + "</text>"
    )


def grid_pattern(doc: Doc, pid: str = "dots", step: int = 24) -> str:
    return (
        f'<defs><pattern id="{pid}" width="{step}" height="{step}" patternUnits="userSpaceOnUse">'
        f'<circle cx="1" cy="1" r="1" fill="{doc.c("grid")}"/></pattern></defs>'
        f'<rect width="{doc.w}" height="{doc.h}" fill="url(#{pid})"/>'
    )


def crop_marks(doc: Doc, inset: int = 18, arm: int = 14) -> str:
    stroke = doc.c("muted")
    marks = []
    for x, dx in ((inset, 1), (doc.w - inset, -1)):
        for y, dy in ((inset, 1), (doc.h - inset, -1)):
            marks.append(
                f'<path d="M{x} {y + dy * arm}V{y}H{x + dx * arm}" fill="none" '
                f'stroke="{stroke}" stroke-width="1" opacity=".6"/>'
            )
    return "".join(marks)


def draw_on(doc: Doc, name: str, length: float, dur: float, delay: float) -> str:
    """CSS class that draws a stroked path in. Final state is fully drawn (safe for reduced motion)."""
    doc.style(
        f".{name}{{stroke-dasharray:{length:.0f};stroke-dashoffset:0;"
        f"animation:{name} {dur}s cubic-bezier(.7,0,.2,1) {delay}s both}}"
        f"@keyframes {name}{{from{{stroke-dashoffset:{length:.0f}}}}}"
    )
    return name
