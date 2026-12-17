"""Gluvok edge-to-cloud flow: frame -> plate -> weighment, a dropped link, outbox retry, idempotent ack."""

from __future__ import annotations

from core import LOOP_START, Doc, discrete, ink_path, ink_rect, lift, polyline_motion, ripple, timed_text

W, H = 1200, 450
DUR = 9.0
MID_Y = 170

NODES = {
    "cam": (40, 130, "Cameras", ("concurrent", "streams")),
    "argus": (230, 210, "Argus", ("YOLO26n on OpenVINO", "4-tier plate OCR")),
    "hermes": (500, 210, "Hermes", ("Raspberry Pi 5 · 3.14t", "UART scale · Wi-Fi fallback")),
    "janus": (960, 200, "Janus", ("multi-tenant cloud", "RLS · rate-limited ingest")),
}
NODE_TOP, NODE_H = 118, 104
OUTBOX = (740, 288, 240, 80)
LANE = 20  # packets wait on a lane at the top of the outbox, clear of its labels
BREAK_X = 835
ACK_X = 1060


NODE_ORDER = ("cam", "argus", "hermes", "janus")


def _node(doc: Doc, key: str, flash: list[tuple[float, float]]) -> None:
    x, w, title, lines = NODES[key]
    delay = 0.2 + NODE_ORDER.index(key) * 0.3
    doc.add(
        ink_rect(doc, x, NODE_TOP, w, NODE_H, delay, rx=12,
                 inner=discrete("stroke", flash, DUR, doc.c("accent"), doc.c("line"))),
        lift(doc, delay + 0.5),
        doc.text(x + 16, NODE_TOP + 36, title, "display", 24, "text"),
        doc.text(x + 16, NODE_TOP + 62, lines[0], "mono", 11, "muted"),
        doc.text(x + 16, NODE_TOP + 80, lines[1], "mono", 11, "muted"),
        "</g>",
    )


def _wires(doc: Doc) -> None:
    ox, oy, ow, oh = OUTBOX
    paths = (
        f"M170 {MID_Y}H230",
        f"M440 {MID_Y}H500",
        f"M710 {MID_Y}H960",
        f"M{BREAK_X} {MID_Y}V{oy}",
        f"M{ox + ow} {oy + LANE}H{ACK_X}V{NODE_TOP + NODE_H}",
    )
    doc.add(*(ink_path(doc, d, 1.1 + i * 0.15, dur=0.6, tip=True) for i, d in enumerate(paths)))
    doc.add(
        ink_rect(doc, ox, oy, ow, oh, 1.6, rx=12),
        lift(doc, 2.0),
        doc.text(ox + 16, oy + 50, "Outbox · SQLite", "body", 15, "text"),
        doc.text(ox + 16, oy + 68, "UUIDv7 idempotency key", "mono", 11, "muted"),
        "</g>",
    )


TRAIL = ((0.0, 12, "1"), (0.06, 8, ".55"), (0.12, 6, ".3"), (0.18, 4, ".15"))  # lag, size, opacity


def _packet(doc: Doc, points, stops, visible, color="blue") -> None:
    """A packet with a short comet trail: lagging copies follow the same path."""
    for lag, size, alpha in reversed(TRAIL):
        half = size / 2
        doc.add(
            f'<rect x="-{half}" y="-{half}" width="{size}" height="{size}" rx="2" fill="{doc.c(color)}" '
            f'fill-opacity="{alpha}" opacity="0">'
            + polyline_motion(points, stops, DUR, lag)
            + discrete("opacity", visible, DUR, lag=lag)
            + "</rect>"
        )


def _snap(doc: Doc) -> None:
    """The Hermes-to-Janus wire breaks when the link drops and rejoins when Janus acknowledges."""
    down = [(3.8, 7.7)]
    gap = (
        f'<rect x="{BREAK_X + 10}" y="{MID_Y - 4}" width="{960 - BREAK_X - 14}" height="8" fill="{doc.c("bg")}" '
        f'opacity="0">{discrete("opacity", down, DUR)}</rect>'
    )
    spark = (
        f'<path d="M{BREAK_X + 4} {MID_Y - 8}l6 8-6 8M{BREAK_X + 16} {MID_Y - 8}l-6 8 6 8" fill="none" '
        f'stroke="{doc.c("warn")}" stroke-width="1.5" opacity="0">{discrete("opacity", down, DUR)}</path>'
    )
    rejoin = (
        f'<path d="M{BREAK_X} {MID_Y}H960" stroke="{doc.c("ok")}" stroke-width="2" opacity="0">'
        f'{discrete("opacity", [(7.7, 8.5)], DUR)}</path>'
    )
    doc.add(gap, spark, rejoin)


