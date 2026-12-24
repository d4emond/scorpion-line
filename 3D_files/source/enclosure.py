"""Scorpion enclosure: base, cover and suction cup mount.

Run:  pip install cadquery && python enclosure.py
Writes the STL files to ../parts and STEP files next to this script.

All sizes are in mm. x is to the right, y is forward, z is up.
z = 0 is the top of the PCB. x = KiCad x - 148.5, y = 60 - KiCad y.
"""
from pathlib import Path
import cadquery as cq

HERE = Path(__file__).parent
PARTS = HERE.parent / "parts"

# ---- board ----
PCB = 1.6
OUTLINE = [(38.85, 1.18), (38.85, -7.92), (50.95, -20.02), (50.95, -74.44), (45.71, -79.68),
           (-45.41, -79.68), (-50.65, -74.44), (-50.65, -20.02), (-38.55, -7.92), (-38.55, 1.18)]
CORNERS = [((-36.939, 5.069), (-33.05, 6.68)), ((37.239, 5.069), (38.85, 1.18))]   # rounded front
MOUNTS = [(-27.5, 2.7), (27.8, 2.7), (-46.5, -73.0), (46.8, -73.0)]   # MH1 to MH4
FAN = (0.2, -47.35)
FAN_SCREWS = [(-16.05, -30.9), (-16.05, -62.0), (15.05, -62.0)]

# ---- screws ----
M3_CLEAR = 3.4
M3_HEAD = 6.4      # countersunk head, with room
M3_TAP = 2.6       # M3 cuts its own thread in plastic
BOSS = 7.0         # same as an M3 washer

# ---- base ----
GAP = 1.8          # room for solder joints under the board
FLOOR = 1.2
BASE_WALL = 1.2
INLET = 17.0       # air inlet, same as suction_base
FAN_HOLE = 35.0    # opening in the board

# ---- cover ----
FIT = 0.6          # gap between board edge and wall
WALL = 1.6
DECK = 2.0
INSIDE = 22.0      # height above the board

# ---- suction cup mount: cup with mushroom head, head 14 and neck 10 ----
CUP_HEAD = 14.0
CUP_NECK = 10.0
CUP_HEAD_H = 4.5
CUP_LIP = 2.0
CUP_ROOF = 4.0
CUP_SLIDE = 13.0


def prism(z0, z1, grow=0.0):
    w = cq.Workplane("XY").workplane(offset=z0).polyline(OUTLINE)
    w = w.threePointArc(*CORNERS[0]).lineTo(33.35, 6.68).threePointArc(*CORNERS[1]).close()
    if grow:
        w = w.offset2D(grow, "intersection")
    return w.extrude(z1 - z0)


def rod(points, d, z0, z1):
    return cq.Workplane("XY").workplane(offset=z0).pushPoints(points).circle(d / 2).extrude(z1 - z0)


def box(x0, x1, y0, y1, z0, z1):
    return cq.Workplane("XY").box(x1 - x0, y1 - y0, z1 - z0, centered=False).translate((x0, y0, z0))


def countersink(points, z):
    """Countersunk hole that opens downwards at height z."""
    s = None
    for x, y in points:
        depth = (M3_HEAD - M3_CLEAR) / 2
        c = cq.Workplane("XY").workplane(offset=z).center(x, y).circle(M3_HEAD / 2)
        c = c.workplane(offset=depth).circle(M3_CLEAR / 2).loft()
        c = c.union(rod([(x, y)], M3_CLEAR, z - 1, z + 20)).union(rod([(x, y)], M3_HEAD, z - 1, z))
        s = c if s is None else s.union(c)
    return s


def make_base():
    top, bottom = -PCB, -PCB - GAP - FLOOR
    b = prism(bottom, bottom + FLOOR)
    b = b.union(prism(bottom, top).cut(prism(bottom - 1, top + 1, -BASE_WALL)))
    b = b.cut(box(-13, 16.5, 5.0, 5.88, bottom + FLOOR, top + 1))      # QTR solder joints
    b = b.cut(box(23.8, 27.9, -81.0, -78.0, bottom + FLOOR, top + 1))   # battery solder joint
    ring = rod([FAN], FAN_HOLE + 3.6, bottom, top).cut(rod([FAN], FAN_HOLE + 0.6, bottom + FLOOR, top + 1))
    b = b.union(ring).union(rod(MOUNTS + FAN_SCREWS, BOSS, bottom, top))
    fx, fy = FAN
    r = FAN_HOLE / 2 + 1
    b = b.union(box(-42, fx - r, fy - 0.8, fy + 0.8, bottom, top))
    b = b.union(box(fx + r, 42, fy - 0.8, fy + 0.8, bottom, top))
    b = b.union(box(fx - 0.8, fx + 0.8, -79.2, fy - r, bottom, top))
    b = b.cut(rod([FAN], INLET, bottom - 1, bottom + FLOOR + 1))
    return b.cut(countersink(MOUNTS + FAN_SCREWS, bottom))


