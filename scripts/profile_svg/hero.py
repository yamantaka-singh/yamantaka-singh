"""Hero: the name resolves out of hex, a clay pen underlines it, and a circuit board of what I build wires up."""

from __future__ import annotations

import random

from core import Doc, ink_path, ink_rect, lift, scramble_glyph

W, H = 1200, 460
X = 48
NAME_LINES = ("Mrityunjay", "Singh")
NAME_MAX_WIDTH = 640
KICKER = "AI systems engineer · edge AI, ML systems, agents and MCP, MLOps"
TAGLINE = "Builds machine-learning systems that run somewhere real"

BUILDS = (
    ("Gluvok", "plate reading, weighing, cloud ingest"),
    ("UnlearnShield", "provable data deletion for ML models"),
    ("GitGlobe", "an LLM-distilled map of open source"),
    ("BAS", "procedure tracking for space stations"),
    ("agentic-dev", "a multi-agent setup for Claude Code"),
    ("S.A.G.E.", "cognitive-state estimation, patent filed"),
)
BOARD_X = 772  # left edge of the right-hand column; the tagline must stay clear of it
CHIP = (782, 98, 40, 36)  # x, y, w, h
TRUNK_X, PAD_X, ROW0, ROW = 846, 872, 116, 56
SIGNAL = 6.0  # seconds between signals to the same pad


def _name(doc: Doc) -> None:
    rng = random.Random("".join(NAME_LINES))
    size = round(min(132, min(NAME_MAX_WIDTH / doc.width(n, "display", 1) for n in NAME_LINES)), 1)
    first = round(100 + size * 0.78)
    baselines = (first, round(first + size * 1.0))
    end_x = X
    for row, (word, base) in enumerate(zip(NAME_LINES, baselines)):
        parts = []
        x = float(X)
        for i, ch in enumerate(word):
            start = 0.15 + row * 0.3 + i * 0.05
            parts.append(scramble_glyph(doc, x, base, ch, "display", size, "text", start, rng))
            x += doc.width(ch, "display", size)
        doc.add("".join(parts))
        end_x = x
    if doc.width(TAGLINE, "body", 24) > BOARD_X - 48 - X:
        raise ValueError("tagline runs into the right-hand column")
    y = baselines[1] + 22
    stroke = f"M{X + 2} {y + 4}C{X + 90} {y - 4} {end_x * 0.6:.0f} {y + 6} {end_x:.0f} {y - 2}"
    doc.add(
        ink_path(doc, stroke, 1.0, stroke="accent", sw=5, dur=0.9, tip=True, opacity=1,
                 extra='stroke-linecap="round"'),
        lift(doc, 1.4),
        doc.text(X, baselines[1] + 76, TAGLINE, "body", 24, "text"),
        "</g>",
    )


def _chip(doc: Doc) -> None:
    x, y, w, h = CHIP
    pins = "".join(f"M{x + 8 + k * 8} {y}v-5M{x + 8 + k * 8} {y + h}v5" for k in range(4))
    doc.add(
        ink_rect(doc, x, y, w, h, 0.9, rx=5, dur=0.6),
        ink_path(doc, pins, 1.2, dur=0.4),
        lift(doc, 1.3), doc.text(x + w / 2, y + h / 2 + 4, "MS", "mono", 11, "text", "middle"), "</g>",
        lift(doc, 0.9), doc.text(x, 80, "What I build", "body", 15, "muted"), "</g>",
    )


def _signal(doc: Doc, route: str, begin: float) -> str:
    """A pulse that runs from the chip to one pad, once every SIGNAL seconds."""
    travel = 0.8 / SIGNAL
    return (
        f'<circle r="3" fill="{doc.c("blue")}" opacity="0">'
        f'<animateMotion path="{route}" begin="{begin:.2f}s" dur="{SIGNAL}s" repeatCount="indefinite" '
        f'calcMode="linear" keyTimes="0;{travel:.4f};1" keyPoints="0;1;1"/>'
        f'<animate attributeName="opacity" begin="{begin:.2f}s" dur="{SIGNAL}s" repeatCount="indefinite" '
        f'keyTimes="0;{travel:.4f};{travel + 0.002:.4f};1" values="1;1;0;0"/></circle>'
    )


def _pad(doc: Doc, y: float, begin: float) -> str:
    """A pad that lights when its signal arrives."""
    arrive = 0.8 / SIGNAL
    bg, acc = doc.c("bg"), doc.c("accent")
    return (
        f'<circle cx="{PAD_X}" cy="{y}" r="5" fill="{bg}" stroke="{acc}" stroke-width="1.5">'
        f'<animate attributeName="fill" begin="{begin:.2f}s" dur="{SIGNAL}s" repeatCount="indefinite" '
        f'calcMode="discrete" keyTimes="0;{arrive:.4f};{arrive + 0.15:.4f}" values="{bg};{acc};{bg}"/></circle>'
        f'<circle cx="{PAD_X}" cy="{y}" r="5" fill="none" stroke="{acc}" opacity="0">'
        f'<animate attributeName="r" begin="{begin:.2f}s" dur="{SIGNAL}s" repeatCount="indefinite" '
        f'keyTimes="0;{arrive:.4f};{arrive + 0.1:.4f};1" values="5;5;16;16"/>'
        f'<animate attributeName="opacity" begin="{begin:.2f}s" dur="{SIGNAL}s" repeatCount="indefinite" '
        f'keyTimes="0;{arrive:.4f};{arrive + 0.1:.4f};1" values="0;.8;0;0"/></circle>'
    )


def _board(doc: Doc) -> None:
    """What I build, wired like a circuit board: traces from a chip to one pad per project."""
    _chip(doc)
    x, y, w, h = CHIP
    out = (x + w, y + h / 2)
    for k, (name, what) in enumerate(BUILDS):
        if doc.width(what, "mono", 10) > W - 48 - (PAD_X + 16):
            raise ValueError(f"build line too wide: {what!r}")
        py = ROW0 + k * ROW
        route = (f"M{out[0]} {out[1]}H{PAD_X}" if k == 0
                 else f"M{out[0]} {out[1]}H{TRUNK_X}V{py}H{PAD_X}")
        delay = 1.3 + k * 0.2
        doc.add(
            ink_path(doc, route, delay, dur=0.7, tip=True),
            _signal(doc, route, 3.0 + k * 0.45),
            lift(doc, delay + 0.5),
            _pad(doc, py, 3.0 + k * 0.45),
            doc.text(PAD_X + 16, py + 5, name, "body", 15, "text"),
            doc.text(PAD_X + 16, py + 21, what, "mono", 10, "muted"),
            "</g>",
        )


def build(doc: Doc) -> None:
    doc.add(lift(doc, 0), doc.text(X, 72, KICKER, "body", 15, "muted"), "</g>")
    _name(doc)
    _board(doc)


SPEC = {
    "name": "hero",
    "size": (W, H),
    "title": "Mrityunjay Singh — AI systems engineer",
    "desc": "Builds machine-learning systems that run somewhere real. What I build: Gluvok (plate reading, "
    "weighing, cloud ingest), UnlearnShield (provable data deletion for ML models), GitGlobe (an LLM-distilled "
    "map of open source), BAS (procedure tracking for space stations), agentic-dev (a multi-agent setup for "
    "Claude Code), S.A.G.E. (cognitive-state estimation, patent filed).",
    "build": build,
}