def _label(doc: Doc, x: float, y: float, s: str, visible, color="accent", font="mono") -> None:
    doc.add(timed_text(doc, x, y, s, visible, DUR, color, font))


def _packets(doc: Doc) -> None:
    ox, oy, _, oh = OUTBOX
    _packet(doc, [(170, MID_Y), (230, MID_Y)], [(0, 0), (0.2, 0), (1.2, 1), (DUR, 1)], [(0.2, 1.3)])
    _packet(doc, [(440, MID_Y), (500, MID_Y)], [(0, 0), (1.8, 0), (2.6, 1), (DUR, 1)], [(1.8, 2.7)])
    route = [(712, MID_Y), (BREAK_X, MID_Y), (BREAK_X, oy + LANE), (ACK_X, oy + LANE), (ACK_X, NODE_TOP + NODE_H)]
    _packet(doc, route, [(0, 0), (3.0, 0), (3.8, 1), (4.4, 2), (6.6, 2), (7.3, 3), (7.7, 4), (DUR, 4)], [(3.0, 7.8)])
    doc.add(
        ripple(doc, 230, MID_Y, 1.2, DUR, "blue"),
        ripple(doc, 500, MID_Y, 2.6, DUR, "blue"),
        ripple(doc, BREAK_X, oy + LANE, 4.4, DUR, "warn", r1=30),
        ripple(doc, ACK_X, NODE_TOP + NODE_H, 7.7, DUR, "ok", r1=56),
    )
    _label(doc, 248, NODE_TOP - 12, "plate ✓", [(1.2, 2.4)], "ok")
    _label(doc, 518, NODE_TOP - 12, "weighed ✓", [(2.6, 3.6)], "ok")
    _label(doc, BREAK_X + 12, MID_Y - 12, "× link down", [(3.8, 5.2)], "warn")
    _label(doc, ox, oy + oh + 22, "↻ retrying from the outbox", [(4.4, 5.0), (5.4, 6.0), (6.2, 6.6)], "warn", "mono")
    _label(doc, 960, NODE_TOP - 12, "✓ stored once, replays dropped", [(7.7, 8.9)], "ok")


ROAD_Y = 272
TRUCK_STOP = 583  # truck centred under Hermes, on the weighbridge


def _keyed(attr: str, points: list[tuple[float, str]]) -> str:
    """SMIL animation on the loop timeline from (second, value) points."""
    times = ";".join(f"{t / DUR:.4f}" for t, _ in points)
    values = ";".join(v for _, v in points)
    return (f'<animate attributeName="{attr}" begin="{LOOP_START}s" dur="{DUR}s" repeatCount="indefinite" '
            f'keyTimes="{times}" values="{values}"/>')


def _truck(doc: Doc) -> None:
    """A truck drives in, is photographed under the cameras, weighed under Hermes, then leaves."""
    ink, muted = doc.c("text"), doc.c("muted")
    doc.add(
        f'<path d="M30 {ROAD_Y + 2}H720" stroke="{muted}" stroke-opacity=".35" stroke-dasharray="6 6"/>',
        f'<path d="M552 {ROAD_Y + 2}H658" stroke="{muted}" stroke-width="4" stroke-linecap="round"/>',
        doc.text(552, ROAD_Y + 20, "weighbridge", "mono", 9, "muted"),
    )
    body = (
        f'<rect x="0" y="-18" width="28" height="14" rx="2" fill="{doc.c("panel")}" stroke="{ink}" stroke-width="1.3"/>'
        f'<path d="M28 -4V-13h8l6 6v3z" fill="{doc.c("panel")}" stroke="{ink}" stroke-width="1.3"/>'
        f'<circle cx="8" cy="-2" r="3" fill="{ink}"/><circle cx="34" cy="-2" r="3" fill="{ink}"/>'
    )
    route = [(-60, ROAD_Y), (TRUCK_STOP - 21, ROAD_Y), (700, ROAD_Y)]
    doc.add(
        '<g opacity="0">' + polyline_motion(route, [(0, 0), (2.3, 1), (3.2, 1), (3.9, 2), (DUR, 2)], DUR)
        + discrete("opacity", [(0.0, 3.9)], DUR) + body + "</g>"
    )


