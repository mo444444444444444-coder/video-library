#!/usr/bin/env python3
"""scenes_ep27.py - «بِئرُ الحَيِّ» - 3 new decors (well yard / shop / olive grove) plus
the approved interior. One ground line, depth layers, one sun per location, the well
moves left/right between scenes and a foreground prop breaks its vertical line.
"""
import math
import random

import rig
from paperart import Canvas, hx

from scenes_ep24 import (GROUND, BAND_Y, WALL_TOP, _actor, _sun, _birds, _hills,
                         _wall, _crowd, _stones, _seedling)
from scenes_ep25 import _housefront, _palms, room

SALIM = dict(kind="boy", s=1.34)
RASHID = dict(kind="granny", s=1.40, fig=dict(dress=hx("#C9C0AE")))
UMM = dict(kind="granny", s=1.34, fig=dict(dress=hx("#B9C6BE")))


# ---------------------------------------------------------------- props
def _well(cv, x, base, broken=False):
    """Stone well: a raised block parapet, a small dark water mouth, two posts and a
    pulley with the rope. Feet of the parapet sit on the ground line."""
    lay = cv.layer((x - 240, base - 480, x + 240, base + 40))
    lay.ell((x - 186, base - 26, x + 186, base + 24), (146, 126, 98))     # ground shadow
    # parapet body + top face
    lay.rr((x - 126, base - 150, x + 126, base - 4), 18, (156, 134, 100))
    lay.ell((x - 126, base - 196, x + 126, base - 96), (176, 154, 118))
    lay.ell((x - 96, base - 178, x + 96, base - 112), (62, 54, 48))       # mouth
    lay.ell((x - 76, base - 166, x + 76, base - 124), (36, 54, 62))       # water
    lay.ell((x - 44, base - 158, x + 30, base - 138), (74, 104, 116))     # water shine
    # block seams on the parapet face and around the top face
    for k in range(7):
        bx = x - 108 + k * 36
        lay.rr((bx - 15, base - 146, bx + 15, base - 8), 4,
               (166, 144, 108) if k % 2 else (144, 122, 90))
    for k in range(16):
        a = math.pi * (k + 0.5) / 16
        bx, by = x + math.cos(a) * 118, base - 146 + math.sin(a) * 48
        lay.rr((bx - 17, by - 12, bx + 17, by + 12), 4,
               (186, 164, 128) if k % 2 else (160, 138, 106))
    # posts, crossbeam, pulley
    lay.rr((x - 112, base - 392, x - 84, base - 150), 7, (128, 96, 66))
    lay.rr((x + 84, base - 392, x + 112, base - 150), 7, (128, 96, 66))
    lay.rr((x - 124, base - 410, x + 124, base - 382), 9, (146, 112, 78))
    lay.ell((x - 40, base - 388, x + 40, base - 316), (150, 116, 80))
    lay.ell((x - 24, base - 378, x + 24, base - 326), (104, 76, 52))
    # rope + bucket
    if broken:
        lay.line([(x - 8, base - 326), (x - 40, base - 232)], 8, (206, 186, 142))
        lay.line([(x + 10, base - 324), (x + 52, base - 268)], 8, (206, 186, 142))
        lay.rr((x - 74, base - 84, x - 22, base - 40), 6, (150, 116, 80))
    else:
        lay.line([(x, base - 320), (x, base - 168)], 8, (206, 186, 142))
        lay.rr((x - 42, base - 168, x + 42, base - 104), 7, (156, 120, 82))
        lay.rr((x - 42, base - 146, x + 42, base - 128), 5, (126, 94, 62))
    cv.paste(lay)


def _crate(cv, x, base, w=150, h=110, col=(168, 128, 86)):
    lay = cv.layer((x - w, base - h - 30, x + w, base + 30))
    lay.ell((x - w * 0.9, base - 14, x + w * 0.9, base + 18), (140, 120, 92))
    lay.rr((x - w / 2, base - h, x + w / 2, base), 6, col)
    for k in range(1, 3):
        lay.rr((x - w / 2, base - h * k / 3 - 5, x + w / 2, base - h * k / 3 + 5), 3,
               tuple(max(0, c - 26) for c in col))
    cv.paste(lay)


