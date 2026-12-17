"""BAS card visual: pose capture with a wrist trail, a hash-chained step log, and a payload guard."""

from __future__ import annotations

from core import Doc, short_hash

DUR = 8.0
LOG_X, LOG_Y, ROW = 236, 154, 22
HASH_X = 566
STEPS = (("aspirate", "done", "ok"), ("dispense", "done", "ok"), ("mix", "retried", "warn"),
         ("seal", "out of order", "warn"))
APPEAR = tuple(0.6 + i * 1.1 for i in range(len(STEPS)))  # seconds into the loop each step is logged
BONES = ((110, 151, 88, 166), (110, 151, 132, 166), (88, 166, 80, 196), (80, 196, 86, 224),
         (132, 166, 150, 192), (88, 166, 96, 226), (132, 166, 124, 226), (96, 226, 124, 226))
JOINTS = ((110, 151), (88, 166), (132, 166), (80, 196), (86, 224), (150, 192), (96, 226), (124, 226))
WRIST = (178, 204)


def _p(t: float) -> str:
    return f"{100 * t / DUR:.2f}%"


def _css(doc: Doc) -> None:
    rules = [
        "@keyframes barm{from{transform:rotate(-28deg)}to{transform:rotate(14deg)}}",
        ".BA{transform-box:view-box;transform-origin:150px 192px;animation:barm 1.6s ease-in-out infinite alternate}",
        "@keyframes jp{0%{transform:scale(1);opacity:.9}30%,100%{transform:scale(3.2);opacity:0}}",
        ".JP{transform-box:fill-box;transform-origin:center;animation:jp 2.4s ease-out infinite}",
    ]
    for i, t in enumerate(APPEAR):
        if i == 3:  # logged out of order: lands one row low, then jumps into its slot
            rules.append(
                f"@keyframes bl{i}{{0%,{_p(t)}{{opacity:0;transform:translateY({ROW}px)}}"
                f"{_p(t + 0.2)},{_p(t + 0.6)}{{opacity:1;transform:translateY({ROW}px)}}"
                f"{_p(t + 0.8)},{_p(7.4)}{{opacity:1;transform:none}}{_p(7.7)},100%{{opacity:0}}}}"
            )
        else:
            rules.append(
                f"@keyframes bl{i}{{0%,{_p(t)}{{opacity:0;transform:translateX(10px)}}"
                f"{_p(t + 0.3)},{_p(7.4)}{{opacity:1;transform:none}}{_p(7.7)},100%{{opacity:0}}}}"
            )
        rules.append(f".BL{i}{{animation:bl{i} {DUR}s infinite}}")
        if i:  # the chain link to the previous entry grows down once this entry is logged
            rules.append(
                f"@keyframes lk{i}{{0%,{_p(t + 0.2)}{{transform:scaleY(0)}}{_p(t + 0.5)},{_p(7.4)}{{transform:none}}"
                f"{_p(7.7)},100%{{transform:scaleY(0)}}}}"
                f".LK{i}{{transform-box:fill-box;transform-origin:top;animation:lk{i} {DUR}s infinite}}"
            )
    t = APPEAR[2] + 0.3
    rules.append(
        f"@keyframes blink{{0%,{_p(t)}{{opacity:1}}{_p(t + 0.15)}{{opacity:0}}{_p(t + 0.3)}{{opacity:1}}"
        f"{_p(t + 0.45)}{{opacity:0}}{_p(t + 0.6)},100%{{opacity:1}}}}.BK{{animation:blink {DUR}s infinite}}"
    )
    rules.append(
        f"@keyframes gfrm{{0%,{_p(5.0)}{{transform:none;opacity:0}}{_p(5.1)}{{opacity:1}}"
        f"{_p(5.6)}{{transform:translateX(48px);opacity:1}}{_p(6.0)},100%{{transform:translateX(48px);opacity:0}}}}"
        f".GFRM{{animation:gfrm {DUR}s infinite}}"
        f"@keyframes gx{{0%,{_p(5.6)}{{opacity:0}}{_p(5.65)},{_p(6.4)}{{opacity:1}}{_p(6.6)},100%{{opacity:0}}}}"
        f".GX{{opacity:0;animation:gx {DUR}s infinite}}"
    )
    doc.style("".join(rules))


