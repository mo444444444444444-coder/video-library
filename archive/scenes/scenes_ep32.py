#!/usr/bin/env python3
"""scenes_ep32.py - «الشَّمعَةُ الَّتي شارَكناها» - a night episode.

Night look: deep blue sky filled with stars, a clean moon disc with the clouds drawn
BEHIND it, lit windows and wall lanterns across the upper half, and a warm glow around
every flame. One contact shadow per ground object; arms stay outside the galabeya
(figures.ARM_FLOOR).
"""
import math
import random

import rig
from paperart import Canvas, hx

from scenes_ep24 import (GROUND, BAND_Y, WALL_TOP, _actor, _sun, _birds, _hills,
                         _wall, _crowd, _stones, _seedling)
from scenes_ep25 import _housefront, _palms, room
from scenes_ep27 import yard_a, yard_b, yard_c, yard_dusk

SALIM = dict(kind="boy", s=1.34)
BOY2 = dict(kind="boy", s=1.26, fig=dict(dress=hx("#C9CFD8"), vest=hx("#4A5A6A")))
RASHID = dict(kind="granny", s=1.40, fig=dict(dress=hx("#C9C0AE")))
UMM = dict(kind="granny", s=1.34, fig=dict(dress=hx("#B9C6BE")))
OLD = dict(kind="granny", s=1.24, fig=dict(dress=hx("#8E8A96")))

NIGHT_TOP = hx("#1B2740")
NIGHT_MID = hx("#2E3F5E")
NIGHT_LOW = hx("#5A6076")
WARM = (252, 214, 138)


# ---------------------------------------------------------------- night sky
def _night(cv, seed=501, moon=(300, 360, 92)):
    cv.fill_grad([(0.0, NIGHT_TOP), (0.34, NIGHT_MID), (0.62, hx("#4A5570")),
                  (0.82, NIGHT_LOW), (1.0, hx("#3B4256"))])
    rnd = random.Random(seed)
    lay = cv.layer((-40, -40, 1120, 900))
    for i in range(70):
        sx, sy = rnd.uniform(-20, 1100), rnd.uniform(20, 820)
        r = rnd.choice((2.0, 2.4, 3.0, 3.6))
        lay.ell((sx - r, sy - r, sx + r, sy + r), (236, 240, 250))
    for i in range(14):
        sx, sy = rnd.uniform(-20, 1100), rnd.uniform(30, 760)
        r = rnd.choice((4.0, 4.8, 5.6))
        lay.ell((sx - r, sy - r, sx + r, sy + r), (250, 246, 226))
    cv.paste(lay)


def _moon(cv, x, y, r):
    """One clean disc, no halo ring around it (parent: a ring reads as a second moon)."""
    lay = cv.layer((x - r * 1.4, y - r * 1.4, x + r * 1.4, y + r * 1.4))
    lay.ell((x - r, y - r, x + r, y + r), (246, 242, 218, 255))
    for dx, dy, rr in ((-0.30, -0.22, 0.20), (0.24, 0.10, 0.14), (-0.06, 0.34, 0.10)):
        lay.ell((x + (dx - rr) * r, y + (dy - rr) * r, x + (dx + rr) * r, y + (dy + rr) * r),
                (228, 224, 200, 255))
    cv.paste(lay)


def _night_clouds(cv, seed=511, n=3):
    rnd = random.Random(seed)
    for i in range(n):
        cx = rnd.uniform(80, 1000)
        cy = rnd.uniform(300, 640)
        w = rnd.uniform(130, 230)
        h = w * 0.34
        lay = cv.layer((cx - w, cy - h * 2, cx + w, cy + h * 2))
        for k in range(4):
            f = 0.6 + 0.14 * k
            lay.ell((cx - w * f + k * 10, cy - h * (0.5 + 0.1 * k),
                     cx + w * f - k * 8, cy + h * (0.5 + 0.1 * k)), (58, 70, 96))
        cv.paste(lay)


def _lit_windows(cv, boxes, seed=521):
    rnd = random.Random(seed)
    for (x, y, w, h) in boxes:
        lay = cv.layer((x - 20, y - 20, x + w + 20, y + h + 20))
        lay.rr((x - 6, y - 6, x + w + 6, y + h + 6), 6, (74, 62, 48))
        lay.rr((x, y, x + w, y + h), 4, WARM)
        cv.paste(lay)