def _rope_coil(cv, x, y, r=54, col=(206, 186, 142)):
    """A coiled rope: one filled loop, then darker inner turns to read as coils."""
    lay = cv.layer((x - r - 24, y - r - 24, x + r + 24, y + r + 24))
    lay.ell((x - r, y - r * 0.74, x + r, y + r * 0.74), col)
    for k in (0.70, 0.44, 0.20):
        pts = [(x + math.cos(a) * r * k, y + math.sin(a) * r * 0.74 * k)
               for a in [i * math.pi / 8 for i in range(17)]]
        lay.line(pts, 6, (152, 128, 94))
    cv.paste(lay)


def _olive(cv, x, base, h=560, s=1.0, seed=1):
    rnd = random.Random(seed)
    lay = cv.layer((x - 300 * s, base - h - 220, x + 300 * s, base + 30))
    lay.ell((x - 150 * s, base - 16, x + 150 * s, base + 22), (140, 126, 96))
    lay.rr((x - 26 * s, base - h * 0.62, x + 26 * s, base), 8, (112, 88, 62))
    for k in range(3):
        bx = x + rnd.uniform(-40, 40) * s
        lay.line([(bx, base - h * 0.5), (bx + rnd.uniform(-60, 60) * s, base - h * 0.72)],
                 13 * s, (112, 88, 62))
    for k in range(7):
        cx = x + rnd.uniform(-170, 170) * s
        cy = base - h * 0.74 + rnd.uniform(-70, 60) * s
        rr = rnd.uniform(72, 104) * s
        lay.ell((cx - rr, cy - rr * 0.82, cx + rr, cy + rr * 0.82), (128, 142, 106))
    for k in range(5):
        cx = x + rnd.uniform(-130, 130) * s
        cy = base - h * 0.76 + rnd.uniform(-40, 40) * s
        rr = rnd.uniform(48, 70) * s
        lay.ell((cx - rr, cy - rr * 0.8, cx + rr, cy + rr * 0.8), (150, 164, 118))
    cv.paste(lay)


# ---------------------------------------------------------------- decors
def _yard(wx, seed, fg="crate", crowd=(), sky=None):
    """Daytime well yard. wx moves the well so no two scenes share the framing."""
    cv = Canvas(R=2.0, seed=seed)
    cv.fill_grad(sky or [(0.0, hx("#BFD3DC")), (0.30, hx("#DCE4D6")), (0.56, hx("#F2E6C8")),
                         (0.78, hx("#EED8B2")), (1.0, hx("#D8C09A"))])
    _sun(cv, 300, 430, 84, (250, 214, 156))
    _hills(cv, (176, 190, 184), y=1010, h=180, seed=seed + 5)
    _housefront(cv, -60, 400, 1040, col=(210, 180, 142), door=140)
    _housefront(cv, 700, 1140, 1000, col=(196, 166, 130), door=860)
    _wall(cv, WALL_TOP + 40, GROUND + 10, (188, 164, 126), cap=(160, 134, 100), x0=400, x1=700)
    _palms(cv, (60, 1040), GROUND - 4, h=680, seed=seed + 7)
    if crowd:
        _crowd(cv, GROUND - 4, crowd, s=0.60)
    _well(cv, wx, GROUND - 2)
    for i, x in enumerate((190, 980)):
        _seedling(cv, x, GROUND - 6, h=118 + i * 16, wilt=0.0, seed=seed + 11 + i)
    _stones(cv, GROUND - 50, GROUND + 6, 7, seed=seed + 13)
    if fg == "crate":
        _crate(cv, wx + 330, GROUND + 6, w=170, h=120)
    elif fg == "coil":
        _rope_coil(cv, wx - 300, GROUND - 120, r=62)
    elif fg == "stones":
        _stones(cv, GROUND - 30, GROUND + 20, 12, seed=seed + 17)
    rig.grass_clusters(cv, (-40, GROUND, 1120, BAND_Y + 8), n=20, h=(40, 112), seed=seed + 19)
    return cv.img


def yard_a():
    return _yard(520, 401, fg="crate", crowd=(300, 360))


