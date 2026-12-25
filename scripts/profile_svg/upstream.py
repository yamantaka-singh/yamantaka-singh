"""Upstream contributions drawn as a git graph: each PR branches in from below and merges into a lane."""

from __future__ import annotations

import random

from core import Doc, draw_on, scramble_string

W = 1200
LANE_X0, LANE_X1 = 300, 1160
NODE_X0, NODE_STEP, NODE_X_MAX = 350, 86, 1130
LANE_Y0, LANE_STEP = 108, 72

# (repo label, what the project is, [(pr number, merged?)]) — numbers from `gh search prs --author yamantaka-singh`.
LANES = (
    ("Scrapling", "adaptive web-scraping framework", ((414, True), (417, True))),
    ("MusicBrainz Picard", "cross-platform music tagger",
     ((3693, True), (3695, True), (3698, True), (3699, True), (3701, True), (3703, True),
      (3704, True), (3705, True), (3714, True), (3723, False), (3729, True), (3731, True),
      (3737, False))),
    ("ListenBrainz Server", "listening history, open data", ((4178, True), (4188, False), (4191, False))),
    ("ListenBrainz Mobile", "listening history on Android", tuple((n, False) for n in range(781, 786))),
    ("Netflix Metaflow", "build and deploy ML systems", ((3501, False), (3502, False))),
    ("Django", "the Python web framework", ((22521, False),)),
    ("FOSSology", "open-source licence scanning", ((4186, False), (4189, False), (4206, False))),
)
H = LANE_Y0 + (len(LANES) - 1) * LANE_STEP + 56


PULSE = 6.0  # seconds between downstream pulses from one merged PR
RELEASES = {"Scrapling": "v0.4.15"}  # shipped in this release (both Scrapling PRs)


def _downstream(doc: Doc, x: float, y: float, begin: float) -> str:
    """A merged change travelling downstream along the project's line."""
    return (
        f'<circle r="3" fill="{doc.c("accent")}" opacity="0">'
        f'<animateMotion path="M{x} {y}H{LANE_X1}" begin="{begin:.2f}s" dur="{PULSE}s" repeatCount="indefinite" '
        'calcMode="linear" keyTimes="0;.45;1" keyPoints="0;1;1"/>'
        f'<animate attributeName="opacity" begin="{begin:.2f}s" dur="{PULSE}s" repeatCount="indefinite" '
        'keyTimes="0;.03;.42;.45;1" values="0;1;1;0;0"/></circle>'
    )


def _awaiting(doc: Doc, x: float, y: float, begin: float) -> str:
    """An open PR: a slow dashed ring, still waiting on review."""
    return (
        f'<circle cx="{x}" cy="{y}" r="12" fill="none" stroke="{doc.c("muted")}" stroke-opacity=".6" '
        'stroke-dasharray="3 4">'
        f'<animateTransform attributeName="transform" type="rotate" from="0 {x} {y}" to="360 {x} {y}" '
        f'begin="{begin:.2f}s" dur="9s" repeatCount="indefinite"/></circle>'
    )


def _release(doc: Doc, label: str, y: float, delay: float) -> str:
    tag = RELEASES.get(label)
    if not tag:
        return ""
    w = doc.width(tag, "mono", 10) + 16
    x = LANE_X1 - w
    return (
        f'<g opacity="0"><set attributeName="opacity" to="1" begin="{delay:.2f}s"/>'
        f'<rect x="{x:.0f}" y="{y - 26}" width="{w:.0f}" height="18" rx="9" fill="{doc.c("bg")}" '
        f'stroke="{doc.c("accent")}"/>'
        + doc.text(x + w / 2, y - 13, tag, "mono", 10, "accent", "middle")
        + f'<path d="M{LANE_X1 - 4} {y - 8}v6" stroke="{doc.c("accent")}"/></g>'
    )


def _lane(doc: Doc, row: int, label: str, stats: str, prs) -> None:
    y = LANE_Y0 + row * LANE_STEP
    step = min(NODE_STEP, (NODE_X_MAX - NODE_X0) / max(1, len(prs) - 1))  # long lanes pack tighter
    base = 0.2 + row * 0.15
    lane = draw_on(doc, f"ln{row}", LANE_X1 - LANE_X0, 1.1, base)
    doc.add(
        doc.text(40, y + 6, label, "display", 20, "text"),
        doc.text(40, y + 25, stats, "mono", 11, "muted"),
        f'<path class="{lane}" d="M{LANE_X0} {y}H{LANE_X1}" stroke="{doc.c("line")}" stroke-width="2"/>',
        _release(doc, label, y, base + 1.3),
    )
    for j, (num, merged) in enumerate(prs):
        x = round(NODE_X0 + j * step)
        delay = base + 0.9 + j * 0.11
        branch = draw_on(doc, f"br{row}_{j}", 60, 0.5, delay)
        color = doc.c("accent") if merged else doc.c("text")
        doc.add(
            f'<path class="{branch}" d="M{x - 38} {y + 30}C{x - 12} {y + 30} {x} {y + 22} {x} {y}" fill="none" '
            f'stroke="{color}" stroke-width="1.5" opacity="{1 if merged else .55}"/>',
            scramble_string(doc, x, y - 14, f"#{num}", "mono", 11, "text" if merged else "muted", delay,
                            random.Random(num), frames=5, step=0.05, anchor="middle"),
        )
        curve = f"M{x - 38} {y + 30}C{x - 12} {y + 30} {x} {y + 22} {x} {y}"
        paint = f'fill="{color}"' if merged else f'fill="{doc.c("bg")}" stroke="{color}" stroke-width="2"'
        land = delay + 0.55
        doc.add(
            f'<circle r="7" {paint} opacity="0"><set attributeName="opacity" to="1" begin="{delay:.2f}s"/>'
            f'<animateMotion path="{curve}" begin="{delay:.2f}s" dur=".55s" fill="freeze" calcMode="spline" '
            'keyTimes="0;1" keyPoints="0;1" keySplines=".2 .8 .2 1"/></circle>',
            f'<circle cx="{x}" cy="{y}" r="7" fill="none" stroke="{color}" stroke-width="1.5" opacity="0">'
            f'<animate attributeName="r" from="7" to="22" begin="{land:.2f}s" dur=".6s" fill="freeze"/>'
            f'<animate attributeName="opacity" values=".8;0" begin="{land:.2f}s" dur=".6s" fill="freeze"/></circle>',
            _downstream(doc, x, y, land + 0.3 + j * 0.4) if merged else _awaiting(doc, x, y, land),
        )


def build(doc: Doc) -> None:
    doc.add(
        doc.text(40, 46, "Pull requests in projects I don't own", "body", 16, "text"),
        f'<circle cx="{W - 190}" cy="42" r="6" fill="{doc.c("accent")}"/>',
        doc.text(W - 178, 46, "merged", "mono", 11, "muted"),
        f'<circle cx="{W - 100}" cy="42" r="6" fill="{doc.c("bg")}" stroke="{doc.c("text")}" stroke-width="2"/>',
        doc.text(W - 88, 46, "open", "mono", 11, "muted"),
    )
    for row, (label, stats, prs) in enumerate(LANES):
        _lane(doc, row, label, stats, prs)


SPEC = {
    "name": "upstream",
    "size": (W, H),
    "title": "Upstream pull requests",
    "desc": "Pull requests in projects I don't own, drawn as a git graph: Scrapling (an adaptive web-scraping "
    "framework), MusicBrainz Picard (a music tagger), ListenBrainz server and mobile, Netflix Metaflow (ML systems), "
    "Django and FOSSology (licence scanning).",
    "build": build,
}
