"""agentic-dev loop: a change is rejected at the evidence gate, reworked, then ships."""

from __future__ import annotations

from core import Doc, crop_marks, discrete, grid_pattern, polyline_motion, timed_text

W, H = 1200, 330
DUR = 10.0
BOX_W, BOX_H, GAP, X0 = 152, 96, 40, 40
TOP = 112
RETURN_Y = TOP + BOX_H + 44

STAGES = (
    ("SPEC", "plan + ADRs", "before any code"),
    ("BUILDER", "sub-agent", "restricted tools"),
    ("REVIEWER", "sub-agent", "reads the diff"),
    ("SECURITY", "sub-agent", "threat review"),
    ("GATE", "scripted", "wants evidence"),
    ("SHIP", "a PR a person", "can review"),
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
    color = doc.c("ok") if name == "SHIP" else doc.c("accent")
    doc.add(
        f'<rect x="{x}" y="{TOP}" width="{BOX_W}" height="{BOX_H}" fill="{doc.c("panel")}" '
        f'stroke="{doc.c("line")}" stroke-width="1.5">'
        + discrete("stroke", FLASH[i], DUR, color, doc.c("line"))
        + "</rect>",
        doc.text(x + 14, TOP + 40, name, "display", 26, "text", ls=1),
        doc.text(x + 14, TOP + 64, line1, "mono", 11, "muted"),
        doc.text(x + 14, TOP + 80, line2, "mono", 11, "muted"),
        doc.text(x + 14, TOP - 12, f"{i + 1:02d}", "monob", 10, "muted", ls=1),
    )
    if i < len(STAGES) - 1:
        doc.add(
            f'<path class="W" d="M{x + BOX_W} {TOP + 20}H{x + BOX_W + GAP}" stroke="{doc.c("line")}"/>',
            f'<path d="M{x + BOX_W + GAP - 6} {TOP + 16}l6 4-6 4" fill="none" stroke="{doc.c("muted")}"/>',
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
        f'<rect x="-7" y="-7" width="14" height="14" fill="{doc.c("accent")}">'
        + polyline_motion(route, stops, DUR)
        + discrete("fill", [(9.0, DUR)], DUR, doc.c("ok"), doc.c("accent"))
        + "</rect>"
    )


def build(doc: Doc) -> None:
    doc.style(
        "@keyframes flow{to{stroke-dashoffset:-20}}"
        ".W{stroke-dasharray:4 6;animation:flow 1.2s linear infinite;fill:none;stroke-width:1.5}"
    )
    doc.add(grid_pattern(doc), crop_marks(doc))
    doc.add(
        doc.text(40, 46, "METHOD", "monob", 11, "accent", ls=2.5),
        doc.text(110, 46, "agentic-dev · my multi-agent setup for Claude Code", "mono", 13, "text"),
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
    doc.add(doc.text(40, H - 26, "Agent output is treated as wrong until it is measured.", "serif", 20, "muted"))


SPEC = {
    "name": "method",
    "size": (W, H),
    "title": "How I work with AI agents",
    "desc": "Spec and ADRs first, then builder, reviewer and security sub-agents with restricted tools, then a "
    "scripted gate that wants evidence. A change without evidence goes back to the builder; with parity "
    "evidence it ships as a pull request a person can review.",
    "build": build,
}