def _lantern(cv, x, y, s=1.0):
    """Hanging wall lantern: bracket, glass box, flame and a warm halo."""
    lay = cv.layer((x - 90 * s, y - 60 * s, x + 90 * s, y + 150 * s))
    for k in range(5):
        r = (78 - k * 12) * s
        lay.ell((x - r, y + 40 * s - r * 0.9, x + r, y + 40 * s + r * 0.9),
                (120 + k * 24, 96 + k * 22, 60 + k * 16))
    lay.capsule((x, y - 46 * s), (x, y - 6 * s), 6 * s, (60, 52, 44))
    lay.rr((x - 22 * s, y - 6 * s, x + 22 * s, y + 70 * s), 8 * s, (72, 60, 48))
    lay.rr((x - 16 * s, y + 2 * s, x + 16 * s, y + 62 * s), 5 * s, WARM)
    lay.rr((x - 26 * s, y + 66 * s, x + 26 * s, y + 78 * s), 6 * s, (60, 52, 44))
    cv.paste(lay)


def _glow(cv, x, y, r=52, strength=1.0):
    """One true radial gradient (alpha 0.58 at the centre -> 0 at the edge), no rings.
    Coordinates are design units, so the gradient is built at the canvas scale (cv.R);
    compositing raw PIL pixels without that scale drops the glow at half its position."""
    from PIL import Image as _Im
    R = float(getattr(cv, "R", 1.0))
    r = int(min(max(r, 40), 60))
    rr = max(8, int(round(r * R)))
    size = rr * 2
    grad = _Im.new("RGBA", (size, size), (0, 0, 0, 0))
    px = grad.load()
    for j in range(size):
        for i in range(size):
            d = math.hypot(i - rr, j - rr) / rr
            if d >= 1.0:
                continue
            a = int(255 * 0.58 * strength * (1.0 - d) ** 1.8)
            if a > 0:
                px[i, j] = (255, 228, 168, a)
    base = cv.img.convert("RGBA")
    base.alpha_composite(grad, (int(round(x * R - rr)), int(round(y * R - rr))))
    cv.img = base.convert("RGB")


def _candle(cv, x, base, s=1.0, lit=True):
    """Candle on a surface: wax column, wick, flame, glow and its own shadow."""
    lay = cv.layer((x - 70 * s, base - 150 * s, x + 70 * s, base + 20 * s))
    lay.ell((x - 34 * s, base - 8 * s, x + 34 * s, base + 10 * s), (36, 40, 56))
    lay.rr((x - 15 * s, base - 84 * s, x + 15 * s, base - 2 * s), 6 * s, (238, 230, 208))
    lay.rr((x - 15 * s, base - 84 * s, x + 15 * s, base - 74 * s), 4 * s, (250, 244, 224))
    cv.paste(lay)
    if lit:
        _glow(cv, x, base - 108 * s, r=52 * s, strength=1.5)
        lay2 = cv.layer((x - 26 * s, base - 150 * s, x + 26 * s, base - 70 * s))
        lay2.ell((x - 9 * s, base - 128 * s, x + 9 * s, base - 84 * s), (252, 196, 96))
        lay2.ell((x - 5 * s, base - 120 * s, x + 5 * s, base - 92 * s), (255, 240, 190))
        cv.paste(lay2)


# ---------------------------------------------------------------- decors
def street_night():
    cv = Canvas(R=2.0, seed=531)
    _night(cv, 531, moon=(760, 330, 88))
    _night_clouds(cv, 533, 3)
    _moon(cv, 760, 330, 88)
    _hills(cv, (44, 52, 72), y=1000, h=190, seed=535)
    _housefront(cv, -80, 380, 1040, col=(96, 96, 116), door=150)
    _housefront(cv, 700, 1120, 1020, col=(88, 88, 108), door=880, win=1)
    _lit_windows(cv, [(30, 1090, 92, 74), (206, 1086, 82, 68), (760, 1064, 92, 76), (936, 1060, 82, 70)], 537)
    _lantern(cv, 800, 1010, s=0.9)
    _palms(cv, (60, 1040), GROUND - 8, h=640, seed=539)
    _wall(cv, GROUND - 110, GROUND + 10, (84, 82, 96), cap=(66, 64, 78), x0=-60, x1=300)
    _stones(cv, GROUND - 44, GROUND + 6, 7, seed=541)
    rig.grass_clusters(cv, (-40, GROUND, 1120, BAND_Y + 8), n=16, h=(40, 108), seed=543)
    return cv.img


def street_night_b():
    cv = Canvas(R=2.0, seed=551)
    _night(cv, 551, moon=(300, 300, 78))
    _night_clouds(cv, 553, 2)
    _moon(cv, 300, 300, 78)
    _hills(cv, (44, 52, 72), y=1010, h=180, seed=555)
    _housefront(cv, -80, 420, 1030, col=(92, 92, 112), door=140)
    _lit_windows(cv, [(40, 1092, 88, 72), (214, 1088, 84, 70), (790, 1068, 86, 72)], 557)
    _lantern(cv, 300, 1000, s=0.85)
    _palms(cv, (40, 1050), GROUND - 8, h=600, seed=559)
    _stones(cv, GROUND - 44, GROUND + 6, 6, seed=561)
    rig.grass_clusters(cv, (-40, GROUND, 1120, BAND_Y + 8), n=14, h=(38, 100), seed=563)
    return cv.img


