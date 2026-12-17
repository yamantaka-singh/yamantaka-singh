"""agentic-dev loop: a change is rejected at the evidence gate, reworked, then ships."""

from __future__ import annotations

from core import LOOP_START, Doc, discrete, ink_rect, lift, polyline_motion, timed_text

W, H = 1200, 330
DUR = 10.0
BOX_W, BOX_H, GAP, X0 = 152, 96, 40, 40
TOP = 112
RETURN_Y = TOP + BOX_H + 44

STAGES = (
    ("Spec", "plan + ADRs", "before any code"),
    ("Builder", "sub-agent", "restricted tools"),
    ("Reviewer", "sub-agent", "reads the diff"),
    ("Security", "sub-agent", "threat review"),
    ("Gate", "scripted", "wants evidence"),
    ("Ship", "a PR a person", "can review"),
)
# Seconds at which the token sits on each stage: first pass fails at the gate, second pass ships.
FLASH = {
    0: [(0.0, 0.6)],
    1: [(0.9, 1.5), (5.4, 6.0)],
    2: [(1.7, 2.3), (6.2, 6.8)],
    3: [(2.5, 3.1), (7.0, 7.6)],
    4: [(3.3, 4.2), (7.8, 8.6)],
    5: [(9.0, 9.9)],
}


def _cx(i: int) -> float:
    return X0 + i * (BOX_W + GAP) + BOX_W / 2


def _stage(doc: Doc, i: int) -> None:
    name, line1, line2 = STAGES[i]
    x = X0 + i * (BOX_W + GAP)
    color = doc.c("ok") if name == "Ship" else doc.c("accent")
    delay = 0.2 + i * 0.25
    doc.add(
        ink_rect(doc, x, TOP, BOX_W, BOX_H, delay, rx=12,
                 inner=discrete("stroke", FLASH[i], DUR, color, doc.c("line"))),
        lift(doc, delay + 0.5),
        doc.text(x + 16, TOP + 40, name, "display", 22, "text"),
        doc.text(x + 16, TOP + 64, line1, "mono", 11, "muted"),
        doc.text(x + 16, TOP + 80, line2, "mono", 11, "muted"),
        doc.text(x + 16, TOP - 12, f"{i + 1:02d}", "mono", 10, "muted"),
        "</g>",
    )
    if name == "Gate":
        doc.add(_shake(doc, x))
    if i < len(STAGES) - 1:
        doc.add(
            f'<path class="W" d="M{x + BOX_W} {TOP + 20}H{x + BOX_W + GAP}" stroke="{doc.c("line")}"/>',
            f'<path d="M{x + BOX_W + GAP - 6} {TOP + 16}l6 4-6 4" fill="none" stroke="{doc.c("muted")}"/>',
        )


def _shake(doc: Doc, x: float) -> str:
    """A warn-coloured outline that jitters sideways while the gate rejects the first pass."""
    jig = "0 0;-5 0;5 0;-4 0;3 0;0 0"
    start, step = 4.0, 0.09
    shake_times = ";".join(f"{t / DUR:.4f}" for t in [0, *(start + k * step for k in range(6)), DUR])
    return (
        f'<rect x="{x}" y="{TOP}" width="{BOX_W}" height="{BOX_H}" rx="12" fill="none" stroke="{doc.c("warn")}" '
        f'stroke-width="2" opacity="0">'
        + discrete("opacity", [(4.0, 4.6)], DUR)
        + f'<animateTransform attributeName="transform" type="translate" values="0 0;{jig};0 0" '
        f'keyTimes="{shake_times}" begin="{LOOP_START}s" dur="{DUR}s" repeatCount="indefinite"/>'
        + "</rect>"
    )


def _token(doc: Doc) -> None:
    y = TOP + 20
    route = [(_cx(0), y), (_cx(1), y), (_cx(2), y), (_cx(3), y), (_cx(4), y),
             (_cx(4), RETURN_Y), (_cx(1), RETURN_Y), (_cx(1), y),
             (_cx(2), y), (_cx(3), y), (_cx(4), y), (_cx(5), y)]
    stops = [(0.0, 0), (0.6, 0), (0.9, 1), (1.5, 1), (1.7, 2), (2.3, 2), (2.5, 3), (3.1, 3), (3.3, 4), (4.2, 4),
             (4.5, 5), (4.9, 6), (5.2, 7), (6.0, 7), (6.2, 8), (6.8, 8), (7.0, 9), (7.6, 9), (7.8, 10), (8.6, 10),
             (9.0, 11), (DUR, 11)]
    doc.add(
        f'<rect x="-7" y="-7" width="14" height="14" rx="3" fill="{doc.c("blue")}" opacity="0">'
        + polyline_motion(route, stops, DUR)
        + discrete("fill", [(9.0, DUR)], DUR, doc.c("ok"), doc.c("blue"))
        + discrete("opacity", [(0.0, DUR)], DUR)
        + "</rect>"
    )


def build(doc: Doc) -> None:
    doc.style(".W{stroke-dasharray:4 6;fill:none;stroke-width:1.5}")
    doc.add(
        doc.text(40, 46, "agentic-dev · my multi-agent setup for Claude Code", "body", 16, "text"),
        doc.text(W - 40, 46, "I write the spec, tests and review; agents write most of the code", "mono", 11,
                 "muted", "end"),
    )
    doc.add(
        f'<path class="W" d="M{_cx(4)} {TOP + BOX_H}V{RETURN_Y}H{_cx(1)}V{TOP + BOX_H}" '
        f'stroke="{doc.c("accent")}" opacity=".45"/>',
    )
    for i in range(len(STAGES)):
        _stage(doc, i)
    doc.add(
        timed_text(doc, (_cx(1) + _cx(4)) / 2, RETURN_Y + 22, "× no evidence → back to the builder", [(4.2, 5.6)],
                   DUR, anchor="middle"),
        timed_text(doc, _cx(4), TOP + BOX_H + 26, "✓ parity evidence attached", [(7.8, 9.2)], DUR, "ok",
                   anchor="middle"),
        timed_text(doc, _cx(5), TOP - 12, "merged ✓", [(9.0, 9.9)], DUR, "ok", anchor="middle"),
    )
    _token(doc)
    doc.add(doc.text(40, H - 26, "Agent output is treated as wrong until it is measured", "body", 17, "muted"))


SPEC = {
    "name": "method",
    "size": (W, H),
    "title": "How I work with AI agents",
    "desc": "Spec and ADRs first, then builder, reviewer and security sub-agents with restricted tools, then a "
    "scripted gate that wants evidence. A change without evidence goes back to the builder; with parity "
    "evidence it ships as a pull request a person can review.",
    "build": build,
}