def _node_details(doc: Doc) -> None:
    cam_x, cam_w = NODES["cam"][0], NODES["cam"][1]
    ax, aw = NODES["argus"][0], NODES["argus"][1]
    hx, hw = NODES["hermes"][0], NODES["hermes"][1]
    flash = (f'<rect x="{cam_x}" y="{NODE_TOP}" width="{cam_w}" height="{NODE_H}" rx="12" fill="{doc.c("text")}" '
             f'opacity="0">{discrete("opacity", [(0.35, 0.5)], DUR, on=".35")}</rect>')
    tiers = []
    for k in range(4):  # the 4-tier OCR cascade: tier 1 misses, tier 2 reads the plate
        x = ax + aw - 16 - (4 - k) * 12
        tiers.append(f'<rect x="{x}" y="{NODE_TOP + 14}" width="8" height="8" rx="2" fill="none" '
                     f'stroke="{doc.c("muted")}"/>')
        if k < 2:
            color = doc.c("warn") if k == 0 else doc.c("ok")
            at = 1.25 + k * 0.2
            tiers.append(f'<rect x="{x}" y="{NODE_TOP + 14}" width="8" height="8" rx="2" fill="{color}" opacity="0">'
                         f'{discrete("opacity", [(at, 2.4)], DUR)}</rect>')
    track_w = hw - 32
    gauge = (
        f'<rect x="{hx + 16}" y="{NODE_TOP + 90}" width="{track_w}" height="4" rx="2" fill="{doc.c("line")}"/>'
        f'<rect x="{hx + 16}" y="{NODE_TOP + 90}" width="0" height="4" rx="2" fill="{doc.c("ok")}">'
        + _keyed("width", [(0, "0"), (2.5, "0"), (3.0, str(track_w)), (3.6, str(track_w)), (3.7, "0"), (DUR, "0")])
        + "</rect>"
    )
    doc.add(flash, *tiers, gauge)


def _countdown(doc: Doc) -> None:
    """While the weighment waits in the outbox, a ring sweeps once per retry."""
    _, oy, _, _ = OUTBOX
    cx, cy, r = BREAK_X, oy + LANE, 12
    c = 2 * 3.14159 * r
    sweeps = [(0, f"{c:.1f}"), (4.4, f"{c:.1f}"), (5.1, "0"), (5.11, f"{c:.1f}"), (5.8, "0"), (5.81, f"{c:.1f}"),
              (6.5, "0"), (DUR, "0")]
    doc.add(
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{doc.c("warn")}" stroke-width="1.5" '
        f'stroke-dasharray="{c:.1f}" transform="rotate(-90 {cx} {cy})" opacity="0">'
        + _keyed("stroke-dashoffset", sweeps) + discrete("opacity", [(4.4, 6.6)], DUR) + "</circle>"
    )


def build(doc: Doc) -> None:
    doc.add(
        doc.text(40, 50, "Gluvok · edge-to-cloud weighbridge automation", "body", 16, "text"),
        doc.text(W - 40, 50, "argus · hermes · janus · iris", "mono", 11, "muted", "end"),
        f'<path d="M40 66H{W - 40}" stroke="{doc.c("line")}"/>',
    )
    _wires(doc)
    _node(doc, "cam", [(0.0, 0.3)])
    _node(doc, "argus", [(1.2, 1.8)])
    _node(doc, "hermes", [(2.6, 3.0)])
    _node(doc, "janus", [(7.7, 8.9)])
    _node_details(doc)
    _truck(doc)
    _snap(doc)
    _countdown(doc)
    _packets(doc)
    doc.add(
        f'<rect x="40" y="{H - 37}" width="10" height="10" fill="{doc.c("blue")}"/>',
        doc.text(40, H - 28, "    packet   × fault   ↻ outbox retry   ✓ idempotent ack   — a failed upload is never lost, "
                 "a replay never double-counts", "mono", 11, "muted"),
    )


SPEC = {
    "name": "pipeline",
    "size": (W, H),
    "title": "Gluvok edge-to-cloud pipeline",
    "desc": "Camera frames go to Argus (YOLO26n on OpenVINO, 4-tier plate OCR), then Hermes on a Raspberry Pi 5 "
    "weighs the truck. If the link to the Janus cloud drops, the weighment waits in a SQLite outbox with a "
    "UUIDv7 idempotency key and keeps retrying until Janus acknowledges it, storing it exactly once.",
    "build": build,
}
