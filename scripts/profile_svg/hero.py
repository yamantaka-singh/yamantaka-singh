"""Hero banner: staggered name reveal, print-misregistration outline, append-only ledger, ticker."""

from __future__ import annotations

from core import Doc, crop_marks, draw_on, grid_pattern, short_hash

W, H = 1200, 540
NAME_LINES = ("MRITYUNJAY", "SINGH")
NAME_MAX_WIDTH = 690
TAGLINE = "builds machine-learning systems that run somewhere real."
KICKER = ("AI SYSTEMS ENGINEER", "  /  EDGE AI · ML SYSTEMS · AGENTS & MCP · MLOPS")

LEDGER = (
    ("PATENT", "IN202611015895 · cognitive-state estimation"),
    ("MERGED", "Scrapling #414 · MCP server auth by default"),
    ("MERGED", "MusicBrainz Picard · 4 PRs · rate limits, ID3"),
    ("SHIPPED", "gluvok · 17 PRs merged, edge to cloud"),
    ("PARITY", "Argus → Rust · 57/57 goldens identical"),
)

TICKER = (
    "PYTHON", "TYPESCRIPT", "C++", "OPENVINO", "ONNX RUNTIME", "YOLO", "MEDIAPIPE", "PYTORCH",
    "XGBOOST", "FASTAPI", "POSTGRESQL", "SQLITE", "CLOUDFLARE WORKERS", "SUPABASE",
    "CLAUDE CODE", "MCP", "ED25519", "RASPBERRY PI 5",
)


def _css(doc: Doc) -> None:
    doc.style(
        "@keyframes rise{from{transform:translateY(var(--d));opacity:0}to{transform:none;opacity:1}}"
        ".L{animation:rise .9s cubic-bezier(.2,.9,.1,1) both}"
        "@keyframes fade{from{opacity:0;transform:translateX(-14px)}}"
        ".F{animation:fade .8s cubic-bezier(.2,.9,.1,1) both}"
        "@keyframes reg{0%{opacity:0;transform:translate(14px,10px)}100%{opacity:.75;transform:translate(4px,4px)}}"
        "@keyframes jitter{0%,90%,100%{transform:translate(4px,4px)}92%{transform:translate(-3px,5px)}"
        "94%{transform:translate(7px,2px)}96%{transform:translate(4px,4px)}}"
        ".REG{opacity:.75;transform:translate(4px,4px);"
        "animation:reg 1s cubic-bezier(.2,.9,.1,1) 1.5s both,jitter 7s steps(1) 3s infinite}"
        "@keyframes blink{50%{opacity:0}}"
        ".BL{animation:blink 1.1s steps(1) infinite}"
        "@keyframes pop{0%{opacity:0;transform:translateX(18px)}60%{opacity:1}100%{transform:none}}"
        ".E{animation:pop .7s cubic-bezier(.2,.9,.1,1) both}"
        "@keyframes flash{0%,40%{stroke:var(--a)}100%{stroke:var(--l)}}"
        ".EB{animation:flash 1.2s ease-out both}"
        "@keyframes scan{from{transform:translateY(-20px)}to{transform:translateY(560px)}}"
        ".SCAN{animation:scan 7s linear infinite}"
    )


def _meta(doc: Doc) -> None:
    line = draw_on(doc, "hair", W - 48, 1.2, 0)
    doc.add(
        doc.text(48, 46, "MS/2029 — BUILD LOG", "mono", 11, "muted", ls=2, cls="F"),
        doc.text(W - 48, 46, "REV 2026.12 · SHEET 01 OF 01", "mono", 11, "muted", "end", ls=2, cls="F"),
        f'<path class="{line}" d="M24 62H{W - 24}" stroke="{doc.c("line")}" stroke-width="1"/>',
    )


def _kicker(doc: Doc) -> None:
    lead, rest = KICKER
    lead_w = doc.width(lead, "monob", 13, 2.5)
    total = lead_w + doc.width(rest, "mono", 13, 1.5)
    doc.add(
        f'<defs><clipPath id="kc"><rect x="48" y="96" width="0" height="24">'
        f'<animate attributeName="width" from="0" to="{total + 20:.0f}" begin="0.3s" dur="1.1s" fill="freeze"/>'
        f"</rect></clipPath></defs>",
        '<g clip-path="url(#kc)">',
        doc.text(48, 113, lead, "monob", 13, "accent", ls=2.5),
        doc.text(48 + lead_w, 113, rest, "mono", 13, "muted", ls=1.5),
        "</g>",
        f'<rect x="48" y="100" width="8" height="16" fill="{doc.c("accent")}">'
        f'<animate attributeName="x" from="48" to="{48 + total + 6:.0f}" begin="0.3s" dur="1.1s" fill="freeze"/>'
        '<animate attributeName="opacity" values="1;0" dur="1.1s" calcMode="discrete" repeatCount="indefinite"/>'
        "</rect>",
    )


