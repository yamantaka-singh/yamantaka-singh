"""GitGlobe card visual: teacher -> student distillation feeding a slowly rotating globe of repositories."""

from __future__ import annotations

import math

from core import Doc

CX, CY, R = 440, 184, 64
TILT = 0.38  # radians the spin axis leans toward the viewer
DOTS = 90
SAMPLES = 18  # positions sampled per revolution; SMIL interpolates linearly between them
SPIN = 18.0  # seconds per revolution
TOP_RANKED = range(0, DOTS, 9)  # every ninth dot is a top-ranked repo, drawn in clay
EDGES = ((0, 27), (27, 54), (9, 45), (18, 63), (36, 72), (45, 81))  # PageRank links between ranked dots


def _fibonacci_point(i: int) -> tuple[float, float]:
    """Latitude and longitude of the i-th point of an even spread over the sphere."""
    y = 1 - 2 * (i + 0.5) / DOTS
    return math.asin(y), i * math.pi * (3 - math.sqrt(5))


def _project(lat: float, lon: float, theta: float) -> tuple[float, float, float]:
    x = math.cos(lat) * math.sin(lon + theta)
    y = math.sin(lat)
    z = math.cos(lat) * math.cos(lon + theta)
    y_t = y * math.cos(TILT) - z * math.sin(TILT)
    z_t = y * math.sin(TILT) + z * math.cos(TILT)
    return CX + R * x, CY - R * y_t, z_t


def _track(i: int) -> list[tuple[float, float, float]]:
    lat, lon = _fibonacci_point(i)
    frames = [_project(lat, lon, 2 * math.pi * k / SAMPLES) for k in range(SAMPLES)]
    return [*frames, frames[0]]


def _anim(attr: str, values: list[float]) -> str:
    joined = ";".join(f"{v:.1f}" if attr != "opacity" else f"{v:.2f}" for v in values)
    return f'<animate attributeName="{attr}" dur="{SPIN}s" repeatCount="indefinite" values="{joined}"/>'


def _globe(doc: Doc) -> None:
    tracks = [_track(i) for i in range(DOTS)]
    eq_ry = R * math.sin(TILT)
    doc.add(
        f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="none" stroke="{doc.c("line")}"/>',
        f'<ellipse cx="{CX}" cy="{CY}" rx="{R}" ry="{eq_ry:.1f}" fill="none" stroke="{doc.c("line")}" '
        'stroke-dasharray="2 4"/>',
    )
    for a, b in EDGES:
        ta, tb = tracks[a], tracks[b]
        doc.add(
            f'<line stroke="{doc.c("accent")}" stroke-opacity=".35" stroke-width="1">'
            + _anim("x1", [p[0] for p in ta]) + _anim("y1", [p[1] for p in ta])
            + _anim("x2", [p[0] for p in tb]) + _anim("y2", [p[1] for p in tb])
            + "</line>"
        )
    for i, track in enumerate(tracks):
        fill = doc.c("accent") if i in TOP_RANKED else doc.c("muted")
        depth = [(z + 1) / 2 for _, _, z in track]
        doc.add(
            f'<circle fill="{fill}">'
            + _anim("cx", [p[0] for p in track]) + _anim("cy", [p[1] for p in track])
            + _anim("r", [0.8 + 1.8 * d for d in depth]) + _anim("opacity", [0.12 + 0.88 * d for d in depth])
            + "</circle>"
        )


def _star_knockout(doc: Doc) -> None:
    """The star falls away and the strike-through redraws: popularity is hidden from both models."""
    strike_w = doc.width("stars · forks", "mono", 11)
    doc.style(
        "@keyframes gstar{0%,20%{transform:none;opacity:1}40%,92%{transform:translateY(16px) rotate(70deg);"
        "opacity:0}100%{transform:none;opacity:1}}"
        ".GSTAR{transform-box:fill-box;transform-origin:center;animation:gstar 6s ease-in infinite}"
        f"@keyframes gstrike{{0%,38%{{stroke-dashoffset:{strike_w + 6:.0f}}}55%,100%{{stroke-dashoffset:0}}}}"
        f".GSTRIKE{{stroke-dasharray:{strike_w + 6:.0f};animation:gstrike 6s ease-out infinite}}"
    )
    doc.add(
        f'<path class="GSTAR" d="M161 210l1.8 3.7 4 .6-2.9 2.8.7 4-3.6-1.9-3.6 1.9.7-4-2.9-2.8 4-.6z" '
        f'fill="{doc.c("accent")}"/>',
        doc.text(170, 222, "stars · forks", "mono", 11, "muted"),
        f'<path class="GSTRIKE" d="M168 218H{174 + strike_w:.0f}" stroke="{doc.c("accent")}" stroke-width="1.5"/>',
        doc.text(156, 240, "hidden from teacher + student", "mono", 10, "accent"),
    )


def gitglobe_viz(doc: Doc) -> None:
    doc.style(
        "@keyframes gfly{from{transform:translateX(0);opacity:0}20%{opacity:1}to{transform:translateX(46px);opacity:0}}"
        ".GF{animation:gfly 1.2s linear infinite}"
    )
    acc = doc.c("accent")
    doc.add(
        f'<circle cx="74" cy="176" r="34" fill="none" stroke="{acc}" stroke-width="1.5"/>',
        doc.text(74, 174, "LLM", "mono", 13, "text", "middle"),
        doc.text(74, 190, "teacher", "mono", 10, "muted", "middle"),
        doc.text(74, 230, "Nemotron 550B", "mono", 10, "muted", "middle"),
        f'<rect x="156" y="156" width="112" height="40" rx="8" fill="{doc.c("bg")}" stroke="{doc.c("line")}"/>',
        doc.text(212, 174, "NumPy GBR", "mono", 12, "text", "middle"),
        doc.text(212, 189, "student", "mono", 10, "muted", "middle"),
        f'<path d="M270 176H{CX - R - 10}" stroke="{doc.c("line")}" stroke-dasharray="3 3"/>',
    )
    for i in range(3):
        doc.add(f'<circle class="GF" style="animation-delay:{i * 0.4:.1f}s" cx="110" cy="176" r="2.5" fill="{acc}"/>')
    _star_knockout(doc)
    _globe(doc)
    doc.add(doc.text(CX + R + 12, CY - 40, "ranked", "mono", 9, "accent"),
            doc.text(CX + R + 12, CY - 28, "repos", "mono", 9, "muted"))
