"""Four project cards, each with its own looping micro-visualisation."""

from __future__ import annotations

import random

from core import Doc, ink_rect, lift, short_hash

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
    doc.style(
        "@keyframes gwave{0%{fill:var(--m)}8%{fill:var(--a)}30%,100%{fill:var(--m)}}"
        ".GD{animation:gwave 3s linear infinite}"
        "@keyframes gscan{from{transform:translateX(0)}to{transform:translateX(266px)}}"
        ".GS{animation:gscan 3s linear infinite}"
        "@keyframes gfly{from{transform:translateX(0);opacity:0}20%{opacity:1}to{transform:translateX(46px);opacity:0}}"
        ".GF{animation:gfly 1.2s linear infinite}"
    )
    acc, muted = doc.c("accent"), doc.c("muted")
    doc.add(
        f'<circle cx="74" cy="176" r="34" fill="none" stroke="{acc}" stroke-width="1.5"/>',
        doc.text(74, 174, "LLM", "mono", 13, "text", "middle"),
        doc.text(74, 190, "teacher", "mono", 10, "muted", "middle"),
        doc.text(74, 230, "Nemotron 550B", "mono", 10, "muted", "middle"),
        f'<rect x="156" y="156" width="112" height="40" fill="{doc.c("bg")}" stroke="{doc.c("line")}"/>',
        doc.text(212, 174, "NumPy GBR", "mono", 12, "text", "middle"),
        doc.text(212, 189, "student", "mono", 10, "muted", "middle"),
    )
    for i in range(3):
        doc.add(f'<circle class="GF" style="animation-delay:{i * 0.4:.1f}s" cx="110" cy="176" r="2.5" fill="{acc}"/>')
    strike_w = doc.width("stars · forks", "mono", 11)
    doc.add(
        f'<path d="M161 210l1.8 3.7 4 .6-2.9 2.8.7 4-3.6-1.9-3.6 1.9.7-4-2.9-2.8 4-.6z" fill="{acc}"/>',
        doc.text(170, 222, "stars · forks", "mono", 11, "muted"),
        f'<path d="M168 218H{172 + strike_w:.0f}" stroke="{acc}" stroke-width="1.5"/>',
        doc.text(156, 240, "hidden from teacher + student", "mono", 10, "accent"),
        f'<path d="M270 176H296" stroke="{doc.c("line")}" stroke-dasharray="3 3"/>',
    )
    rng = random.Random(95384)
    dots = []
    while len(dots) < 170:
        x, y = rng.uniform(-1, 1), rng.uniform(-1, 1)
        if x * x + y * y <= 1:
            dots.append((433 + x * 128, 184 + y * 62, rng.choice((1.3, 1.6, 2.1))))
    for x, y, r in dots:
        delay = (x - 300) / 266 * 3
        doc.add(
            f'<circle class="GD" style="--m:{muted};--a:{acc};animation-delay:{delay:.2f}s" '
            f'cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{muted}"/>'
        )
    doc.add(f'<rect class="GS" x="300" y="118" width="1.5" height="132" fill="{acc}" opacity=".55"/>')
    _frame(doc, "02", "GitGlobe", "LLM-distilled semantic map of open source",
           "↗ live demo", ("An LLM teacher grades repositories; a student model I wrote spreads it to",
                           "all of open source with stars hidden, then lays it out as a 3-D map."))


BAS_LOG = (("aspirate", "done", "ok"), ("dispense", "done", "ok"), ("mix", "retried", "warn"),
           ("seal", "out of order", "warn"))


def _bas_css(doc: Doc, dur: float) -> None:
    lines = "".join(
        f"@keyframes bl{i}{{0%,{_pct(0.6 + i * 1.1, dur)}{{opacity:0;transform:translateX(10px)}}"
        f"{_pct(0.9 + i * 1.1, dur)},{_pct(7.4, dur)}{{opacity:1;transform:none}}{_pct(7.7, dur)},100%{{opacity:0}}}}"
        f".BL{i}{{animation:bl{i} {dur}s infinite}}"
        for i in range(len(BAS_LOG))
    )
    doc.style(
        "@keyframes barm{from{transform:rotate(-28deg)}to{transform:rotate(14deg)}}"
        ".BA{transform-box:view-box;transform-origin:150px 192px;animation:barm 1.6s ease-in-out infinite alternate}"
        + lines

    )


