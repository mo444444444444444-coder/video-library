#!/usr/bin/env python3
"""scenes_ep25.py - «سُلَّمُ عَمِّ رَشيد» - 3 NEW decor sets (alley / roof / field_edge).

Ground discipline (same as ep23/ep24): ONE ground line GROUND for every actor,
prop and building base; a mid layer (wall / house / parapet) always sits behind
the figure; the near layer (tufts, pebbles, crop rows) fills the foreground.
Sun is fixed at x=790 inside each location and only moves with the time of day.
"""
import math
import random

import rig
from paperart import Canvas, hx

from scenes_ep24 import (GROUND, BAND_Y, WALL_TOP, _actor, _sun, _birds, _hills,
                         _wall, _crowd, _stones, _seedling)

SALIM = dict(kind="boy", s=1.34)
RASHID = dict(kind="granny", s=1.40, fig=dict(dress=hx("#C9C0AE"), hair=(228, 226, 218)))
UMM = dict(kind="granny", s=1.34, fig=dict(dress=hx("#B9C6BE")))


# ---------------------------------------------------------------- helpers
def _ladder(cv, x, base, h=760, lean=64, rungs=9, col=(158, 110, 66), dark=(116, 78, 46)):
    """Wooden ladder leaning to the right; both rails land on the ground line."""
    top = base - h
    lay = cv.layer((x - 20, top - 20, x + lean + 150, base + 20))
    for dx in (0, 96):
        lay.poly([(x + dx - 4, base), (x + dx + 24, base),
                  (x + lean + dx + 26, top), (x + lean + dx - 2, top)], dark)
        lay.poly([(x + dx + 2, base), (x + dx + 20, base),
                  (x + lean + dx + 20, top), (x + lean + dx + 4, top)], col)
    for i in range(rungs):
        f = (i + 0.6) / (rungs + 0.6)
        yy = base - h * f
        xx = x + lean * f
        lay.rr((xx + 4, yy - 15, xx + 116, yy - 1), 3, (172, 126, 78))
    cv.paste(lay)


def _housefront(cv, x0, x1, top, col=(206, 176, 138), roof=(158, 108, 74), door=None, win=2):
    """Mud-brick house front with a flat roof band and a doorway on the ground line."""
    lay = cv.layer((x0 - 30, top - 60, x1 + 30, GROUND + 20))
    lay.rr((x0, top, x1, GROUND + 8), 3, col)
    lay.rr((x0 - 16, top - 28, x1 + 16, top), 4, roof)
    if door:
        lay.rr((door, GROUND - 210, door + 110, GROUND + 6), 6, (112, 78, 50))
        lay.rr((door + 84, GROUND - 116, door + 98, GROUND - 100), 4, (226, 200, 136))
    for i in range(win):
        wx = x0 + 90 + i * 190
        if wx + 96 < x1:
            lay.rr((wx, top + 92, wx + 96, top + 190), 5, (128, 152, 158))
            lay.rr((wx - 8, top + 84, wx + 104, top + 94), 4, (154, 116, 80))
    cv.paste(lay)


def _palms(cv, xs, base, h=520, seed=5):
    rnd = random.Random(seed)
    lay = cv.layer((-40, base - h - 220, 1140, base + 20))
    for x in xs:
        hh = h + rnd.randint(-60, 60)
        lay.poly([(x, base), (x + 28, base), (x + 17, base - hh), (x + 7, base - hh)],
                 (132, 106, 70))
        cy = base - hh
        for k in range(7):
            a = math.pi * (0.12 + 0.76 * k / 6)
            ex, ey = x + 14 + 152 * math.cos(a), cy - 34 - 98 * math.sin(a)
            lay.poly([(x + 14, cy + 16), (ex, ey), (x + 14, cy)],
                     (86, 122, 74) if k % 2 else (72, 108, 66))
    cv.paste(lay)


def _kite(cv, x, y, s=1.0, col=(226, 84, 72)):
    lay = cv.layer((x - 240, y - 140 * s, x + 240, y + 620 * s))
    lay.poly([(x, y - 90 * s), (x + 70 * s, y), (x, y + 90 * s), (x - 70 * s, y)], col)
    lay.line([(x, y - 88 * s), (x, y + 88 * s)], 4, (250, 240, 226))
    lay.line([(x - 66 * s, y), (x + 66 * s, y)], 4, (250, 240, 226))
    px, py = x, y + 90 * s
    for i in range(10):
        nx = px + (24 if i % 2 == 0 else -16) * s
        lay.line([(px, py), (nx, py + 46 * s)], 3, (238, 230, 214))
        px, py = nx, py + 46 * s
    cv.paste(lay)


