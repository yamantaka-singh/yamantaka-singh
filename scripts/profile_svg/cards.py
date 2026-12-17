"""Four project cards, each with its own looping micro-visualisation."""

from __future__ import annotations

from core import Doc, ink_rect, lift
from viz_capture import bas_viz
from viz_globe import gitglobe_viz

W, H = 590, 340
PAD = 24


def _pct(t: float, dur: float) -> str:
    return f"{100 * t / dur:.2f}%"


def _panel(doc: Doc) -> None:
    doc.add(ink_rect(doc, 1, 1, W - 2, H - 2, 0.1, rx=16, dur=1.3))


def _frame(doc: Doc, idx: str, title: str, subtitle: str, link: str, about: tuple[str, ...]) -> None:
    """Card chrome. `about` is the plain-language description the animation above illustrates."""
    doc.add(
        doc.text(PAD, 36, idx, "mono", 11, "muted"),
        doc.text(W - PAD, 36, link, "mono", 11, "muted", "end"),
        doc.text(PAD, 78, title, "display", 34, "text"),
        doc.text(PAD, 101, subtitle, "mono", 12, "muted"),
        f'<path d="M{PAD} 272H{W - PAD}" stroke="{doc.c("line")}"/>',
    )
    for i, line in enumerate(about):
        if doc.width(line, "body", 14.5) > W - 2 * PAD:
            raise ValueError(f"card description line too wide: {line!r}")
        doc.add(doc.text(PAD, 299 + i * 22, line, "body", 14.5, "text"))


def _unlearn(doc: Doc) -> None:
    dur = 7.0

    def p(t: float) -> str:
        return _pct(t, dur)

    doc.style(
        f"@keyframes udot{{0%,{p(0.6)}{{opacity:0}}{p(0.7)},{p(1.2)}{{opacity:1}}{p(1.3)},100%{{opacity:0}}}}"
        f".UD{{opacity:0;animation:udot {dur}s infinite}}"
        f"@keyframes uroll{{0%,{p(1.0)}{{opacity:0}}{p(1.1)},{p(3.8)}{{opacity:1}}{p(3.9)},100%{{opacity:0}}}}"
        f".UR{{opacity:0;animation:uroll {dur}s infinite}}"
        f"@keyframes ucut{{0%,{p(1.2)}{{opacity:1;transform:none}}"
        f"{p(1.7)},{p(2.1)}{{opacity:0;transform:translateY(-28px)}}"
        f"{p(2.12)}{{opacity:0;transform:translateY(10px);fill:var(--ok)}}"
        f"{p(2.6)}{{opacity:1;transform:none;fill:var(--ok)}}{p(6.2)}{{fill:var(--ok)}}"
        f"{p(6.8)},100%{{opacity:1;fill:var(--l)}}}}"
        f".UC{{animation:ucut {dur}s infinite both}}"
        f"@keyframes ustamp{{0%,{p(3.6)}{{opacity:0;transform:rotate(-5deg) scale(1.25)}}"
        f"{p(3.8)},{p(6.4)}{{opacity:1;transform:rotate(-5deg) scale(1)}}{p(6.6)},100%{{opacity:0;transform:rotate(-5deg)}}}}"
        f".US{{opacity:0;transform-box:fill-box;transform-origin:center;animation:ustamp {dur}s infinite}}"
    )
    col_w, gap, sh, sg, bottom = 44, 18, 18, 4, 230
    target, cut_from = 3, 2
    for c in range(8):
        x = PAD + c * (col_w + gap)
        for s in range(5):
            y = bottom - (s + 1) * sh - s * sg
            attrs = ""
            if c == target and s >= cut_from:
                attrs = (f'class="UC" style="animation-delay:{(s - cut_from) * 0.12:.2f}s;'
                         f'--ok:{doc.c("ok")};--l:{doc.c("line")}" ')
            doc.add(f'<rect {attrs}x="{x}" y="{y}" width="{col_w}" height="{sh}" fill="{doc.c("line")}"/>')
        doc.add(doc.text(x + col_w / 2, 248, f"S{c + 1}", "mono", 10, "muted", "middle"))
    tx = PAD + target * (col_w + gap)
    cut_y = bottom - cut_from * (sh + sg) - sg / 2
    dot_y = bottom - (cut_from + 1) * sh - cut_from * sg + sh / 2
    doc.add(
        f'<circle class="UD" cx="{tx + col_w / 2}" cy="{dot_y}" r="5" fill="{doc.c("accent")}"/>',
        f'<g class="UR"><path d="M{tx - 8} {cut_y}H{tx + col_w + 8}" stroke="{doc.c("accent")}" '
        'stroke-width="2" stroke-dasharray="4 3"/>',
        doc.text(PAD, 120, "rollback → retrain 1 shard, not the model", "mono", 11, "accent"),
        "</g>",
        f'<g class="US"><rect x="334" y="136" width="226" height="62" fill="{doc.c("bg")}" '
        f'stroke="{doc.c("accent")}" stroke-width="2"/>',
        doc.text(348, 160, "Erasure certificate", "mono", 12, "accent"),
        doc.text(348, 180, "ed25519 ✓ · merkle absence", "mono", 11, "text"),
        "</g>",
    )
    _frame(doc, "01", "UnlearnShield", "exact machine unlearning for fraud models",
           "↗ unlearn-shield", ("Delete one person's data from a trained fraud model without retraining",
                                "it: roll back a single shard, retrain it, sign a certificate of erasure."))


def _gitglobe(doc: Doc) -> None:
    gitglobe_viz(doc)
    _frame(doc, "02", "GitGlobe", "LLM-distilled semantic map of open source",
           "↗ live demo", ("An LLM teacher grades repositories; a student model I wrote spreads it to",
                           "all of open source with stars hidden, then lays it out as a 3-D map."))