def _interior(seed, wall, wall_dark, lamp_x, lit=True, window=True, moon=True):
    cv = Canvas(R=2.0, seed=seed)
    """One room: plaster wall with a shelf of pots, a window with moonlight, a small
    table with the oil lamp, and a rug on the floor. Fills the upper half so the frame
    never reads empty."""
    cv.fill_grad([(0.0, wall_dark), (0.45, wall), (1.0, wall_dark)])
    lay = cv.layer((-60, -60, 1140, GROUND + 40))
    lay.rr((-60, -60, 1140, GROUND + 40), 0, wall)
    lay.rr((-60, GROUND - 120, 1140, GROUND + 40), 0, (84, 72, 68))        # floor
    lay.rr((-60, GROUND - 132, 1140, GROUND - 110), 6, (62, 54, 52))       # skirting
    lay.rr((80, 640, 420, 664), 6, (74, 60, 50))                           # shelf
    for i, (x, w, h) in enumerate(((130, 54, 74), (215, 44, 60), (300, 62, 86), (372, 40, 54))):
        lay.rr((x, 640 - h, x + w, 640), 8, (96, 76, 62) if i % 2 else (120, 92, 70))
    cv.paste(lay)
    if window:
        lay2 = cv.layer((620, 300, 960, 720))
        lay2.rr((600, 280, 980, 740), 10, (52, 44, 44))
        lay2.rr((620, 300, 960, 720), 8, (36, 44, 66))
        if moon:
            lay2.ell((760, 340, 880, 460), (238, 236, 214))
        lay2.rr((784, 300, 796, 720), 4, (52, 44, 44))
        lay2.rr((620, 500, 960, 512), 4, (52, 44, 44))
        cv.paste(lay2)
    # small table with legs, on the floor
    lay3 = cv.layer((150, 940, 540, GROUND + 20))
    lay3.rr((150, 960, 540, 1004), 10, (112, 80, 54))
    lay3.rr((180, 1004, 208, GROUND - 6), 6, (96, 68, 46))
    lay3.rr((482, 1004, 510, GROUND - 6), 6, (96, 68, 46))
    cv.paste(lay3)
    # rug
    lay4 = cv.layer((180, GROUND - 96, 900, GROUND + 10))
    lay4.rr((200, GROUND - 70, 980, GROUND - 14), 14, (92, 66, 60))
    lay4.rr((228, GROUND - 60, 952, GROUND - 26), 10, (112, 80, 70))
    cv.paste(lay4)
    if lit:
        _glow(cv, lamp_x, 930, r=58, strength=1.6)
    _candle(cv, lamp_x, 960, s=1.05, lit=lit)
    return cv.img


def room_lamp():
    """Salim's room, the oil lamp still burning."""
    return _interior(seed=571, wall=hx("#4A4152"), wall_dark=hx("#3A3444"),
                     lamp_x=330, lit=True)


def room_dark():
    """The same room after the oil ran out: no flame, only the moon in the window."""
    return _interior(seed=581, wall=hx("#2A3042"), wall_dark=hx("#1F2432"),
                     lamp_x=330, lit=False)


def neighbour_room():
    """The old neighbour's room: her own candle on the table lights the wall."""
    return _interior(seed=591, wall=hx("#3A3038"), wall_dark=hx("#2A232C"),
                     lamp_x=330, lit=True)


def home_morning():
    cv = Canvas(R=2.0, seed=601)
    cv.fill_grad([(0.0, hx("#A9C0D2")), (0.32, hx("#DDE2D2")), (0.6, hx("#F4E7C8")),
                  (0.82, hx("#EFD6AE")), (1.0, hx("#D6BC96"))])
    _sun(cv, 300, 420, 88, (252, 230, 180))
    _night_clouds(cv, 603, 0)
    _hills(cv, (178, 188, 176), y=1015, h=170, seed=605)
    _housefront(cv, -60, 420, 1040, col=(206, 176, 138), door=160)
    _palms(cv, (60, 1030), GROUND - 6, h=650, seed=607)
    _stones(cv, GROUND - 40, GROUND + 6, 6, seed=609)
    rig.grass_clusters(cv, (-40, GROUND, 1120, BAND_Y + 8), n=16, h=(36, 100), seed=611)
    return cv.img