# ---------------------------------------------------------------- decors
def alley():
    """Narrow lane: house fronts left and right, the ladder leaning on the right wall."""
    cv = Canvas(R=2.0, seed=211)
    cv.fill_grad([(0.0, hx("#BFD4DC")), (0.3, hx("#DCE4D4")), (0.55, hx("#F2E6C6")),
                  (0.78, hx("#EFD9B2")), (1.0, hx("#D8C09A"))])
    _sun(cv, 296, 402, 88, (250, 214, 156))
    _birds(cv, (140, 330, 620, 500), n=3, seed=23)
    _hills(cv, (176, 190, 184), y=1010, h=180, seed=29)
    _housefront(cv, -60, 430, 1040, col=(212, 182, 144), door=150)
    _housefront(cv, 720, 1140, 1000, col=(198, 168, 132), door=880)
    _wall(cv, WALL_TOP + 40, GROUND + 10, (186, 162, 124), cap=(158, 132, 98), x0=430, x1=760)
    for i, x in enumerate((200, 300, 980, 1060)):
        _seedling(cv, x, GROUND - 6, h=120 + (i % 2) * 20, wilt=0.0, seed=40 + i)
    _stones(cv, GROUND - 60, GROUND + 6, 9, seed=41)
    rig.grass_clusters(cv, (-40, GROUND, 1120, BAND_Y + 8), n=22, h=(40, 120), seed=43)
    # ladder last, feet planted on the ground line and clearly above the grass
    lay = cv.layer((600, GROUND - 60, 800, GROUND + 40))
    lay.ell((610, GROUND - 8, 790, GROUND + 26), (168, 142, 104))
    cv.paste(lay)
    _ladder(cv, 636, GROUND - 2, h=386, lean=104, rungs=6)
    return cv.img


def roof():
    """Rooftop: parapet on the ground line, palms and rooftops behind, kite in the sky."""
    cv = Canvas(R=2.0, seed=213)
    cv.fill_grad([(0.0, hx("#9FBED0")), (0.28, hx("#CBDAD8")), (0.52, hx("#EFE3C4")),
                  (0.76, hx("#F0D6AE")), (1.0, hx("#D3B98F"))])
    _sun(cv, 790, 470, 92, (252, 218, 158))
    _birds(cv, (150, 300, 700, 470), n=5, seed=31)
    _kite(cv, 470, 640, s=1.0)
    _hills(cv, (170, 186, 178), y=1010, h=170, seed=33)
    _palms(cv, (110, 265, 915, 1045), GROUND + 236, h=742, seed=35)
    lay = cv.layer((280, 900, 800, GROUND + 10))
    for x0, w, top in ((320, 240, 1030), (570, 200, 1080)):
        lay.rr((x0, top, x0 + w, GROUND + 6), 3, (198, 170, 134))
        lay.rr((x0 - 14, top - 24, x0 + w + 14, top), 4, (158, 112, 78))
        lay.rr((x0 + 40, top + 60, x0 + 40 + 90, top + 160), 5, (128, 152, 158))
    cv.paste(lay)
    _wall(cv, GROUND - 190, GROUND + 10, (204, 180, 144), cap=(176, 148, 112))
    # the roof surface we are standing on: covers every trunk base below the roof line
    lay = cv.layer((-40, GROUND - 8, 1140, BAND_Y + 60))
    lay.rr((-40, GROUND - 8, 1140, BAND_Y + 60), 0, (208, 184, 150))
    cv.paste(lay)
    _stones(cv, GROUND - 40, GROUND + 6, 6, seed=45)
    rig.grass_clusters(cv, (-40, GROUND, 1120, BAND_Y + 8), n=10, h=(24, 62), seed=47,
                       colours=[(120, 118, 86), (136, 130, 92)])
    return cv.img