def yard_b():
    return _yard(720, 403, fg="coil", crowd=(300,))


def yard_c():
    return _yard(380, 405, fg="stones")


def yard_dusk():
    """Evening: the same yard, warm dusk, families gathered at the well."""
    cv = Canvas(R=2.0, seed=407)
    cv.fill_grad([(0.0, hx("#6C7C9C")), (0.28, hx("#9992A0")), (0.54, hx("#C8A78A")),
                  (0.76, hx("#C69870")), (1.0, hx("#A67A54"))])
    _sun(cv, 190, 690, 48, (238, 196, 158))
    _hills(cv, (94, 94, 106), y=1010, h=180, seed=411)
    _housefront(cv, -60, 400, 1040, col=(142, 120, 104), roof=(104, 82, 64), door=140, win=2)
    _housefront(cv, 700, 1140, 1000, col=(128, 110, 96), roof=(96, 76, 60), door=860, win=1)
    _wall(cv, WALL_TOP + 40, GROUND + 10, (118, 102, 88), cap=(96, 82, 70), x0=400, x1=700)
    _palms(cv, (60, 1040), GROUND - 4, h=680, seed=413)
    _crowd(cv, GROUND - 4, (250, 300, 930, 980), cols=[(72, 70, 84), (86, 78, 88), (64, 66, 80)],
           s=0.58)
    _well(cv, 640, GROUND - 2)
    _crate(cv, 260, GROUND + 6, w=150, h=104, col=(120, 92, 66))
    _stones(cv, GROUND - 50, GROUND + 6, 7, seed=415)
    rig.grass_clusters(cv, (-40, GROUND, 1120, BAND_Y + 8), n=18, h=(34, 96), seed=417,
                       colours=[(74, 72, 52), (60, 62, 48)])
    return cv.img


def dukkan():
    """The small shop: striped awning, wooden shutter, rope coils and sacks."""
    cv = Canvas(R=2.0, seed=421)
    cv.fill_grad([(0.0, hx("#C4D7DE")), (0.32, hx("#DFE7D8")), (0.58, hx("#F3E8CC")),
                  (0.80, hx("#F0DCB8")), (1.0, hx("#DCC6A2"))])
    _sun(cv, 300, 430, 84, (250, 214, 156))
    _hills(cv, (178, 192, 186), y=1010, h=170, seed=425)
    _housefront(cv, -60, 400, 1040, col=(206, 176, 138), door=140)
    _housefront(cv, 940, 1140, 1020, col=(196, 166, 130), door=1040, win=1)
    # shop front: wall, shutter, awning
    lay = cv.layer((60, 700, 1020, GROUND + 40))
    lay.rr((150, 820, 930, GROUND + 6), 10, (176, 142, 106))
    lay.rr((196, 900, 560, GROUND + 4), 8, (128, 96, 68))       # doorway shadow
    lay.rr((600, 940, 880, GROUND + 2), 8, (140, 106, 74))      # counter
    for k in range(7):                                          # awning stripes
        c = (198, 84, 72) if k % 2 else (240, 226, 198)
        lay.rr((140 + k * 114, 700, 250 + k * 114, 806), 6, c)
    lay.rr((136, 694, 940, 716), 6, (150, 116, 82))
    cv.paste(lay)
    _rope_coil(cv, 700, 900, r=58)
    _rope_coil(cv, 800, 866, r=44)
    _crate(cv, 300, GROUND + 4, w=170, h=120, col=(170, 130, 88))
    for i, x in enumerate((930,)):
        _seedling(cv, x, GROUND - 6, h=124, wilt=0.0, seed=427)
    _stones(cv, GROUND - 50, GROUND + 6, 6, seed=429)
    rig.grass_clusters(cv, (-40, GROUND, 1120, BAND_Y + 8), n=18, h=(36, 104), seed=431)
    return cv.img