def _figure(doc: Doc) -> None:
    acc, ink, muted = doc.c("accent"), doc.c("text"), doc.c("muted")
    doc.add(
        f'<circle cx="110" cy="138" r="11" fill="none" stroke="{ink}" stroke-width="1.5"/>',
        *(f'<path d="M{a} {b}L{c} {d}" stroke="{ink}" stroke-width="1.5"/>' for a, b, c, d in BONES),
    )
    for j, (x, y) in enumerate(JOINTS):
        doc.add(
            f'<circle class="JP" style="animation-delay:{j * 0.15:.2f}s" cx="{x}" cy="{y}" r="3" fill="none" '
            f'stroke="{acc}"/>',
            f'<circle cx="{x}" cy="{y}" r="3" fill="{acc}"/>',
        )
    for lag, alpha in ((0.24, ".15"), (0.16, ".3"), (0.08, ".5")):  # wrist motion-capture trail
        doc.add(f'<g class="BA" style="animation-delay:-{lag}s"><circle cx="{WRIST[0]}" cy="{WRIST[1]}" r="3" '
                f'fill="{acc}" opacity="{alpha}"/></g>')
    hand = ((*WRIST, 3), (185, 200, 2), (186, 207, 2))
    doc.add(
        f'<g class="BA"><path d="M150 192L{WRIST[0]} {WRIST[1]}" stroke="{ink}" stroke-width="1.5"/>',
        *(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{acc}"/>' for x, y, r in hand),
        "</g>",
        f'<path d="M40 244H210" stroke="{muted}" stroke-width="1.5"/>',
        f'<rect x="182" y="226" width="12" height="18" fill="none" stroke="{muted}"/>',
        f'<path d="M58 122h-8v8M170 122h8v8M58 252h-8v-8M170 252h8v-8" fill="none" stroke="{muted}"/>',
        doc.text(50, 116, "pose + hand landmarks", "mono", 9, "muted"),
    )


def _log(doc: Doc) -> None:
    doc.add(
        doc.text(LOG_X, 128, "Step log", "mono", 10, "text"),
        doc.text(LOG_X + 64, 128, "demo protocol · hash-chained", "mono", 10, "muted"),
    )
    for i, (step, state, color) in enumerate(STEPS):
        y = LOG_Y + i * ROW
        state_cls = ' class="BK"' if state == "retried" else ""
        state_text = doc.text(LOG_X + 116, y, state, "mono", 11, color)
        doc.add(
            f'<g class="BL{i}">',
            doc.text(LOG_X, y, f"{i + 1:02d}", "mono", 11, "muted"),
            doc.text(LOG_X + 26, y, step, "mono", 12, "text"),
            f"<g{state_cls}>{state_text}</g>",
            doc.text(HASH_X, y, short_hash(f"{i}{step}{state}"), "mono", 10, "muted", "end"),
            "</g>",
        )
        if i:
            doc.add(f'<path class="LK{i}" d="M{HASH_X - 20} {y - ROW + 4}V{y - 11}" stroke="{doc.c("accent")}" '
                    'stroke-width="1.5"/>')


def _guard(doc: Doc) -> None:
    label = "payload guard: frames stay on board"
    start = LOG_X + doc.width(label, "mono", 10) + 14
    barrier = start + 66
    doc.add(
        doc.text(LOG_X, 252, label, "mono", 10, "ok"),
        f'<g class="GFRM"><rect x="{start:.0f}" y="241" width="16" height="11" rx="2" fill="none" '
        f'stroke="{doc.c("muted")}"/><path d="M{start + 6:.0f} 243.5l5 3-5 3z" fill="{doc.c("muted")}"/></g>',
        f'<path d="M{barrier:.0f} 238v18" stroke="{doc.c("ok")}" stroke-width="2"/>',
        f'<g class="GX"><path d="M{barrier - 14:.0f} 241l7 8m0-8l-7 8" stroke="{doc.c("warn")}" '
        'stroke-width="1.5"/></g>',
    )


def bas_viz(doc: Doc) -> None:
    _css(doc)
    _figure(doc)
    _log(doc)
    _guard(doc)
