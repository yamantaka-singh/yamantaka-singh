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
    "display": "BricolageGrotesque-Bold.ttf",  # ink-trap grotesque for headings, 20px and up
    "body": "Lora-Regular.ttf",  # body text and labels (Anthropic brand body face)
    "mono": "IBMPlexMono-Regular.ttf",  # technical labels only
}

# Anthropic brand palette: cream / dark, clay primary accent, blue and green secondary accents.
# `accent_text` is a darker or lighter clay so accent-coloured text keeps readable contrast.
PALETTES = {
    "dark": {
        "bg": "#141413",
        "panel": "#1E1D1B",
        "line": "#3A3934",
        "text": "#FAF9F5",
        "muted": "#B0AEA5",
        "accent": "#D97757",
        "accent_text": "#E3967A",
        "onaccent": "#141413",
        "blue": "#6A9BCC",
        "ok": "#9BB07C",
        "warn": "#E3967A",
    },
    "light": {
        "bg": "#FAF9F5",
        "panel": "#F0EEE6",
        "line": "#D6D3C7",
        "text": "#141413",
        "muted": "#6B6A64",
        "accent": "#D97757",
        "accent_text": "#B4532F",
        "onaccent": "#141413",
        "blue": "#4F7FAE",
        "ok": "#5E7047",
        "warn": "#B4532F",
    },
}

EASE = "cubic-bezier(.2,.8,.2,1)"
# Looping system animations start once the diagram has finished drawing itself in.
LOOP_START = 2.4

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
        colour = self.pal.get("accent_text", self.c(fill)) if fill == "accent" else self.c(fill)
        attrs.append(f'fill="{colour}"')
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


def discrete(attr: str, intervals: list[tuple[float, float]], dur: float, on: str = "1", off: str = "0",
             lag: float = 0.0) -> str:
    """SMIL step animation: `attr` is `on` inside each (start, end) second interval, else `off`."""
    points = {0.0: off}
    for start, end in intervals:
        points[round(start / dur, 4)] = on
        points[round(end / dur, 4)] = off
    keys = sorted(k for k in points if k < 1.0)
    key_times = ";".join(f"{k:.4f}" for k in keys)
    values = ";".join(points[k] for k in keys)
    return (
        f'<animate attributeName="{attr}" begin="{LOOP_START + lag:.2f}s" dur="{dur}s" repeatCount="indefinite" '
        f'calcMode="discrete" keyTimes="{key_times}" values="{values}"/>'
    )


def polyline_motion(points: list[tuple[float, float]], stops: list[tuple[float, int]], dur: float,
                    lag: float = 0.0) -> str:
    """animateMotion along a polyline; `stops` maps a time in seconds to the vertex index reached then."""
    seg = [math.dist(a, b) for a, b in itertools.pairwise(points)]
    total = sum(seg)
    at = [sum(seg[:i]) / total for i in range(len(points))]
    key_times = ";".join(f"{t / dur:.4f}" for t, _ in stops)
    key_points = ";".join(f"{at[i]:.4f}" for _, i in stops)
    path = "M" + "L".join(f"{x:.0f} {y:.0f}" for x, y in points)
    return (
        f'<animateMotion begin="{LOOP_START + lag:.2f}s" dur="{dur}s" repeatCount="indefinite" calcMode="linear" '
        f'path="{path}" '
        f'keyTimes="{key_times}" keyPoints="{key_points}"/>'
    )


def timed_text(doc: Doc, x: float, y: float, s: str, visible, dur: float, color: str = "accent",
               font: str = "mono", size: float = 12, anchor: str | None = None) -> str:
    """Text that is only shown inside the given (start, end) second intervals of a looping timeline."""
    return doc.text(x, y, s, font, size, color, anchor, extra='opacity="0"').replace(
        "</text>", discrete("opacity", visible, dur) + "</text>"
    )


def draw_on(doc: Doc, name: str, length: float, dur: float, delay: float) -> str:
    """CSS class that draws a stroked path in. Final state is fully drawn (safe for reduced motion)."""
    doc.style(
        f".{name}{{stroke-dasharray:{length:.0f};stroke-dashoffset:0;"
        f"animation:{name} {dur}s {EASE} {delay}s both}}"
        f"@keyframes {name}{{from{{stroke-dashoffset:{length:.0f}}}}}"
    )
    return name


INK_CSS = (
    "@keyframes ink{from{stroke-dashoffset:1}}@keyframes bloom{from{fill-opacity:0}}"
    "@keyframes lift{from{opacity:0;transform:translateY(6px)}}"
    f".INK{{stroke-dasharray:1;animation:ink var(--t,.9s) {EASE} var(--w,0s) both,"
    "bloom .6s ease-out calc(var(--w,0s) + var(--t,.9s) * .6) both}"
    f".LIFT{{animation:lift .6s {EASE} var(--w,0s) both}}"
)


def _ink_css(doc: Doc) -> None:
    if INK_CSS not in doc.css:
        doc.style(INK_CSS)


def pen_tip(doc: Doc, path: str, delay: float, dur: float) -> str:
    """A clay dot that rides the stroke while it is being drawn: the 'pen' of the drawn-live concept."""
    return (
        f'<circle r="3.5" fill="{doc.c("accent")}" opacity="0">'
        f'<animateMotion path="{path}" begin="{delay:.2f}s" dur="{dur:.2f}s" fill="freeze" '
        f'calcMode="spline" keyTimes="0;1" keyPoints="0;1" keySplines=".2 .8 .2 1"/>'
        f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.05;.85;1" begin="{delay:.2f}s" '
        f'dur="{dur:.2f}s" fill="freeze"/></circle>'
    )