def field_edge():
    """Edge of the field at dusk: crop rows near, low stone wall mid, wide sky."""
    cv = Canvas(R=2.0, seed=215)
    cv.fill_grad([(0.0, hx("#8FA6BC")), (0.26, hx("#C2C6BE")), (0.5, hx("#EBD9B4")),
                  (0.72, hx("#F0C99A")), (1.0, hx("#C7A57C"))])
    _sun(cv, 790, 560, 104, (250, 198, 142))
    _birds(cv, (160, 320, 640, 470), n=4, seed=37)
    _kite(cv, 330, 700, s=0.86, col=(214, 96, 78))
    _hills(cv, (152, 158, 150), y=1040, h=160, seed=39)
    _wall(cv, WALL_TOP + 30, GROUND + 10, (178, 158, 128), cap=(150, 128, 100))
    for row in range(2):
        y = GROUND - 26 + row * 70
        for i, x in enumerate(range(-40, 1120, 116)):
            if (i + row) % 2:
                continue
            _seedling(cv, x, y, h=104 + row * 40, wilt=0.0, seed=50 + row * 7 + i)
    _stones(cv, GROUND - 30, GROUND + 6, 8, seed=53)
    rig.grass_clusters(cv, (-40, GROUND, 1120, BAND_Y + 8), n=24, h=(46, 132), seed=55,
                       colours=[(112, 104, 68), (128, 116, 74), (96, 100, 64)])
    return cv.img



def room():
    """Interior: lighter wall, two-steps-darker floor with boards, skirting, window
    fully in frame, lantern with a soft radial glow, carpet and furniture standing
    on the floor line ROOM_FLOOR (below the wall/floor junction)."""
    cv = Canvas(R=2.0, seed=217)
    FLOOR_Y = 1248                     # wall/floor junction
    cv.fill_grad([(0.0, hx("#DCC49E")), (0.28, hx("#E6D2AE")), (0.60, hx("#DCC09A")),
                  (0.648, hx("#D8BC96")), (0.66, hx("#7A5734")), (1.0, hx("#5E4126"))])
    lay = cv.layer((-40, FLOOR_Y - 6, 1140, FLOOR_Y + 60))
    lay.rr((-40, FLOOR_Y - 6, 1140, FLOOR_Y + 24), 0, (140, 98, 60))      # skirting (~30px)
    lay.rr((-40, FLOOR_Y + 24, 1140, FLOOR_Y + 31), 0, (150, 108, 68))     # soft shadow line
    cv.paste(lay)
    lay = cv.layer((-40, FLOOR_Y + 54, 1140, 1920))
    for i, y in enumerate(range(FLOOR_Y + 96, 1920, 92)):
        lay.rr((-40, y, 1140, y + 5), 0, (110, 78, 46) if i % 2 else (96, 68, 40))
    cv.paste(lay)
    # window, fully inside the frame
    lay = cv.layer((120, 470, 620, 1100))
    lay.rr((150, 500, 590, 1080), 8, (116, 80, 52))
    lay.rr((178, 528, 562, 1052), 4, (252, 246, 218))
    lay.rr((356, 528, 384, 1052), 0, (116, 80, 52))
    lay.rr((178, 776, 562, 804), 0, (116, 80, 52))
    lay.rr((132, 480, 608, 508), 6, (148, 108, 70))
    lay.rr((132, 1072, 608, 1100), 6, (148, 108, 70))
    cv.paste(lay)
    # hanging lantern: soft radial glow (rings fade into the wall colour, no hard edge)
    lay = cv.layer((600, 340, 1040, 940))
    cx, cy = 820, 620
    for k in range(16):
        rr = 230 - k * 12
        f = (k / 15.0) ** 1.6
        c = tuple(int((231, 212, 177)[i] * (1 - f) + (252, 226, 164)[i] * f) for i in range(3))
        lay.ell((cx - rr, cy - rr, cx + rr, cy + rr), c)
    lay.rr((814, 340, 826, 540), 4, (92, 68, 44))
    lay.rr((760, 536, 880, 704), 14, (252, 216, 140))
    lay.rr((744, 522, 896, 546), 6, (116, 84, 54))
    lay.rr((744, 696, 896, 720), 6, (116, 84, 54))
    lay.rr((814, 470, 826, 536), 3, (150, 110, 72))
    cv.paste(lay)
    # dakka on the floor (legs on the same floor line as the actor)
    lay = cv.layer((690, 1300, 1140, 1640))
    lay.rr((720, 1430, 1120, 1490), 8, (176, 132, 90))
    lay.rr((720, 1420, 1120, 1440), 6, (196, 152, 106))
    for x in (742, 1058):
        lay.rr((x, 1486, x + 34, 1606), 4, (146, 106, 70))
    lay.rr((720, 1484, 1120, 1502), 4, (162, 120, 80))   # front rail, sits on the legs
    cv.paste(lay)
    # carpet in perspective, on the floor, starting ~78% down the frame
    lay = cv.layer((60, 1480, 1040, 1830))
    lay.poly([(200, 1500), (880, 1500), (1010, 1810), (60, 1810)], (128, 66, 58))
    lay.poly([(238, 1522), (842, 1522), (958, 1786), (110, 1786)], (166, 92, 78))
    for i in range(6):
        x0 = 300 + i * 96
        lay.poly([(x0, 1534), (x0 + 44, 1534), (x0 + 56, 1774), (x0 + 8, 1774)],
                 (204, 138, 106) if i % 2 else (124, 66, 58))
    cv.paste(lay)
    # near foreground: a small stool cut by the bottom-right corner
    lay = cv.layer((880, 1640, 1140, 1920))
    lay.rr((908, 1688, 1120, 1744), 12, (150, 108, 72))
    lay.rr((908, 1680, 1120, 1696), 8, (172, 126, 84))
    for x in (926, 1074):
        lay.rr((x, 1740, x + 22, 1920), 4, (122, 88, 58))
    cv.paste(lay)
    return cv.img