def _bas(doc: Doc) -> None:
    bas_viz(doc)
    _frame(doc, "03", "BAS", "procedure tracking for crewed space stations",
           "ISRO SIH26174 · private", ("Watches an astronaut run a lab protocol and writes a signed step log,",
                                       "never video. Skipped, retried or out-of-order steps get flagged."))


def _in_flight(doc: Doc) -> None:
    """Uploads are capped: the slots fill and the next request waits for one to free up."""
    doc.style(
        "@keyframes slot{0%{fill-opacity:0}4%,78%{fill-opacity:1}84%,100%{fill-opacity:0}}"
        ".SLOT{fill-opacity:0;animation:slot 4s infinite}"
        "@keyframes waiter{0%,32%{opacity:0}34%,78%{opacity:1}80%,100%{opacity:0}}"
        ".WAIT{opacity:0;animation:waiter 4s infinite}"
    )
    x0, y = PAD + 122, 243
    doc.add(doc.text(PAD, 252, "uploads in flight", "mono", 10, "muted"))
    for k in range(8):
        doc.add(f'<rect class="SLOT" style="animation-delay:{k * 0.15:.2f}s" x="{x0 + k * 14}" y="{y}" width="10" '
                f'height="10" rx="2" fill="{doc.c("blue")}" stroke="{doc.c("line")}"/>')
    qx = x0 + 8 * 14 + 10
    doc.add(
        f'<g class="WAIT"><rect x="{qx}" y="{y}" width="10" height="10" rx="2" fill="none" '
        f'stroke="{doc.c("warn")}" stroke-dasharray="2 2"/>'
        + doc.text(qx + 16, 252, "the next one waits for a free slot", "mono", 10, "warn") + "</g>"
    )


def _argus(doc: Doc) -> None:
    doc.style(
        "@keyframes acell{0%{transform:scaleY(1);fill:var(--p)}4%{transform:scaleY(.06);fill:var(--p)}"
        "4.1%{fill:var(--a)}8%{transform:scaleY(1);fill:var(--a)}14%,84%{transform:scaleY(1);fill:var(--o)}"
        "88%{transform:scaleY(.06);fill:var(--o)}88.1%{fill:var(--p)}92%,100%{transform:scaleY(1);fill:var(--p)}}"
        ".AC{transform-box:fill-box;transform-origin:center;animation:acell 6s infinite both}"
        "@keyframes ascan{0%{transform:translateX(0);opacity:1}38%{transform:translateX(437px);opacity:1}"
        "39%,100%{transform:translateX(437px);opacity:0}}"
        ".AS{animation:ascan 6s linear infinite}"
    )
    cell, gap, cols = 18, 5, 19
    vars_ = f'--p:{doc.c("bg")};--a:{doc.c("accent")};--o:{doc.c("ok")}'
    doc.add(
        doc.text(PAD, 128, "Python vs Rust", "mono", 10, "text"),
        doc.text(PAD + 100, 128, "/recognize compared at every stage", "mono", 10, "muted"),
    )
    for i in range(57):
        r, c = divmod(i, cols)
        doc.add(
            f'<rect class="AC" style="{vars_};animation-delay:{c * 0.12 + r * 0.04:.2f}s" x="{PAD + c * (cell + gap)}" '
            f'y="{142 + r * (cell + gap)}" width="{cell}" height="{cell}" fill="{doc.c("bg")}" '
            f'stroke="{doc.c("line")}"/>'
        )
    doc.add(f'<rect class="AS" x="{PAD - 4}" y="136" width="3" height="76" rx="1.5" fill="{doc.c("accent")}"/>')
    doc.add(
        doc.text(W - PAD, 182, "match", "display", 30, "ok", "end"),
        doc.text(W - PAD, 200, "every stage", "mono", 10, "muted", "end"),
        doc.text(PAD, 232, "one cell = one golden image, recorded from the python service", "mono", 10, "muted"),
    )
    _in_flight(doc)
    _frame(doc, "04", "Argus → Rust", "plate-reader pipeline, one binary for the Pi",
           "↗ gluvok/argus#41", ("The number-plate reader rewritten in Rust and checked image by image",
                                 "against the Python service it replaces, so the Pi runs one binary."))


def _spec(name: str, title: str, desc: str, fn) -> dict:
    def build(doc: Doc) -> None:
        _panel(doc)
        doc.add(lift(doc, 0.7))
        fn(doc)
        doc.add("</g>")

    return {"name": name, "size": (W, H), "title": title, "desc": desc, "build": build}


SPECS = [
    _spec("card-unlearn", "UnlearnShield", "Exact machine unlearning for fraud models: erase a person's data by rolling "
          "back and retraining a single shard, then issue an Ed25519-signed certificate with a sparse-Merkle "
          "absence proof.", _unlearn),
    _spec("card-gitglobe", "GitGlobe", "An LLM teacher grades repositories; a gradient-boosted student written in "
          "NumPy spreads the grades across open source with stars and forks hidden, ranks them with PageRank "
          "and lays them out as a rotating 3-D map.", _gitglobe),
    _spec("card-bas", "BAS", "Pose and hand landmarks turn an astronaut's lab protocol into a signed, "
          "hash-chained step log instead of video; skipped, retried or out-of-order steps are flagged, and no "
          "frame leaves the station. Built for an ISRO problem statement at Smart India Hackathon.", _bas),
    _spec("card-argus", "Argus Rust port", "The Argus plate-reader pipeline rewritten in Rust and checked image by "
          "image, at every stage, against the Python service it replaces; uploads are capped so the Raspberry "
          "Pi never runs out of memory.", _argus),
]
