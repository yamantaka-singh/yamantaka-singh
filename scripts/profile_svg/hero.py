"""Hero: the name rises in letter by letter, then a short log of recent work appends beside it."""

from __future__ import annotations

from core import EASE, Doc, draw_on, short_hash

W = 1200
X = 48
NAME_LINES = ("MRITYUNJAY", "SINGH")
NAME_MAX_WIDTH = 680
KICKER = "AI systems engineer · edge AI, ML systems, agents and MCP, MLOps"
TAGLINE = "Builds machine-learning systems that run somewhere real"

LOG = (
    ("Patent", "IN202611015895 · cognitive-state estimation"),
    ("Merged", "Scrapling #414 · MCP server auth by default"),
    ("Merged", "MusicBrainz Picard · rate limits, ID3, artist credits"),
    ("Shipped", "Gluvok · plate reader, weighbridge, cloud ingest"),
    ("In review", "Argus → Rust · same output on every golden image"),
)

LOG_X, LOG_W, LOG_TOP, ROW_H, ROW_GAP = 772, 380, 96, 48, 12


def _css(doc: Doc) -> None:
    doc.style(
        "@keyframes rise{from{transform:translateY(var(--d));opacity:0}}"
        f".L{{animation:rise .9s {EASE} both}}"
        "@keyframes fade{from{opacity:0;transform:translateY(8px)}}"
        f".F{{animation:fade .6s {EASE} both}}"
    )


def _name(doc: Doc) -> float:
    size = round(min(156, min(NAME_MAX_WIDTH / doc.width(n, "display", 1) for n in NAME_LINES)), 1)
    first = round(96 + size * 0.76)
    baselines = (first, round(first + size * 0.9))
    end_x = X
    for row, (word, base) in enumerate(zip(NAME_LINES, baselines)):
        top = base - size * 0.8
        clip = (
            f'<clipPath id="slot{row}"><rect x="{X - 8}" y="{top:.0f}" width="{NAME_MAX_WIDTH + 64}" '
            f'height="{size * 0.8 + 8:.0f}"/></clipPath><g clip-path="url(#slot{row})">'
        )
        parts = [clip]
        x = float(X)
        for i, ch in enumerate(word):
            style = f"--d:{size * 0.85:.0f}px;animation-delay:{0.2 + row * 0.3 + i * 0.05:.2f}s"
            parts.append(doc.text(x, base, ch, "display", size, "text", cls="L", style=style))
            x += doc.width(ch, "display", size)
        parts.append("</g>")
        doc.add("".join(parts))
        end_x = x
    dot = round(size * 0.12)
    doc.add(
        f'<rect class="F" style="animation-delay:1s" x="{end_x + 8:.0f}" y="{baselines[1] - dot}" '
        f'width="{dot}" height="{dot}" fill="{doc.c("accent")}"/>',
        doc.text(X, baselines[1] + 56, TAGLINE, "serif", 32, "text", cls="F", style="animation-delay:1.1s"),
    )
    return baselines[1] + 56


def _log(doc: Doc) -> None:
    spine_x = LOG_X - 20
    spine_len = (len(LOG) - 1) * (ROW_H + ROW_GAP)
    spine = draw_on(doc, "spine", spine_len, 1.6, 1.2)
    doc.add(
        doc.text(LOG_X, 72, "Recent log", "mono", 12, "muted", cls="F", style="animation-delay:1.1s"),
        f'<path class="{spine}" d="M{spine_x} {LOG_TOP + ROW_H / 2}v{spine_len}" stroke="{doc.c("line")}" '
        'stroke-width="1.5"/>',
    )
    for i, (tag, detail) in enumerate(LOG):
        top = LOG_TOP + i * (ROW_H + ROW_GAP)
        doc.add(
            f'<g class="F" style="animation-delay:{1.2 + i * 0.25:.2f}s">',
            f'<circle cx="{spine_x}" cy="{top + ROW_H / 2}" r="4" fill="{doc.c("bg")}" stroke="{doc.c("muted")}" '
            'stroke-width="1.5"/>',
            f'<rect x="{LOG_X}" y="{top}" width="{LOG_W}" height="{ROW_H}" fill="{doc.c("panel")}" '
            f'stroke="{doc.c("line")}"/>',
            doc.text(LOG_X + 16, top + 20, tag, "mono", 12, "text"),
            doc.text(LOG_X + LOG_W - 16, top + 20, short_hash(tag + detail), "mono", 10, "muted", "end"),
            doc.text(LOG_X + 16, top + 38, detail, "mono", 11, "muted"),
            "</g>",
        )


def build(doc: Doc) -> None:
    _css(doc)
    doc.add(doc.text(X, 72, KICKER, "mono", 13, "muted", cls="F"))
    _name(doc)
    _log(doc)


SPEC = {
    "name": "hero",
    "size": (W, 448),
    "title": "Mrityunjay Singh — AI systems engineer",
    "desc": "Builds machine-learning systems that run somewhere real. Recent log: provisional patent "
    "IN202611015895; Scrapling #414 merged; MusicBrainz Picard fixes merged; Gluvok plate reader, weighbridge "
    "and cloud ingest shipped; Argus Rust port in review.",
    "build": build,
}
