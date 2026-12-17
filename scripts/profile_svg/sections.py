"""Section headers, the stack sheet and the signed footer."""

from __future__ import annotations

from core import Doc, crop_marks, draw_on, grid_pattern

W = 1200

HEADERS = (
    ("01", "SYSTEMS", "running somewhere real"),
    ("02", "UPSTREAM", "fixes in projects I don't own"),
    ("03", "METHOD", "spec first · agent executes · evidence decides"),
    ("04", "RESEARCH", "patent · paper"),
    ("05", "STACK", "what I actually reach for"),
    ("06", "ACTIVITY", "regenerated nightly by actions"),
)

STACK = (
    ("LANGUAGES", "Python · TypeScript · JavaScript · C++ · C · SQL · Bash · GLSL"),
    ("AI / ML", "PyTorch · XGBoost · scikit-learn · NumPy · computer vision · OCR · MediaPipe · distillation"),
    ("INFERENCE", "OpenVINO · ONNX Runtime · YOLO · Raspberry Pi 5 · Docker · model versioning"),
    ("AGENTS", "Claude Code · MCP · multi-agent workflows · skills & hooks · structured outputs"),
    ("BACKEND / OPS", "FastAPI · PostgreSQL · SQLite · GitHub Actions · pytest · Cloudflare Workers · Supabase"),
    ("CLOUD", "Google Cloud · Vertex AI · BigQuery"),
    ("SECURITY", "Ed25519 · Merkle proofs · RLS / RBAC · rate limiting · idempotent APIs"),
)


def _header(idx: str, title: str, note: str):
    def build(doc: Doc) -> None:
        title_w = doc.width(title, "display", 44, 3)
        note_w = doc.width(note, "mono", 12)
        x1, x2 = 104 + title_w + 28, W - 40 - note_w - 24
        line = draw_on(doc, "hl", x2 - x1, 1.1, 0.2)
        doc.style(
            "@keyframes sin{from{opacity:0;transform:translateY(16px)}}"
            ".SI{animation:sin .7s cubic-bezier(.2,.9,.1,1) both}"
            "@keyframes sq{0%,60%{opacity:1}61%,100%{opacity:0}}.SQ{animation:sq 1.2s steps(1) 1.3s infinite}"
        )
        doc.add(
            doc.text(40, 58, idx, "display", 44, "accent", cls="SI"),
            doc.text(104, 58, title, "display", 44, "text", ls=3, cls="SI", style="animation-delay:.08s"),
            f'<path class="{line}" d="M{x1:.0f} 42H{x2:.0f}" stroke="{doc.c("line")}" stroke-width="1.5"/>',
            f'<rect class="SQ" x="{x2 - 8:.0f}" y="38" width="8" height="8" fill="{doc.c("accent")}"/>',
            doc.text(W - 40, 47, note, "mono", 12, "muted", "end", cls="SI", style="animation-delay:.3s"),
        )

    return {"name": f"section-{idx}", "size": (W, 80), "title": f"{idx} {title}", "desc": note, "build": build}


def _stack(doc: Doc) -> None:
    doc.style(
        "@keyframes row{from{opacity:0;transform:translateX(-18px)}}"
        ".ROW{animation:row .7s cubic-bezier(.2,.9,.1,1) both}"
    )
    doc.add(grid_pattern(doc), crop_marks(doc))
    for i, (label, items) in enumerate(STACK):
        y = 64 + i * 46
        if doc.width(items, "mono", 13) > W - 270:
            raise ValueError(f"stack row too wide: {label}")
        style = f"animation-delay:{0.15 + i * 0.12:.2f}s"
        doc.add(
            f'<g class="ROW" style="{style}">',
            doc.text(40, y, label, "monob", 11, "accent", ls=2.5),
            doc.text(230, y, items, "mono", 13, "text"),
            "</g>",
            f'<path class="{draw_on(doc, f"sr{i}", W - 80, 0.9, 0.2 + i * 0.12)}" d="M40 {y + 18}H{W - 40}" '
            f'stroke="{doc.c("line")}"/>',
        )


def _footer(doc: Doc) -> None:
    text = "— signed, Mrityunjay Singh"
    text_w = doc.width(text, "serif", 44)
    doc.style("@keyframes cur{50%{opacity:0}}.CU{animation:cur 1s steps(1) infinite}")
    doc.add(
        grid_pattern(doc),
        crop_marks(doc),
        f'<defs><clipPath id="sig"><rect x="40" y="20" width="0" height="80">'
        f'<animate attributeName="width" from="0" to="{text_w + 10:.0f}" begin=".2s" dur="1.6s" fill="freeze" '
        'calcMode="spline" keySplines=".6 0 .3 1" keyTimes="0;1"/></rect></clipPath></defs>',
        f'<g clip-path="url(#sig)">{doc.text(40, 76, text, "serif", 44, "text")}</g>',
        f'<rect class="CU" x="{48 + text_w:.0f}" y="44" width="12" height="36" fill="{doc.c("accent")}"/>',
        doc.text(40, 112, "B.E. (Hons.) Computer Science (AI & ML) · Chandigarh University · 2025–2029", "mono",
                 11, "muted"),
        doc.text(W - 40, 76, "SPEC FIRST", "monob", 11, "accent", "end", ls=2.5),
        doc.text(W - 40, 96, "agent executes · evidence decides", "mono", 11, "muted", "end"),
    )


SPECS = [
    *(_header(*h) for h in HEADERS),
    {"name": "stack", "size": (W, 64 + len(STACK) * 46), "title": "Stack",
     "desc": "; ".join(f"{label}: {items}" for label, items in STACK), "build": _stack},
    {"name": "footer", "size": (W, 140), "title": "Signed, Mrityunjay Singh",
     "desc": "B.E. (Hons.) Computer Science (AI and ML), Chandigarh University, 2025 to 2029.", "build": _footer},
]
