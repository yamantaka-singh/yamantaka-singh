"""Gluvok edge-to-cloud flow: frame -> plate -> weighment, a dropped link, outbox retry, idempotent ack."""

from __future__ import annotations

from core import Doc, discrete, polyline_motion, timed_text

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


def _node(doc: Doc, key: str, flash: list[tuple[float, float]]) -> None:
    x, w, title, lines = NODES[key]
    doc.add(
        f'<rect x="{x}" y="{NODE_TOP}" width="{w}" height="{NODE_H}" fill="{doc.c("panel")}" '
        f'stroke="{doc.c("line")}" stroke-width="1.5">'
        + discrete("stroke", flash, DUR, doc.c("accent"), doc.c("line"))
        + "</rect>",
        doc.text(x + 16, NODE_TOP + 36, title, "display", 30, "text"),
        doc.text(x + 16, NODE_TOP + 62, lines[0], "mono", 11, "muted"),
        doc.text(x + 16, NODE_TOP + 80, lines[1], "mono", 11, "muted"),
    )


def _wires(doc: Doc) -> None:
    doc.style(".W{stroke-dasharray:4 6;fill:none;stroke-width:1.5}")
    stroke = doc.c("line")
    ox, oy, ow, oh = OUTBOX
    paths = (
        f"M170 {MID_Y}H230",
        f"M440 {MID_Y}H500",
        f"M710 {MID_Y}H960",
        f"M{BREAK_X} {MID_Y}V{oy}",
        f"M{ox + ow} {oy + LANE}H{ACK_X}V{NODE_TOP + NODE_H}",
    )
    doc.add(*(f'<path class="W" d="{d}" stroke="{stroke}"/>' for d in paths))
    doc.add(
        f'<rect x="{ox}" y="{oy}" width="{ow}" height="{oh}" fill="{doc.c("panel")}" stroke="{doc.c("line")}" '
        'stroke-width="1.5" stroke-dasharray="3 3"/>',
        doc.text(ox + 16, oy + 50, "Outbox · SQLite", "mono", 12, "text"),
        doc.text(ox + 16, oy + 68, "UUIDv7 idempotency key", "mono", 11, "muted"),
    )


def _packet(doc: Doc, points, stops, visible, color="accent") -> None:
    doc.add(
        f'<rect x="-6" y="-6" width="12" height="12" fill="{doc.c(color)}" opacity="0">'
        + polyline_motion(points, stops, DUR)
        + discrete("opacity", visible, DUR)
        + "</rect>"
    )


def _label(doc: Doc, x: float, y: float, s: str, visible, color="accent", font="mono") -> None:
    doc.add(timed_text(doc, x, y, s, visible, DUR, color, font))


def _packets(doc: Doc) -> None:
    ox, oy, _, oh = OUTBOX
    _packet(doc, [(170, MID_Y), (230, MID_Y)], [(0, 0), (0.2, 0), (1.2, 1), (DUR, 1)], [(0.2, 1.3)])
    _packet(doc, [(440, MID_Y), (500, MID_Y)], [(0, 0), (1.8, 0), (2.6, 1), (DUR, 1)], [(1.8, 2.7)])
    route = [(712, MID_Y), (BREAK_X, MID_Y), (BREAK_X, oy + LANE), (ACK_X, oy + LANE), (ACK_X, NODE_TOP + NODE_H)]
    _packet(doc, route, [(0, 0), (3.0, 0), (3.8, 1), (4.4, 2), (6.6, 2), (7.3, 3), (7.7, 4), (DUR, 4)], [(3.0, 7.8)])
    _label(doc, 248, NODE_TOP - 12, "plate ✓", [(1.2, 2.4)], "ok")
    _label(doc, 518, NODE_TOP - 12, "weighed ✓", [(2.6, 3.6)], "ok")
    _label(doc, BREAK_X + 12, MID_Y - 12, "× link down", [(3.8, 5.2)], "warn")
    _label(doc, ox, oy + oh + 22, "↻ retry every 30 s", [(4.4, 5.0), (5.4, 6.0), (6.2, 6.6)], "warn", "mono")
    _label(doc, 960, NODE_TOP - 12, "200 OK ✓ deduped on key", [(7.7, 8.9)], "ok")


def build(doc: Doc) -> None:
    doc.add(
        doc.text(40, 50, "Gluvok · edge-to-cloud weighbridge automation", "mono", 13, "text"),
        doc.text(W - 40, 50, "argus · hermes · janus · iris", "mono", 11, "muted", "end"),
        f'<path d="M40 66H{W - 40}" stroke="{doc.c("line")}"/>',
    )
    _wires(doc)
    _node(doc, "cam", [(0.0, 0.3)])
    _node(doc, "argus", [(1.2, 1.8)])
    _node(doc, "hermes", [(2.6, 3.0)])
    _node(doc, "janus", [(7.7, 8.9)])
    _packets(doc)
    doc.add(
        f'<rect x="40" y="{H - 37}" width="10" height="10" fill="{doc.c("accent")}"/>',
        doc.text(40, H - 28, "    packet   × fault   ↻ outbox retry   ✓ idempotent ack   — a failed upload is never lost, "
                 "a replay never double-counts", "mono", 11, "muted"),
    )


SPEC = {
    "name": "pipeline",
    "size": (W, H),
    "title": "Gluvok edge-to-cloud pipeline",
    "desc": "Camera frames go to Argus (YOLO26n on OpenVINO, 4-tier plate OCR), then Hermes on a Raspberry Pi 5 "
    "weighs the truck. If the link to the Janus cloud drops, the weighment waits in a SQLite outbox with a "
    "UUIDv7 idempotency key and retries every 30 seconds until Janus acknowledges and dedupes it.",
    "build": build,
}