DECOR = dict(alley=alley, roof=roof, field_edge=field_edge, room=room)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.06, 1.22), pan=(-0.05, 0.02), y=0.10)
C = dict(z=(1.12, 1.0), pan=(0.03, 0.0), y=0.10)
D = dict(z=(1.0, 1.10), pan=(0.08, -0.04), y=0.12)

SCENES = {
    1: dict(decor="alley", cam=C, actors=[_actor(RASHID, 300, seed=0.4, arm_l=40, arm_r=46)]),
    2: dict(decor="alley", cam=A, actors=[_actor(RASHID, 340, seed=0.9, arm_l=34, arm_r=40)]),
    3: dict(decor="alley", cam=B, actors=[_actor(SALIM, 430, seed=1.2, arm_l=30, arm_r=38)]),
    4: dict(decor="alley", cam=D, actors=[_actor(SALIM, 400, seed=0.6, arm_l=44, arm_r=50),
                                          _actor(UMM, 690, flip=True, seed=1.6, mute=True)]),
    5: dict(decor="alley", cam=C, actors=[_actor(SALIM, 470, seed=1.4, arm_l=26, arm_r=32)]),
    6: dict(decor="roof", cam=A, actors=[_actor(SALIM, 430, seed=0.8, arm_l=48, arm_r=56)]),
    7: dict(decor="roof", cam=B, actors=[_actor(SALIM, 400, seed=1.1, arm_l=54, arm_r=44)]),
    8: dict(decor="roof", cam=D, actors=[_actor(SALIM, 460, seed=1.9, arm_l=36, arm_r=42)]),
    9: dict(decor="room", cam=C, actors=[_actor(SALIM, 380, y=1600, seed=1.5, arm_l=40, arm_r=48)]),
    10: dict(decor="field_edge", cam=A, actors=[_actor(SALIM, 440, seed=0.7, arm_l=34, arm_r=40)]),
    11: dict(decor="room", cam=B, actors=[_actor(SALIM, 470, y=1600, seed=2.1, arm_l=28, arm_r=34)]),
    12: dict(decor="room", cam=C, actors=[_actor(SALIM, 440, y=1600, seed=1.3, arm_l=20, arm_r=26)]),
    13: dict(decor="room", cam=D, actors=[_actor(SALIM, 460, y=1600, seed=0.5, arm_l=52, arm_r=58)]),
    14: dict(decor="alley", cam=B, actors=[_actor(SALIM, 470, seed=1.7, arm_l=30, arm_r=36)]),
    15: dict(decor="alley", cam=A, actors=[_actor(SALIM, 400, seed=0.9, arm_l=22, arm_r=28)]),
    16: dict(decor="alley", cam=C, actors=[_actor(SALIM, 440, seed=2.2, arm_l=26, arm_r=30)]),
    17: dict(decor="alley", cam=D, actors=[_actor(RASHID, 360, seed=1.0, arm_l=38, arm_r=44)]),
    18: dict(decor="alley", cam=B, actors=[_actor(RASHID, 420, seed=1.5, arm_l=30, arm_r=36),
                                          _actor(SALIM, 700, flip=True, seed=2.0, mute=True)]),
    19: dict(decor="alley", cam=A, actors=[_actor(RASHID, 380, seed=0.6, arm_l=44, arm_r=48)]),
    20: dict(decor="alley", cam=C, actors=[_actor(SALIM, 460, seed=1.2, arm_l=34, arm_r=40)]),
    21: dict(decor="alley", cam=D, actors=[_actor(SALIM, 400, seed=1.8, arm_l=46, arm_r=52)]),
    22: dict(decor="alley", cam=B, actors=[_actor(RASHID, 360, seed=1.1, arm_l=24, arm_r=30),
                                          _actor(SALIM, 680, flip=True, seed=1.6, mute=True)]),
    23: dict(decor="alley", cam=A, actors=[_actor(RASHID, 430, seed=0.8, arm_l=42, arm_r=46)]),
    24: dict(decor="alley", cam=C, actors=[_actor(SALIM, 420, seed=2.0, arm_l=30, arm_r=36)]),
    25: dict(decor="roof", cam=D, actors=[_actor(SALIM, 440, seed=0.5, arm_l=40, arm_r=46)]),
    26: dict(decor="roof", cam=B, actors=[_actor(SALIM, 400, seed=1.4, arm_l=34, arm_r=40),
                                         _actor(RASHID, 680, flip=True, seed=0.9, mute=True)]),
    27: dict(decor="field_edge", cam=C, actors=[_actor(SALIM, 450, seed=1.9, arm_l=36, arm_r=42)]),
}