def rounded_rect_path(x: float, y: float, w: float, h: float, r: float) -> str:
    """Same outline and start point as an SVG <rect rx>, so a pen tip can follow its stroke."""
    return (
        f"M{x + r} {y}H{x + w - r}A{r} {r} 0 0 1 {x + w} {y + r}V{y + h - r}"
        f"A{r} {r} 0 0 1 {x + w - r} {y + h}H{x + r}A{r} {r} 0 0 1 {x} {y + h - r}"
        f"V{y + r}A{r} {r} 0 0 1 {x + r} {y}Z"
    )


def ink_rect(doc: Doc, x: float, y: float, w: float, h: float, delay: float, *, rx: float = 10,
             fill: str = "panel", stroke: str = "line", sw: float = 1.5, dur: float = 0.9, tip: bool = True,
             extra: str = "", inner: str = "") -> str:
    """A rounded box that inks its outline in, then fills."""
    _ink_css(doc)
    rect = (
        f'<rect class="INK" style="--w:{delay:.2f}s;--t:{dur:.2f}s" pathLength="1" x="{x}" y="{y}" width="{w}" '
        f'height="{h}" rx="{rx}" fill="{doc.c(fill)}" stroke="{doc.c(stroke)}" stroke-width="{sw}" {extra}>'
        f"{inner}</rect>"
    )
    return rect + (pen_tip(doc, rounded_rect_path(x, y, w, h, rx), delay, dur) if tip else "")


def ink_path(doc: Doc, d: str, delay: float, *, stroke: str = "muted", sw: float = 1.5, dur: float = 0.9,
             tip: bool = False, extra: str = "", opacity: float = 0.55) -> str:
    """An open stroke that inks itself in."""
    _ink_css(doc)
    path = (
        f'<path class="INK" style="--w:{delay:.2f}s;--t:{dur:.2f}s" pathLength="1" d="{d}" fill="none" '
        f'stroke="{doc.c(stroke)}" stroke-opacity="{opacity}" stroke-width="{sw}" {extra}/>'
    )
    return path + (pen_tip(doc, d, delay, dur) if tip else "")


def lift(doc: Doc, delay: float) -> str:
    """Opening tag for a group that fades and rises in."""
    _ink_css(doc)
    return f'<g class="LIFT" style="--w:{delay:.2f}s">'


HEX = "0123456789abcdef"


def _with(text_el: str, child: str) -> str:
    return text_el.replace("</text>", child + "</text>")


def _flash(doc: Doc, x: float, y: float, s: str, font: str, size: float, at: float, step: float,
           anchor: str | None) -> str:
    """A noise frame: hidden by default, shown only for `step` seconds. SMIL <set> reverts on its own, so a
    frame can never get stuck on screen, and if animation does not run at all it simply never appears."""
    el = doc.text(x, y, s, font, size, "muted", anchor, extra='opacity="0"')
    return _with(el, f'<set attributeName="opacity" to="1" begin="{at:.3f}s" dur="{step:.3f}s"/>')


def _settle(doc: Doc, x: float, y: float, s: str, font: str, size: float, fill: str, at: float,
            anchor: str | None) -> str:
    """The real value: visible by default, hidden only until `at`."""
    el = doc.text(x, y, s, font, size, fill, anchor)
    return _with(el, f'<set attributeName="opacity" to="0" begin="0s" dur="{at:.3f}s"/>')


def scramble_glyph(doc: Doc, x: float, y: float, ch: str, font: str, size: float, fill: str, start: float,
                   rng, *, frames: int = 6, step: float = 0.05) -> str:
    """One character that flickers through hex digits, then settles on `ch` (the hash-resolve motif)."""
    parts = [_flash(doc, x, y, rng.choice(HEX), font, size, start + f * step, step, None) for f in range(frames)]
    parts.append(_settle(doc, x, y, ch, font, size, fill, start + frames * step, None))
    return "".join(parts)


def scramble_string(doc: Doc, x: float, y: float, s: str, font: str, size: float, fill: str, start: float,
                    rng, *, frames: int = 8, step: float = 0.06, anchor: str | None = None) -> str:
    """A whole string that cycles through random hex of the same shape before showing the real value."""
    parts = []
    for f in range(frames):
        noise = "".join(rng.choice(HEX) if c.isalnum() else c for c in s)
        parts.append(_flash(doc, x, y, noise, font, size, start + f * step, step, anchor))
    parts.append(_settle(doc, x, y, s, font, size, fill, start + frames * step, anchor))
    return "".join(parts)


def ripple(doc: Doc, cx: float, cy: float, at: float, dur: float, color: str = "accent", r0: float = 6,
           r1: float = 44, span: float = 0.7) -> str:
    """A ring that expands once per loop at second `at`: something just arrived here."""
    k = [0, max(at - 0.01, 0) / dur, at / dur, min(at + span, dur - 0.01) / dur, 1]
    times = ";".join(f"{v:.4f}" for v in k)
    return (
        f'<circle cx="{cx}" cy="{cy}" r="{r0}" fill="none" stroke="{doc.c(color)}" stroke-width="1.5" opacity="0">'
        f'<animate attributeName="r" begin="{LOOP_START}s" dur="{dur}s" repeatCount="indefinite" '
        f'keyTimes="{times}" values="{r0};{r0};{r0};{r1};{r1}"/>'
        f'<animate attributeName="opacity" begin="{LOOP_START}s" dur="{dur}s" repeatCount="indefinite" '
        f'keyTimes="{times}" values="0;0;.8;0;0"/></circle>'
    )
