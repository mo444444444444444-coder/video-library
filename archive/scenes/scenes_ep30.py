#!/usr/bin/env python3
"""scenes_ep30.py - «الميزانُ العَدل» - the shop with the copper scale, the lane and the yard.

Reuses the approved decors from ep27 (shop / three yards / olive grove / interior) and adds
one new prop: the old copper balance that sits on the shop counter. One ground line per
decor, one sun per location, and the scale is drawn as its own layer so it reads as an
object standing on the counter, with its own contact shadow.
"""
import math
import random

import rig
from paperart import Canvas, hx

from scenes_ep24 import (GROUND, BAND_Y, WALL_TOP, _actor, _sun, _birds, _hills,
                         _wall, _crowd, _stones, _seedling)
from scenes_ep25 import _housefront, _palms, room
from scenes_ep27 import (dukkan as _dukkan, yard_a as _yard_a, yard_b as _yard_b,
                         yard_c as _yard_c, yard_dusk as _yard_dusk, grove as _grove,
                         _rope_coil, _crate)

SALIM = dict(kind="boy", s=1.34)
RASHID = dict(kind="granny", s=1.40, fig=dict(dress=hx("#C9C0AE")))
UMM = dict(kind="granny", s=1.34, fig=dict(dress=hx("#B9C6BE")))
MAN = dict(kind="man", s=1.38)
OLD = dict(kind="granny", s=1.24, fig=dict(dress=hx("#B0A48E")))

COPPER = (188, 132, 74)
COPPER_D = (150, 100, 54)


# ---------------------------------------------------------------- the scale
def _scale(cv, x, base, tilt=0.0):
    """Old copper balance on its own stand: foot, post, beam, two pans and a pointer.
    Its feet sit on the ground line and the whole thing stays under the awning."""
    lay = cv.layer((x - 220, base - 360, x + 220, base + 30))
    lay.ell((x - 120, base - 18, x + 120, base + 16), (128, 108, 84))        # contact shadow
    lay.rr((x - 84, base - 30, x + 84, base - 2), 8, COPPER_D)               # foot plate
    lay.rr((x - 12, base - 252, x + 12, base - 24), 5, COPPER)               # post
    lay.rr((x - 28, base - 270, x + 28, base - 250), 6, COPPER_D)            # head
    dy = int(math.tan(tilt) * 132) if tilt else 0
    lay.capsule((x - 132, base - 256 - dy), (x + 132, base - 256 + dy), 9, COPPER)
    for sgn in (-1, 1):
        px = x + sgn * 132
        py = base - 256 + sgn * dy
        lay.line([(px, py), (px, base - 176)], 4, COPPER_D)                   # chain
        lay.ell((px - 48, base - 182, px + 48, base - 148), COPPER)           # pan
        lay.ell((px - 34, base - 176, px + 34, base - 154), COPPER_D)         # pan hollow
    lay.line([(x, base - 256), (x, base - 288)], 5, COPPER_D)                 # pointer
    cv.paste(lay)


def dukkan_scale():
    """The shop counter with the copper scale on it (scenes 2-6, 9-18, 20-23)."""
    cv = Canvas(R=2.0, seed=421)
    cv.img = _dukkan()
    _scale(cv, 430, GROUND)
    return cv.img


def dukkan_scale_tilt():
    """Same counter, beam tilted: the finger on the pan (scene 5) and the slipped pan (scene 9)."""
    cv = Canvas(R=2.0, seed=421)
    cv.img = _dukkan()
    _scale(cv, 430, GROUND, tilt=0.06)
    return cv.img


def dukkan_empty():
    """The shop front without the scale, for the scenes where nobody is weighing."""
    return _dukkan()


# render_anim looks the decor up by module-level function name
shop = dukkan_empty
shop_scale = dukkan_scale
shop_tilt = dukkan_scale_tilt
yard_a = _yard_a
yard_b = _yard_b
yard_c = _yard_c
yard_dusk = _yard_dusk
grove = _grove

DECOR = dict(shop=shop, shop_scale=shop_scale, shop_tilt=shop_tilt, yard_a=yard_a,
             yard_b=yard_b, yard_c=yard_c, yard_dusk=yard_dusk, grove=grove, room=room)

