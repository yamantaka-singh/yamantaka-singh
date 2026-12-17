"""Hero: the name rises in, a clay pen underlines it, and the recent log inks itself in card by card."""

from __future__ import annotations

from core import EASE, Doc, ink_path, ink_rect, lift, short_hash

W, H = 1200, 460
X = 48
NAME_LINES = ("Mrityunjay", "Singh")
NAME_MAX_WIDTH = 640
KICKER = "AI systems engineer · edge AI, ML systems, agents and MCP, MLOps"
TAGLINE = "Builds machine-learning systems that run somewhere real"

LOG = (
    ("Patent", "IN202611015895 · cognitive-state estimation"),
    ("Merged", "Scrapling #414 · MCP server auth by default"),
    ("Merged", "MusicBrainz Picard · rate limits, ID3, artist credits"),
    ("Shipped", "Gluvok · plate reader, weighbridge, cloud ingest"),
    ("In review", "Argus in Rust · same output on every golden image"),
)
LOG_X, LOG_W, LOG_TOP, ROW_H, ROW_GAP = 772, 380, 100, 52, 12


def _name(doc: Doc) -> None:
    doc.style(
        "@keyframes rise{from{transform:translateY(var(--d));opacity:0}}"
        f".L{{animation:rise .9s {EASE} both}}"
    )
    size = round(min(132, min(NAME_MAX_WIDTH / doc.width(n, "display", 1) for n in NAME_LINES)), 1)
    first = round(100 + size * 0.78)
    baselines = (first, round(first + size * 1.0))
    end_x = X
    for row, (word, base) in enumerate(zip(NAME_LINES, baselines)):
        top = base - size * 0.95
        clip = (
            f'<clipPath id="slot{row}"><rect x="{X - 8}" y="{top:.0f}" width="{NAME_MAX_WIDTH + 64}" '
            f'height="{size * 1.2:.0f}"/></clipPath><g clip-path="url(#slot{row})">'
        )
        parts = [clip]
        x = float(X)
        for i, ch in enumerate(word):
            style = f"--d:{size:.0f}px;animation-delay:{0.15 + row * 0.25 + i * 0.045:.2f}s"
            parts.append(doc.text(x, base, ch, "display", size, "text", cls="L", style=style))
            x += doc.width(ch, "display", size)
        parts.append("</g>")
        doc.add("".join(parts))
        end_x = x
    if doc.width(TAGLINE, "serif", 24) > LOG_X - 48 - X:
        raise ValueError("tagline runs into the log column")
    y = baselines[1] + 22
    stroke = f"M{X + 2} {y + 4}C{X + 90} {y - 4} {end_x * 0.6:.0f} {y + 6} {end_x:.0f} {y - 2}"
    doc.add(
        ink_path(doc, stroke, 1.0, stroke="accent", sw=5, dur=0.9, tip=True, opacity=1,
                 extra='stroke-linecap="round"'),
        lift(doc, 1.4),
        doc.text(X, baselines[1] + 76, TAGLINE, "serif", 24, "text"),
        "</g>",
    )


def _log(doc: Doc) -> None:
    spine_x = LOG_X - 22
    spine_len = (len(LOG) - 1) * (ROW_H + ROW_GAP)
    doc.add(
        lift(doc, 1.0), doc.text(LOG_X, 80, "Recent log", "display", 15, "muted"), "</g>",
        ink_path(doc, f"M{spine_x} {LOG_TOP + ROW_H / 2}v{spine_len}", 1.1, dur=1.6, tip=True),
    )
    for i, (tag, detail) in enumerate(LOG):
        top = LOG_TOP + i * (ROW_H + ROW_GAP)
        delay = 1.2 + i * 0.22
        if doc.width(detail, "serif", 13) > LOG_W - 32:
            raise ValueError(f"log line too wide: {detail!r}")
        doc.add(
            ink_rect(doc, LOG_X, top, LOG_W, ROW_H, delay, dur=0.7),
            lift(doc, delay + 0.4),
            f'<circle cx="{spine_x}" cy="{top + ROW_H / 2}" r="4" fill="{doc.c("accent")}"/>',
            doc.text(LOG_X + 16, top + 22, tag, "display", 15, "text"),
            doc.text(LOG_X + LOG_W - 16, top + 21, short_hash(tag + detail), "mono", 10, "muted", "end"),
            doc.text(LOG_X + 16, top + 41, detail, "serif", 13, "muted"),
            "</g>",
        )


def build(doc: Doc) -> None:
    doc.add(lift(doc, 0), doc.text(X, 72, KICKER, "display", 15, "muted"), "</g>")
    _name(doc)
    _log(doc)


SPEC = {
    "name": "hero",
    "size": (W, H),
    "title": "Mrityunjay Singh — AI systems engineer",
    "desc": "Builds machine-learning systems that run somewhere real. Recent log: provisional patent "
    "IN202611015895; Scrapling #414 merged; MusicBrainz Picard fixes merged; Gluvok plate reader, weighbridge "
    "and cloud ingest shipped; Argus Rust port in review.",
    "build": build,
}