def _name(doc: Doc) -> None:
    size = round(min(150, min(NAME_MAX_WIDTH / doc.width(n, "display", 1) for n in NAME_LINES)), 1)
    baselines = (258, round(258 + size * 0.9))
    solid, outline = [], []
    end_x = 48.0
    for row, (word, base) in enumerate(zip(NAME_LINES, baselines)):
        x = 48.0
        top = base - size * 0.8
        solid.append(
            f'<clipPath id="slot{row}"><rect x="40" y="{top:.0f}" width="{NAME_MAX_WIDTH + 60}" '
            f'height="{size * 0.8 + 8:.0f}"/></clipPath><g clip-path="url(#slot{row})">'
        )
        for i, ch in enumerate(word):
            delay = 0.5 + row * 0.35 + i * 0.055
            style = f"--d:{size * 0.85:.0f}px;animation-delay:{delay:.3f}s"
            solid.append(doc.text(x, base, ch, "display", size, "text", cls="L", style=style))
            outline.append(
                doc.text(x, base, ch, "display", size, "none",
                         extra=f'stroke="{doc.c("accent")}" stroke-width="1.4"')
            )
            x += doc.width(ch, "display", size)
        solid.append("</g>")
        end_x = x
    dot = size * 0.13
    doc.add(
        f'<g class="REG">{"".join(outline)}</g>',
        "".join(solid),
        f'<rect class="BL" x="{end_x + 10:.0f}" y="{baselines[1] - dot:.0f}" width="{dot:.0f}" '
        f'height="{dot:.0f}" fill="{doc.c("accent")}"/>',
        doc.text(48, baselines[1] + 58, TAGLINE, "serif", 31, "text", cls="F", style="animation-delay:1.7s"),
    )


def _ledger(doc: Doc) -> None:
    x0, w, y0, h, gap = 772, 380, 128, 50, 11
    spine_x = x0 - 18
    spine_len = (len(LEDGER) - 1) * (h + gap)
    spine = draw_on(doc, "spine", spine_len, 1.8, 1.9)
    doc.add(
        doc.text(x0, 110, "LEDGER", "monob", 11, "accent", ls=2.5, cls="F", style="animation-delay:1.8s"),
        doc.text(x0 + 70, 110, "append-only · ed25519-signed", "mono", 11, "muted", ls=1, cls="F",
                 style="animation-delay:1.8s"),
        f'<path class="{spine}" d="M{spine_x} {y0 + h / 2}v{spine_len}" stroke="{doc.c("line")}" stroke-width="1.5"/>',
    )
    for i, (tag, detail) in enumerate(LEDGER):
        top = y0 + i * (h + gap)
        style = f"animation-delay:{1.9 + i * 0.32:.2f}s"
        doc.add(
            f'<g class="E" style="{style}">',
            f'<circle cx="{spine_x}" cy="{top + h / 2}" r="4" fill="{doc.c("bg")}" '
            f'stroke="{doc.c("accent")}" stroke-width="1.5"/>',
            f'<rect class="EB" style="--a:{doc.c("accent")};--l:{doc.c("line")};{style}" x="{x0}" y="{top}" '
            f'width="{w}" height="{h}" fill="{doc.c("panel")}" stroke="{doc.c("line")}"/>',
            doc.text(x0 + 14, top + 20, f"#{i + 1:02d}", "monob", 11, "accent", ls=1),
            doc.text(x0 + 50, top + 20, tag, "monob", 12, "text", ls=1.5),
            doc.text(x0 + w - 14, top + 20, short_hash(tag + detail), "mono", 10, "muted", "end"),
            doc.text(x0 + 14, top + 39, detail, "mono", 12, "muted"),
            "</g>",
        )
    pulse_top = y0 + h / 2
    doc.add(
        f'<circle cx="{spine_x}" cy="{pulse_top}" r="3" fill="{doc.c("accent")}" opacity="0">'
        f'<animate attributeName="cy" values="{pulse_top};{pulse_top + spine_len}" dur="3s" begin="4s" '
        'repeatCount="indefinite"/>'
        '<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.1;.85;1" dur="3s" begin="4s" '
        'repeatCount="indefinite"/></circle>',
        doc.text(x0, y0 + len(LEDGER) * (h + gap) + 12, "✓ 5/5 entries verified · chain intact", "mono", 12,
                 "ok", cls="F", style="animation-delay:3.7s"),
    )


def _ticker(doc: Doc) -> None:
    y, band = 486, 40
    phrase = "  ·  ".join(TICKER) + "  ·  "
    span = doc.width(phrase, "monob", 13, 2)
    doc.style(
        f"@keyframes tick{{to{{transform:translateX(-{span:.1f}px)}}}}"
        f".TK{{animation:tick {span / 38:.1f}s linear infinite}}"
    )
    copies = "".join(doc.text(span * k, y + 25, phrase, "monob", 13, "onaccent", ls=2) for k in range(3))
    doc.add(
        f'<rect x="0" y="{y}" width="{W}" height="{band}" fill="{doc.c("accent")}"/>',
        f'<g class="TK">{copies}</g>',
    )


def build(doc: Doc) -> None:
    _css(doc)
    doc.add(grid_pattern(doc), crop_marks(doc))
    doc.add(f'<rect class="SCAN" x="0" y="0" width="{W}" height="2" fill="{doc.c("accent")}" opacity=".08"/>')
    _meta(doc)
    _kicker(doc)
    _name(doc)
    _ledger(doc)
    _ticker(doc)


SPEC = {
    "name": "hero",
    "size": (W, H),
    "title": "Mrityunjay Singh — AI Systems Engineer",
    "desc": "Edge AI, ML systems, agents and MCP, MLOps. Ledger: provisional patent IN202611015895; "
    "Scrapling #414 merged; 4 PRs merged in MusicBrainz Picard; 17 PRs merged at gluvok; "
    "Argus Rust port at 57/57 golden parity.",
    "build": build,
}