# six camera setups so consecutive scenes never share a framing
A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="shop", cam=A, actors=[_actor(RASHID, 320, seed=0.4, arm_l=30, arm_r=34),
                                         _actor(SALIM, 700, flip=True, seed=0.9, arm_l=26, arm_r=30)]),
    2: dict(decor="shop_scale", cam=B, actors=[_actor(RASHID, 640, flip=True, seed=1.2, arm_l=40, arm_r=46)]),
    3: dict(decor="shop_scale", cam=C, actors=[_actor(RASHID, 660, flip=True, seed=1.6, arm_l=52, arm_r=58)]),
    4: dict(decor="shop_scale", cam=D, actors=[_actor(OLD, 300, seed=0.8, arm_l=24, arm_r=28),
                                               _actor(SALIM, 720, flip=True, seed=1.4, arm_l=34, arm_r=38)]),
    5: dict(decor="shop_tilt", cam=E, actors=[_actor(SALIM, 700, flip=True, seed=2.0, arm_l=58, arm_r=62)]),
    6: dict(decor="shop_tilt", cam=F, actors=[_actor(OLD, 320, seed=1.1, arm_l=30, arm_r=34)]),
    7: dict(decor="shop_scale", cam=A, actors=[_actor(SALIM, 740, flip=True, seed=1.7, arm_l=44, arm_r=48)]),
    8: dict(decor="shop", cam=C, actors=[_actor(MAN, 300, seed=0.6, arm_l=28, arm_r=32),
                                         _actor(SALIM, 730, flip=True, seed=1.9, arm_l=36, arm_r=40)]),
    9: dict(decor="shop_tilt", cam=B, actors=[_actor(SALIM, 710, flip=True, seed=2.2, arm_l=50, arm_r=54)]),
    10: dict(decor="shop_scale", cam=D, actors=[_actor(MAN, 330, seed=1.3, arm_l=46, arm_r=52)]),
    11: dict(decor="shop_scale", cam=F, actors=[_actor(SALIM, 700, flip=True, seed=0.9, arm_l=62, arm_r=66)]),
    12: dict(decor="shop", cam=E, actors=[_actor(RASHID, 520, seed=1.5, arm_l=38, arm_r=42)]),
    13: dict(decor="shop_scale", cam=C, actors=[_actor(RASHID, 630, flip=True, seed=2.1, arm_l=44, arm_r=48)]),
    14: dict(decor="shop_scale", cam=A, actors=[_actor(RASHID, 650, flip=True, seed=1.0, arm_l=54, arm_r=58),
                                                _actor(SALIM, 320, seed=1.8, arm_l=26, arm_r=30)]),
    15: dict(decor="shop_scale", cam=B, actors=[_actor(SALIM, 700, flip=True, seed=2.3, arm_l=42, arm_r=46)]),
    16: dict(decor="shop_scale", cam=D, actors=[_actor(SALIM, 720, flip=True, seed=1.2, arm_l=30, arm_r=34)]),
    17: dict(decor="shop_scale", cam=F, actors=[_actor(SALIM, 690, flip=True, seed=2.0, arm_l=48, arm_r=52)]),
    18: dict(decor="shop_scale", cam=C, actors=[_actor(MAN, 330, seed=0.7, arm_l=34, arm_r=38)]),
    19: dict(decor="yard_b", cam=E, actors=[_actor(SALIM, 430, seed=1.6, arm_l=22, arm_r=26)]),
    20: dict(decor="shop_scale", cam=A, actors=[_actor(RASHID, 640, flip=True, seed=1.4, arm_l=46, arm_r=50),
                                                _actor(SALIM, 300, seed=2.1, arm_l=24, arm_r=28)]),
    21: dict(decor="shop_scale", cam=B, actors=[_actor(SALIM, 710, flip=True, seed=1.1, arm_l=40, arm_r=44),
                                                _actor(MAN, 300, seed=0.5, arm_l=26, arm_r=30)]),
    22: dict(decor="shop_scale", cam=D, actors=[_actor(OLD, 320, seed=1.9, arm_l=28, arm_r=32),
                                                _actor(SALIM, 720, flip=True, seed=0.8, arm_l=38, arm_r=42)]),
    23: dict(decor="shop_scale", cam=F, actors=[_actor(OLD, 340, seed=2.2, arm_l=34, arm_r=38)]),
    24: dict(decor="yard_a", cam=C, actors=[_actor(RASHID, 380, seed=1.3, arm_l=32, arm_r=36),
                                            _actor(SALIM, 700, flip=True, seed=0.6, arm_l=28, arm_r=32)]),
    25: dict(decor="shop", cam=E, actors=[_actor(SALIM, 560, seed=1.7, arm_l=30, arm_r=34)]),
    26: dict(decor="yard_dusk", cam=A, actors=[_actor(RASHID, 700, flip=True, seed=1.0, arm_l=36, arm_r=40)]),
    27: dict(decor="yard_dusk", cam=F, actors=[_actor(SALIM, 620, seed=1.6, arm_l=26, arm_r=30)]),
}


# ---------------------------------------------------------------- cards
def title_card():
    """Title card: the shop front with the copper scale on its stand."""
    cv = Canvas(R=2.0, seed=651)
    cv.img = _dukkan()
    _scale(cv, 430, GROUND)
    return cv.img


def moral_card():
    """Moral card: the village at dusk, the hour the day's work is weighed."""
    return _yard_dusk()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep30/images")
    out.mkdir(parents=True, exist_ok=True)
    if "--cards" in sys.argv:
        title_card().convert("RGB").save(out / "title.png")
        moral_card().convert("RGB").save(out / "moral.png")
        print("cards written to", out)