def make_cover():
    top = INSIDE + DECK
    shell = prism(-1.0, top, FIT + WALL).edges(">Z").chamfer(0.8)
    c = shell.cut(prism(-2.0, INSIDE, FIT))
    c = c.union(rod(MOUNTS, BOSS, 0, INSIDE + 0.5))
    for x, y in MOUNTS:                                   # wider foot under the deck, rib to the wall
        cone = cq.Workplane("XY").workplane(offset=INSIDE - 2).center(x, y).circle(BOSS / 2)
        c = c.union(cone.workplane(offset=2.2).circle(BOSS / 2 + 1.6).loft())
        if y > 0:
            c = c.union(box(x - 0.8, x + 0.8, y, 7.6, 3, INSIDE + 0.5))
        else:
            c = c.union(box(-51.6 if x < 0 else x, x if x < 0 else 51.9, y - 0.8, y + 0.8, 3, INSIDE + 0.5))
    cuts = [
        box(-15, 19, 2.2, 15, -5, 40),                    # sensor cable
        box(-39.35, -31.0, -10, 15, -5, 5.5),             # left arm
        box(31.0, 39.55, -10, 15, -5, 5.5),               # right arm
        box(30, 60, -15, 0, 8.5, 19.5),                   # USB plug
        box(-41, -23.5, -19, -9.2, INSIDE - 5, 40),       # Bluetooth module
        box(46, 60, -42, -24, -5, 17),                    # 5 V regulator
        box(-60, -44, -64.2, -46.6, -5, 13.5),            # left motor
        box(44, 60, -64.2, -46.6, -5, 13.5),              # right motor
        box(-60, -46, -30, -20, -5, 8),                   # left sensor wires
        box(-40.5, 41.5, -90, -76, -5, 17),               # battery and wires
        rod([FAN], 48, INSIDE - 5, 40),                   # fan motor and air
        rod([(-30.9, -25.4)], 9, INSIDE - 5, 40),         # button
    ]
    for x in (26, 31, 36):
        cuts.append(box(x - 1, x + 1, -38, -20, INSIDE - 5, 40))   # vents over the driver
    for x in (-9, -4, 1, 6):
        cuts.append(box(x - 1, x + 1, -14, -3, INSIDE - 5, 40))    # vents over the Nano
    for s in cuts:
        c = c.cut(s)
    return c.cut(rod(MOUNTS, M3_TAP, -1, 11))


def make_cup_mount():
    h = CUP_ROOF + CUP_HEAD_H + CUP_LIP
    head, neck = CUP_HEAD + 1.0, CUP_NECK + 0.6
    slot = lambda d, z0, z1: (cq.Workplane("XY").workplane(offset=z0).center(CUP_SLIDE / 2, 0)
                              .slot2D(CUP_SLIDE + d, d).extrude(z1 - z0))
    m = slot(head + 4.8, -h, 0).edges(">Z or <Z").chamfer(0.6)
    m = m.cut(slot(head, -h + CUP_LIP, -CUP_ROOF))
    m = m.cut(slot(neck, -h - 1, -h + CUP_LIP + 0.1)).cut(rod([(0, 0)], head, -h - 1, -h + CUP_LIP + 0.1))
    for s in (-1, 1):                                     # small bumps that hold the cup
        m = m.union(rod([(CUP_SLIDE - 5.2, s * (neck / 2 + 0.6))], 2.2, -h + 0.4, -h + CUP_LIP))
    return m.cut(countersink([(0, 0)], -CUP_ROOF))


if __name__ == "__main__":
    for name, make in (("enclosure_base", make_base), ("enclosure_cover", make_cover),
                       ("suction_cup_mount", make_cup_mount)):
        part = make()
        assert part.val().isValid() and part.solids().size() == 1, name
        cq.exporters.export(part, str(HERE / f"{name}.step"))
        cq.exporters.export(part, str(PARTS / f"{name}.stl"), tolerance=0.03, angularTolerance=0.15)
        bb = part.val().BoundingBox()
        print(f"{name}: {bb.xlen:.1f} x {bb.ylen:.1f} x {bb.zlen:.1f} mm, {part.val().Volume() * 1.24e-3:.1f} g solid PLA")