def grove():
    """Olive grove with a dry stone wall and a dirt path."""
    cv = Canvas(R=2.0, seed=441)
    cv.fill_grad([(0.0, hx("#C6D8DE")), (0.30, hx("#E1E8D8")), (0.56, hx("#F4E9CC")),
                  (0.78, hx("#F1DCB6")), (1.0, hx("#DBC49E"))])
    _sun(cv, 300, 430, 84, (250, 214, 156))
    _hills(cv, (176, 190, 184), y=1010, h=180, seed=445)
    _olive(cv, 60, GROUND - 10, h=780, s=0.96, seed=447)
    _olive(cv, 1050, GROUND - 10, h=740, s=0.90, seed=449)
    _olive(cv, 1010, GROUND - 40, h=640, s=0.62, seed=451)
    _wall(cv, GROUND - 130, GROUND + 10, (176, 154, 118), cap=(148, 124, 92), x0=-60, x1=380)
    _wall(cv, GROUND - 130, GROUND + 10, (176, 154, 118), cap=(148, 124, 92), x0=820, x1=1140)
    _stones(cv, GROUND - 50, GROUND + 6, 10, seed=453)
    rig.grass_clusters(cv, (-40, GROUND, 1120, BAND_Y + 8), n=22, h=(42, 120), seed=455)
    return cv.img


DECOR = dict(yard_a=yard_a, yard_b=yard_b, yard_c=yard_c, yard_dusk=yard_dusk,
             dukkan=dukkan, grove=grove, room=room)

# six camera setups so consecutive scenes never share a framing
A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="yard_a", cam=A, actors=[_actor(RASHID, 380, seed=0.4, arm_l=34, arm_r=40)]),
    2: dict(decor="yard_b", cam=B, actors=[_actor(SALIM, 430, seed=0.9, arm_l=40, arm_r=46)]),
    3: dict(decor="yard_c", cam=C, actors=[_actor(RASHID, 690, flip=True, seed=1.2, arm_l=30, arm_r=36)]),
    4: dict(decor="yard_a", cam=E, actors=[_actor(SALIM, 700, flip=True, seed=1.6, arm_l=56, arm_r=60)]),
    5: dict(decor="yard_b", cam=A, actors=[_actor(SALIM, 430, seed=0.7, arm_l=48, arm_r=54)]),
    6: dict(decor="yard_c", cam=F, actors=[_actor(SALIM, 480, flip=True, seed=1.8, arm_l=24, arm_r=30),
                                          _actor(RASHID, 940, flip=True, seed=2.2, mute=True)]),
    7: dict(decor="yard_a", cam=D, actors=[_actor(UMM, 420, seed=1.1, arm_l=44, arm_r=50)]),
    8: dict(decor="yard_b", cam=C, actors=[_actor(SALIM, 430, seed=0.6, arm_l=18, arm_r=22)]),
    9: dict(decor="room", cam=B, actors=[_actor(SALIM, 430, y=1600, seed=1.5, arm_l=26, arm_r=32),
                                        _actor(UMM, 720, y=1600, flip=True, seed=2.0, mute=True)]),
    10: dict(decor="dukkan", cam=E, actors=[_actor(SALIM, 420, seed=0.8, arm_l=42, arm_r=48)]),
    11: dict(decor="dukkan", cam=A, actors=[_actor(RASHID, 780, flip=True, seed=2.1, arm_l=36, arm_r=42)]),
    12: dict(decor="yard_c", cam=C, actors=[_actor(SALIM, 520, seed=1.0, arm_l=34, arm_r=40),
                                           _actor(RASHID, 820, flip=True, seed=1.3, mute=True)]),
    13: dict(decor="yard_a", cam=F, actors=[_actor(RASHID, 800, flip=True, seed=1.7, arm_l=46, arm_r=52)]),
    14: dict(decor="yard_b", cam=D, actors=[_actor(SALIM, 440, seed=0.5, arm_l=40, arm_r=46),
                                           _actor(dict(UMM, s=0.86), 300, seed=2.3, mute=True)]),
    15: dict(decor="yard_c", cam=B, actors=[_actor(SALIM, 520, y=GROUND - 128, seed=1.4, arm_l=58, arm_r=64)]),
    16: dict(decor="yard_a", cam=E, actors=[_actor(SALIM, 640, y=GROUND - 128, seed=2.2, arm_l=50, arm_r=56)]),
    17: dict(decor="yard_b", cam=A, actors=[_actor(RASHID, 420, seed=1.2, arm_l=34, arm_r=38)]),
    18: dict(decor="yard_c", cam=C, actors=[_actor(SALIM, 620, seed=0.7, arm_l=44, arm_r=50)]),
    19: dict(decor="yard_a", cam=F, actors=[_actor(SALIM, 520, flip=True, seed=1.9, arm_l=52, arm_r=58),
                                           _actor(UMM, 900, flip=True, seed=2.4, mute=True)]),
    20: dict(decor="yard_b", cam=D, actors=[_actor(UMM, 500, seed=1.1, arm_l=42, arm_r=48)]),
    21: dict(decor="yard_c", cam=A, actors=[_actor(RASHID, 640, flip=True, seed=0.6, arm_l=48, arm_r=54)]),
    22: dict(decor="yard_a", cam=C, actors=[_actor(SALIM, 760, flip=True, seed=1.8, arm_l=38, arm_r=44)]),
    23: dict(decor="yard_b", cam=E, actors=[_actor(SALIM, 400, seed=0.9, arm_l=42, arm_r=46),
                                           _actor(dict(UMM, s=0.84), 320, seed=1.4, mute=True)]),
    24: dict(decor="grove", cam=B, actors=[_actor(SALIM, 430, seed=1.3, arm_l=44, arm_r=50),
                                          _actor(RASHID, 690, flip=True, seed=1.0, mute=True)]),
    25: dict(decor="yard_dusk", cam=D, actors=[_actor(SALIM, 420, seed=2.0, arm_l=40, arm_r=46)]),
    26: dict(decor="yard_dusk", cam=A, actors=[_actor(RASHID, 700, flip=True, seed=1.0, arm_l=36, arm_r=42)]),
    27: dict(decor="yard_dusk", cam=F, actors=[_actor(SALIM, 620, seed=1.6, arm_l=44, arm_r=48),
                                              _actor(RASHID, 260, seed=0.8, mute=True)]),
}


