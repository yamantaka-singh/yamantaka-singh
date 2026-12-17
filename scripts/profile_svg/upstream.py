"""Upstream contributions drawn as a git graph: each PR branches in from below and merges into a lane."""

from __future__ import annotations

from core import Doc, crop_marks, draw_on, grid_pattern

W, H = 1200, 380
LANE_X0, LANE_X1 = 300, 1160
NODE_X0, NODE_STEP = 350, 86

# (repo label, what the project is, [(pr number, merged?)]) — numbers from `gh search prs --author yamantaka-singh`.
LANES = (
    ("SCRAPLING", "adaptive web-scraping framework", ((414, True), (417, True))),
    ("MUSICBRAINZ PICARD", "cross-platform music tagger",
     ((3693, True), (3695, True), (3698, True), (3699, False), (3701, True),
      (3703, False), (3704, False), (3705, False), (3706, False))),
    ("NETFLIX METAFLOW", "build and deploy ML systems", ((3501, False), (3502, False))),
    ("LISTENBRAINZ MOBILE", "listening history on Android", tuple((n, False) for n in range(781, 786))),
)


def _css(doc: Doc) -> None:
    doc.style(
        "@keyframes npop{from{transform:scale(0)}to{transform:scale(1)}}"
        ".N{transform-box:fill-box;transform-origin:center;animation:npop .45s cubic-bezier(.3,1.6,.5,1) both}"
        "@keyframes ring{0%{transform:scale(1);opacity:.8}100%{transform:scale(2.6);opacity:0}}"
        ".R{transform-box:fill-box;transform-origin:center;animation:ring 2s ease-out infinite}"
        "@keyframes head{from{transform:translateX(0)}to{transform:translateX(860px)}}"
        ".HD{animation:head 6s linear infinite}"
    )


def _lane(doc: Doc, row: int, label: str, stats: str, prs) -> None:
    y = 108 + row * 72
    base = 0.2 + row * 0.15
    lane = draw_on(doc, f"ln{row}", LANE_X1 - LANE_X0, 1.1, base)
    doc.add(
        doc.text(40, y + 6, label, "display", 24, "text", ls=1),
        doc.text(40, y + 25, stats, "mono", 11, "muted"),
        f'<path class="{lane}" d="M{LANE_X0} {y}H{LANE_X1}" stroke="{doc.c("line")}" stroke-width="2"/>',
        f'<rect class="HD" style="animation-delay:{row * 1.3:.1f}s" x="{LANE_X0}" y="{y - 1.5}" width="18" '
        f'height="3" fill="{doc.c("accent")}" opacity=".5"/>',
    )
    for j, (num, merged) in enumerate(prs):
        x = NODE_X0 + j * NODE_STEP
        delay = base + 0.9 + j * 0.11
        branch = draw_on(doc, f"br{row}_{j}", 60, 0.5, delay)
        color = doc.c("accent") if merged else doc.c("text")
        doc.add(
            f'<path class="{branch}" d="M{x - 38} {y + 30}C{x - 12} {y + 30} {x} {y + 22} {x} {y}" fill="none" '
            f'stroke="{color}" stroke-width="1.5" opacity="{1 if merged else .55}"/>',
            doc.text(x, y - 14, f"#{num}", "mono", 11, "text" if merged else "muted", "middle"),
        )
        node_style = f'style="animation-delay:{delay + 0.4:.2f}s"'
        if merged:
            doc.add(f'<circle class="N" {node_style} cx="{x}" cy="{y}" r="7" fill="{color}"/>')
        else:
            doc.add(
                f'<circle class="R" style="animation-delay:{j * 0.25:.2f}s" cx="{x}" cy="{y}" r="7" fill="none" '
                f'stroke="{doc.c("muted")}"/>',
                f'<circle class="N" {node_style} cx="{x}" cy="{y}" r="7" fill="{doc.c("bg")}" '
                f'stroke="{color}" stroke-width="2"/>',
            )


def build(doc: Doc) -> None:
    _css(doc)
    doc.add(grid_pattern(doc), crop_marks(doc))
    doc.add(
        doc.text(40, 46, "UPSTREAM", "monob", 11, "accent", ls=2.5),
        doc.text(124, 46, "pull requests in projects I don't own", "mono", 13, "text"),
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
    "desc": "Scrapling (109k stars): #414 and #417 merged. MusicBrainz Picard (5.4k stars): #3693, #3695, #3698, "
    "#3701 merged; #3699, #3703, #3704, #3705, #3706 open. Netflix Metaflow (10.4k stars): #3501, #3502 open. "
    "ListenBrainz Mobile: #781 to #785 open.",
    "build": build,
}