def _bas_figure(doc: Doc) -> None:
    acc, ink, muted = doc.c("accent"), doc.c("text"), doc.c("muted")
    bones = ((110, 151, 88, 166), (110, 151, 132, 166), (88, 166, 80, 196), (80, 196, 86, 224),
             (132, 166, 150, 192), (88, 166, 96, 226), (132, 166, 124, 226), (96, 226, 124, 226))
    joints = ((88, 166), (132, 166), (80, 196), (86, 224), (150, 192), (96, 226), (124, 226))
    hand = ((178, 204, 3), (185, 200, 2), (186, 207, 2))
    doc.add(
        f'<circle cx="110" cy="138" r="11" fill="none" stroke="{ink}" stroke-width="1.5"/>',
        *(f'<path d="M{a} {b}L{c} {d}" stroke="{ink}" stroke-width="1.5"/>' for a, b, c, d in bones),
        *(f'<circle cx="{x}" cy="{y}" r="3" fill="{acc}"/>' for x, y in joints),
        f'<g class="BA"><path d="M150 192L178 204" stroke="{ink}" stroke-width="1.5"/>',
        *(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{acc}"/>' for x, y, r in hand),
        "</g>",
        f'<path d="M40 244H210" stroke="{muted}" stroke-width="1.5"/>',
        f'<rect x="182" y="226" width="12" height="18" fill="none" stroke="{muted}"/>',
        f'<path d="M58 122h-8v8M170 122h8v8M58 252h-8v-8M170 252h8v-8" fill="none" stroke="{muted}"/>',
        doc.text(50, 116, "pose 33 · hands 21", "mono", 9, "muted"),
    )


def _bas(doc: Doc) -> None:
    _bas_css(doc, 8.0)
    _bas_figure(doc)
    x0 = 236
    doc.add(
        doc.text(x0, 128, "Step log", "mono", 10, "text"),
        doc.text(x0 + 64, 128, "demo protocol · hash-chained", "mono", 10, "muted"),
    )
    for i, (step, state, color) in enumerate(BAS_LOG):
        y = 154 + i * 22
        doc.add(
            f'<g class="BL{i}">',
            doc.text(x0, y, f"{i + 1:02d}", "mono", 11, "muted"),
            doc.text(x0 + 26, y, step, "mono", 12, "text"),
            doc.text(x0 + 116, y, state, "mono", 11, color),
            doc.text(W - PAD, y, short_hash(f"{i}{step}{state}"), "mono", 10, "muted", "end"),
            "</g>",
        )
    doc.add(
        doc.text(x0, 252, "payload guard: no frame or raw landmark leaves", "mono", 10, "ok"),
    )
    _frame(doc, "03", "BAS", "procedure tracking for crewed space stations",
           "ISRO SIH26174 · private", ("Watches an astronaut run a lab protocol and writes a signed step log,",
                                       "never video. Skipped, retried or out-of-order steps get flagged."))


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
        doc.text(W - PAD, 182, "57/57", "display", 40, "ok", "end"),
        doc.text(W - PAD, 200, "identical", "mono", 10, "muted", "end"),
        doc.text(PAD, 232, "one cell = one golden image, recorded from the python service", "mono", 10, "muted"),
        doc.text(PAD, 250, "PR #41 in review · ships with a ~90 min reviewer guide", "mono", 10, "muted"),
    )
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
    _spec("card-unlearn", "UnlearnShield", "Exact SISA machine unlearning: erase a record, retrain one shard from a "
          "rollback point, emit an Ed25519-signed certificate with a sparse-Merkle absence proof. 2M PaySim "
          "transactions, average precision 0.8347, repeat erasure 0.2 s (was 42 s), 241 tests.", _unlearn),
    _spec("card-gitglobe", "GitGlobe", "An LLM teacher scores a sample; a NumPy gradient-boosted student extends it "
          "to 95,384 repositories with stars and forks hidden. Held-out R² 0.21–0.44, PageRank over 234,640 "
          "nodes, 446 tests.", _gitglobe),
    _spec("card-bas", "BAS", "Pose and hand landmarks turn a lab protocol into a signed, hash-chained step log under "
          "3 KB; no video leaves the station. Under 0.1 ms per window, 105 tests. ISRO problem SIH26174.", _bas),
    _spec("card-argus", "Argus Rust port", "Argus plate-reader pipeline ported to Rust and checked against 57 golden "
          "images recorded from the Python service: 57/57 identical. Uploads capped at 8 in flight with a "
          "60 s timeout for a 4 GB Raspberry Pi 5.", _argus),
]