# ---------------------------------------------------------------- cards
def title_card():
    cv = Canvas(R=2.0, seed=461)
    cv.fill_grad([(0.0, hx("#6C7C9C")), (0.28, hx("#9992A0")), (0.54, hx("#C8A78A")),
                  (0.76, hx("#C69870")), (1.0, hx("#A67A54"))])
    _sun(cv, 190, 690, 48, (238, 196, 158))
    _hills(cv, (94, 94, 106), y=990, h=180, seed=465)
    _housefront(cv, -60, 420, 1040, col=(142, 120, 104), roof=(104, 82, 64), door=160)
    _housefront(cv, 720, 1140, 1000, col=(128, 110, 96), roof=(96, 76, 60), door=880)
    _palms(cv, (60, 1040), GROUND - 4, h=680, seed=467)
    _well(cv, 560, GROUND - 2)
    rig.grass_clusters(cv, (-40, GROUND, 1120, BAND_Y + 8), n=20, h=(34, 96), seed=469)
    return cv.img


def moral_card():
    cv = Canvas(R=2.0, seed=471)
    cv.fill_grad([(0.0, hx("#6C7C9C")), (0.28, hx("#9992A0")), (0.54, hx("#C8A78A")),
                  (0.76, hx("#C69870")), (1.0, hx("#A67A54"))])
    _sun(cv, 190, 700, 46, (238, 196, 158))
    _hills(cv, (94, 94, 106), y=1000, h=170, seed=473)
    _housefront(cv, -60, 420, 1040, col=(142, 120, 104), roof=(104, 82, 64), door=160)
    _well(cv, 640, GROUND - 2)
    rig.grass_clusters(cv, (-40, GROUND, 1120, BAND_Y + 8), n=18, h=(30, 84), seed=475,
                       colours=[(74, 72, 52), (60, 62, 48)])
    return cv.img


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep27/images")
    out.mkdir(parents=True, exist_ok=True)
    if "--cards" in sys.argv:
        title_card().convert("RGB").save(out / "title.png")
        moral_card().convert("RGB").save(out / "moral.png")
        print("cards written to", out)