# ---------------------------------------------------------------- cards
def title_card():
    cv = Canvas(R=2.0, seed=221)
    cv.fill_grad([(0.0, hx("#BFD4DC")), (0.3, hx("#DCE4D4")), (0.55, hx("#F2E6C6")),
                  (0.75, hx("#EFD9B2")), (1.0, hx("#D8C09A"))])
    _sun(cv, 296, 430, 92, (250, 214, 156))
    _birds(cv, (120, 360, 700, 540), n=4, seed=57)
    _hills(cv, (176, 190, 184), y=990, h=180, seed=59)
    _housefront(cv, -60, 470, 1040, col=(212, 182, 144), door=170)
    _housefront(cv, 760, 1140, 1000, col=(198, 168, 132), door=900)
    _ladder(cv, 676, GROUND + 2, h=386, lean=104, rungs=6)
    for i, x in enumerate((240, 340, 1010)):
        _seedling(cv, x, GROUND - 6, h=140 + (i % 2) * 16, wilt=0.0, seed=61 + i)
    rig.grass_clusters(cv, (-40, GROUND, 1120, BAND_Y + 8), n=20, h=(34, 96), seed=63)
    return cv.img


def moral_card():
    cv = Canvas(R=2.0, seed=223)
    cv.fill_grad([(0.0, hx("#8FA6BC")), (0.28, hx("#B9C4BE")), (0.52, hx("#E6D6B6")),
                  (0.74, hx("#EAC9A0")), (1.0, hx("#C2A278"))])
    _sun(cv, 790, 500, 88, (244, 196, 142))
    _hills(cv, (150, 158, 152), y=1000, h=170, seed=65)
    _palms(cv, (140, 260, 940, 1050), GROUND - 30, h=460, seed=67)
    _wall(cv, GROUND - 190, GROUND + 10, (196, 172, 138), cap=(168, 142, 108))
    rig.grass_clusters(cv, (-40, GROUND, 1120, BAND_Y + 8), n=18, h=(28, 78), seed=69,
                       colours=[(104, 98, 64), (120, 110, 70), (92, 96, 60)])
    return cv.img


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep25/images")
    out.mkdir(parents=True, exist_ok=True)
    if "--cards" in sys.argv:
        title_card().convert("RGB").save(out / "title.png")
        moral_card().convert("RGB").save(out / "moral.png")
        print("cards written to", out)