# render_anim looks the decor up by module-level function name
yard = yard_a
DECOR = dict(street_night=street_night, street_night_b=street_night_b, room_lamp=room_lamp,
             room_dark=room_dark, neighbour_room=neighbour_room, home_morning=home_morning,
             yard=yard_a)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="room_dark", cam=A, actors=[_actor(SALIM, 760, seed=0.4, arm_l=54, arm_r=58)]),
    2: dict(decor="room_lamp", cam=B, actors=[_actor(SALIM, 770, seed=1.1, arm_l=56, arm_r=60)]),
    3: dict(decor="room_lamp", cam=C, actors=[_actor(UMM, 760, seed=1.6, arm_l=54, arm_r=58)]),
    4: dict(decor="room_lamp", cam=D, actors=[_actor(SALIM, 780, seed=2.0, arm_l=58, arm_r=62)]),
    5: dict(decor="street_night", cam=E, actors=[_actor(RASHID, 520, seed=0.8, arm_l=56, arm_r=60)]),
    6: dict(decor="street_night", cam=F, actors=[_actor(RASHID, 560, seed=1.4, arm_l=58, arm_r=62)]),
    7: dict(decor="street_night_b", cam=A, actors=[_actor(RASHID, 560, seed=1.9, arm_l=60, arm_r=64)]),
    8: dict(decor="street_night_b", cam=C, actors=[_actor(RASHID, 520, seed=1.2, arm_l=54, arm_r=58)]),
    9: dict(decor="street_night", cam=B, actors=[_actor(RASHID, 540, seed=2.2, arm_l=58, arm_r=62)]),
    10: dict(decor="street_night_b", cam=D, actors=[_actor(SALIM, 620, flip=True, seed=1.0, arm_l=56, arm_r=60)]),
    11: dict(decor="street_night", cam=F, actors=[_actor(OLD, 620, seed=1.7, arm_l=54, arm_r=58)]),
    12: dict(decor="neighbour_room", cam=C, actors=[_actor(SALIM, 760, flip=True, seed=0.6, arm_l=58, arm_r=62)]),
    13: dict(decor="neighbour_room", cam=A, actors=[_actor(OLD, 740, seed=1.5, arm_l=56, arm_r=60)]),
    14: dict(decor="street_night", cam=E, actors=[_actor(SALIM, 560, flip=True, seed=2.1, arm_l=58, arm_r=62)]),
    15: dict(decor="street_night_b", cam=B, actors=[_actor(BOY2, 520, seed=1.3, arm_l=56, arm_r=60),
                                                    _actor(SALIM, 760, flip=True, seed=0.9, arm_l=58, arm_r=62)]),
    16: dict(decor="street_night_b", cam=D, actors=[_actor(BOY2, 560, seed=1.8, arm_l=60, arm_r=64),
                                                    _actor(SALIM, 760, flip=True, seed=2.3, arm_l=58, arm_r=62)]),
    17: dict(decor="street_night", cam=F, actors=[_actor(SALIM, 560, flip=True, seed=1.1, arm_l=56, arm_r=60)]),
    18: dict(decor="room_lamp", cam=C, actors=[_actor(SALIM, 770, seed=1.6, arm_l=58, arm_r=62)]),
    19: dict(decor="room_lamp", cam=A, actors=[_actor(UMM, 760, seed=2.0, arm_l=56, arm_r=60)]),
    20: dict(decor="room_lamp", cam=E, actors=[_actor(SALIM, 770, seed=0.7, arm_l=58, arm_r=62)]),
    21: dict(decor="home_morning", cam=B, actors=[_actor(OLD, 520, seed=1.4, arm_l=56, arm_r=60)]),
    22: dict(decor="home_morning", cam=D, actors=[_actor(BOY2, 560, seed=1.9, arm_l=58, arm_r=62)]),
    23: dict(decor="street_night", cam=F, actors=[_actor(RASHID, 560, seed=0.5, arm_l=56, arm_r=60)]),
    24: dict(decor="yard", cam=C, actors=[_actor(RASHID, 560, seed=1.2, arm_l=58, arm_r=62),
                                          _actor(SALIM, 800, flip=True, seed=2.1, arm_l=56, arm_r=60)]),
    25: dict(decor="street_night_b", cam=A, actors=[_actor(SALIM, 620, seed=1.7, arm_l=56, arm_r=60)]),
    26: dict(decor="street_night", cam=D, actors=[_actor(SALIM, 560, seed=2.2, arm_l=58, arm_r=62)]),
    27: dict(decor="street_night", cam=B, actors=[_actor(SALIM, 600, seed=1.0, arm_l=56, arm_r=60)]),
}


# ---------------------------------------------------------------- cards
def title_card():
    return street_night()


def moral_card():
    return street_night_b()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep32/images")
    out.mkdir(parents=True, exist_ok=True)
    if "--cards" in sys.argv:
        title_card().convert("RGB").save(out / "title.png")
        moral_card().convert("RGB").save(out / "moral.png")
        print("cards written to", out)
