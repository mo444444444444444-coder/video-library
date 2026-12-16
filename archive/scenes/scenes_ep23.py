#!/usr/bin/env python3
"""scenes_ep23.py - «الجِسرُ الخَشَبيّ» - 3 decor sets, actor casts, camera moves.

Decor functions draw the background only (R=2 plate, no figures): the rig adds
the animated cast per frame in design coordinates.
"""
import math
import random

import rig
from paperart import Canvas, hx

GROUND = 1540
BAND_Y = 1600

SALIM = dict(kind="boy", s=1.34)
HODA = dict(kind="boy", s=1.28, fig=dict(dress=hx("#E8D6E4"), hair=(58, 40, 34)))
CARP = dict(kind="granny", s=1.36, fig=dict(dress=hx("#D8D2C0")))
UMM = dict(kind="granny", s=1.34, fig=dict(dress=hx("#CFD8C6")))
FARM = dict(kind="granny", s=1.30, fig=dict(dress=hx("#D9CBA6")))


def _actor(base, x, y=GROUND, flip=False, mute=False, arm_l=20, arm_r=26, seed=0.0, amp=12):
    a = dict(base)
    a.update(dict(x=x, y=y, flip=flip, mute=mute, arm_l=arm_l, arm_r=arm_r,
                  seed=seed, arm_amp=amp, arm_hz=0.5))
    return a


def _sky(cv, stops):
    cv.fill_grad(stops)


def _birds(cv, box, n=4, seed=3):
    rnd = random.Random(seed)
    lay = cv.layer(box)
    for i in range(n):
        bx = box[0] + rnd.uniform(0, box[2] - box[0] - 60)
        by = box[1] + rnd.uniform(20, box[3] - box[1] - 20)
        s = rnd.uniform(0.6, 1.0)
        lay.capsule((bx, by), (bx + 16 * s, by - 9 * s), 3.0, (86, 62, 52))
        lay.capsule((bx + 16 * s, by - 9 * s), (bx + 32 * s, by), 3.0, (86, 62, 52))
    cv.paste(lay)


def _sun(cv, x, y, r, col, glow=0.0):
    """One disc only: no halo ring, so no second sun can appear."""
    lay = cv.layer((x - r * 1.1, y - r * 1.1, x + r * 1.1, y + r * 1.1))
    lay.ell((x - r, y - r, x + r, y + r), col)
    cv.paste(lay)


# ---------------------------------------------------------------- decor 1
def streambank():
    """Morning: village bank, the stream, the far side with the school."""
    cv = Canvas(R=2.0, seed=21)
    _sky(cv, [(0.0, hx("#BBD6E2")), (0.28, hx("#D3E5E4")), (0.5, hx("#EDE9CE")),
              (0.66, hx("#F5E6C4")), (1.0, hx("#E4CFA6"))])
    _sun(cv, 830, 400, 96, (250, 214, 150))
    _birds(cv, (90, 300, 620, 470), n=5)
    # far hills
    lay = cv.layer((-60, 1040, 1140, 1400))
    lay.poly([(-60, 1290), (160, 1120), (360, 1250), (560, 1080), (760, 1240),
              (980, 1110), (1140, 1270), (1140, 1400), (-60, 1400)], (176, 190, 178))
    cv.paste(lay)
    # far bank with school block
    lay = cv.layer((-60, 1150, 1140, 1290))
    lay.rr((-60, 1160, 1140, 1290), 0, (200, 190, 150))
    lay.rr((660, 1030, 980, 1170), 8, (232, 214, 178))
    lay.poly([(646, 1036), (994, 1036), (820, 952)], (176, 120, 84))
    lay.rr((760, 1100, 820, 1170), 5, (150, 100, 66))
    for x in (690, 870):
        lay.rr((x, 1064, x + 52, 1108), 5, (250, 226, 168))
    cv.paste(lay)
    # water
    lay = cv.layer((-60, 1270, 1140, 1440))
    lay.rr((-60, 1270, 1140, 1440), 0, (128, 176, 184))
    rnd = random.Random(9)
    for i in range(20):
        y = 1282 + i * 8
        x = rnd.uniform(-40, 900)
        lay.capsule((x, y), (x + rnd.uniform(60, 190), y), rnd.uniform(2.2, 4.2), (170, 206, 210))
    cv.paste(lay)
    # near bank
    lay = cv.layer((-60, 1430, 1140, 1960))
    lay.rr((-60, 1430, 1140, 1960), 0, (206, 172, 124))
    cv.paste(lay)
    # broken log stub, lying on the near bank
    lay = cv.layer((110, 1470, 430, 1600))
    lay.capsule((140, 1520), (380, 1500), 19, (128, 88, 56))
    lay.ell((352, 1482, 408, 1522), (166, 122, 80))
    cv.paste(lay)
    rig.grass_clusters(cv, (-40, 1548, 1120, BAND_Y + 8), n=26, h=(34, 104), seed=11)
    return cv.img


# ---------------------------------------------------------------- decor 2
def bridgework():
    """Midday: the building site, planks and rope on the near bank."""
    cv = Canvas(R=2.0, seed=33)
    _sky(cv, [(0.0, hx("#CFE0EA")), (0.3, hx("#E4EBDC")), (0.55, hx("#F6EFD2")),
              (0.72, hx("#F8E7C2")), (1.0, hx("#E8D2A8"))])
    _sun(cv, 300, 360, 88, (252, 222, 160))
    _birds(cv, (640, 320, 1060, 460), n=3, seed=6)
    lay = cv.layer((-60, 1020, 1140, 1400))
    lay.poly([(-60, 1270), (200, 1100), (420, 1240), (660, 1070), (900, 1230),
              (1140, 1120), (1140, 1400), (-60, 1400)], (172, 188, 176))
    cv.paste(lay)
    lay = cv.layer((-60, 1330, 1140, 1430))
    lay.rr((-60, 1360, 1140, 1430), 0, (196, 186, 146))
    cv.paste(lay)
    lay = cv.layer((-60, 1300, 1140, 1450))
    lay.rr((-60, 1300, 1140, 1450), 0, (132, 178, 186))
    cv.paste(lay)
    lay = cv.layer((-60, 1440, 1140, 1960))
    lay.rr((-60, 1440, 1140, 1960), 0, (210, 178, 132))
    cv.paste(lay)
    # plank pile + rope coil + hammer on the near bank
    lay = cv.layer((50, 1480, 520, 1600))
    for k in range(3):
        lay.rr((60 + k * 8, 1500 + k * 24, 460 - k * 6, 1530 + k * 24), 5, (150, 104, 64))
    cv.paste(lay)
    lay = cv.layer((680, 1470, 900, 1600))
    for k in range(3):
        lay.ell((700, 1478 + k * 5, 880, 1528 + k * 5), (188, 160, 112))
        lay.ell((718, 1488 + k * 5, 862, 1518 + k * 5), (218, 188, 142))
    cv.paste(lay)
    lay = cv.layer((520, 1480, 700, 1600))
    lay.capsule((560, 1590), (618, 1528), 9, (120, 84, 52))
    lay.rr((602, 1500, 656, 1532), 5, (110, 110, 116))
    cv.paste(lay)
    rig.grass_clusters(cv, (-40, 1548, 1120, BAND_Y + 8), n=22, h=(30, 92), seed=13)
    return cv.img


# ---------------------------------------------------------------- decor 3
def crossing():
    """Dusk: a real bridge - raised deck on posts, water running underneath."""
    cv = Canvas(R=2.0, seed=41)
    _sky(cv, [(0.0, hx("#E7AE7C")), (0.28, hx("#F2C08A")), (0.5, hx("#F8D6A4")),
              (0.68, hx("#FBE4BC")), (1.0, hx("#EBD3AA"))])
    _sun(cv, 790, 470, 90, (246, 168, 112))
    _birds(cv, (120, 340, 560, 470), n=4, seed=8)
    # far hills + far bank
    lay = cv.layer((-60, 1040, 1140, 1400))
    lay.poly([(-60, 1280), (180, 1110), (400, 1250), (620, 1090), (860, 1240),
              (1140, 1130), (1140, 1400), (-60, 1400)], (186, 172, 152))
    cv.paste(lay)
    lay = cv.layer((-60, 1200, 1140, 1330))
    lay.rr((-60, 1230, 1140, 1330), 0, (206, 186, 148))
    cv.paste(lay)
    # water under the bridge
    lay = cv.layer((-60, 1300, 1140, 1500))
    lay.rr((-60, 1300, 1140, 1500), 0, (120, 152, 168))
    rnd = random.Random(4)
    for i in range(20):
        y = 1312 + i * 9
        x = rnd.uniform(-40, 900)
        lay.capsule((x, y), (x + rnd.uniform(70, 200), y), 2.6, (158, 180, 188))
    cv.paste(lay)
    # near bank
    lay = cv.layer((-60, 1470, 1140, 1960))
    lay.rr((-60, 1470, 1140, 1960), 0, (208, 176, 130))
    cv.paste(lay)
    # ---- bridge: posts, raised deck, rope rails
    lay = cv.layer((-80, 1180, 1160, 1560))
    for px in (60, 340, 620, 900, 1120):
        top = 1352 - px * 0.02
        lay.capsule((px, top), (px, 1500), 20, (126, 88, 56))
        lay.ell((px - 12, 1490, px + 12, 1512), (104, 72, 46))
    deck_top = 1352
    lay.poly([(-80, deck_top), (1160, deck_top - 26), (1160, deck_top + 12), (-80, deck_top + 38)],
             (150, 104, 64))
    for k in range(16):
        x = -70 + k * 78
        lay.capsule((x, deck_top + 2 - k * 1.6), (x + 6, deck_top + 40 - k * 1.6), 4, (112, 76, 48))
    # rails
    for px in (40, 300, 560, 820, 1080):
        lay.capsule((px, deck_top - 6), (px, deck_top - 120), 9, (120, 84, 54))
    lay.capsule((-80, deck_top - 116), (1160, deck_top - 142), 7, (198, 172, 122))
    lay.capsule((-80, deck_top - 64), (1160, deck_top - 90), 5, (188, 162, 114))
    cv.paste(lay)
    rig.grass_clusters(cv, (-40, 1560, 1120, BAND_Y + 8), n=24, h=(32, 96), seed=17)
    return cv.img


DECOR = dict(streambank=streambank, bridgework=bridgework, crossing=crossing)

MORNING = dict(z=(1.0, 1.16), pan=(0.05, -0.02), y=0.10)
PUSH = dict(z=(1.06, 1.22), pan=(-0.04, 0.02), y=0.10)
WIDE = dict(z=(1.12, 1.0), pan=(0.02, 0.0), y=0.10)
TILT = dict(z=(1.0, 1.1), pan=(0.09, -0.05), y=0.12)


def _two(a, b):
    return [a, b]


SCENES = {
    1: dict(decor="streambank", cam=WIDE, actors=[_actor(SALIM, 470, seed=0.3)]),
    2: dict(decor="streambank", cam=MORNING, actors=[_actor(SALIM, 430, seed=0.7),
                                                     _actor(HODA, 660, flip=True, seed=1.4)]),
    3: dict(decor="streambank", cam=TILT, actors=[_actor(SALIM, 380, seed=0.2, arm_l=48, arm_r=54)]),
    4: dict(decor="streambank", cam=PUSH, actors=[_actor(SALIM, 400, seed=0.9, arm_r=54),
                                                  _actor(HODA, 640, flip=True, seed=1.1),
                                                  _actor(FARM, 850, flip=True, seed=2.0, mute=True)]),
    5: dict(decor="streambank", cam=MORNING, actors=[_actor(SALIM, 460, seed=1.6, arm_l=30, arm_r=44)]),
    6: dict(decor="streambank", cam=PUSH, actors=[_actor(HODA, 520, flip=True, seed=2.2, arm_l=46, arm_r=30)]),
    7: dict(decor="bridgework", cam=WIDE, actors=[_actor(CARP, 470, seed=0.5, arm_l=34, arm_r=56),
                                                  _actor(SALIM, 720, flip=True, seed=1.2, mute=True)]),
    8: dict(decor="bridgework", cam=TILT, actors=[_actor(SALIM, 380, seed=0.8, arm_l=30, arm_r=48),
                                                  _actor(HODA, 620, flip=True, seed=1.7, mute=True)]),
    9: dict(decor="bridgework", cam=MORNING, actors=[_actor(FARM, 470, seed=1.9, arm_l=40, arm_r=52)]),
    10: dict(decor="bridgework", cam=PUSH, actors=[_actor(UMM, 480, seed=2.4, arm_l=36, arm_r=48)]),
    11: dict(decor="bridgework", cam=MORNING, actors=[_actor(CARP, 450, seed=0.4, arm_l=52, arm_r=44)]),
    12: dict(decor="bridgework", cam=TILT, actors=[_actor(SALIM, 320, seed=0.6), _actor(HODA, 520, flip=True, seed=1.3),
                                                   _actor(CARP, 720, flip=True, seed=2.1)]),
    13: dict(decor="bridgework", cam=PUSH, actors=[_actor(SALIM, 460, seed=1.1, arm_l=26, arm_r=40)]),
    14: dict(decor="bridgework", cam=MORNING, actors=[_actor(SALIM, 380, seed=0.9), _actor(HODA, 620, flip=True, seed=1.6)]),
    15: dict(decor="bridgework", cam=TILT, actors=[_actor(CARP, 470, seed=2.3, arm_l=58, arm_r=36)]),
    16: dict(decor="bridgework", cam=WIDE, actors=[_actor(SALIM, 400, seed=1.5), _actor(HODA, 640, flip=True, seed=0.7)]),
    17: dict(decor="crossing", cam=WIDE, actors=[_actor(SALIM, 380, y=1352, seed=0.5, arm_l=56, arm_r=60),
                                                 _actor(HODA, 640, y=1352, flip=True, seed=1.8, arm_l=54, arm_r=58)]),
    18: dict(decor="crossing", cam=PUSH, actors=[_actor(UMM, 470, y=1352, seed=2.6, arm_l=30, arm_r=42)]),
    19: dict(decor="crossing", cam=MORNING, actors=[_actor(SALIM, 330, y=1352, seed=0.8), _actor(HODA, 520, y=1352, flip=True, seed=1.4),
                                                    _actor(FARM, 720, y=1352, flip=True, seed=2.2)]),
    20: dict(decor="crossing", cam=TILT, actors=[_actor(SALIM, 500, y=1352, seed=1.9, arm_l=18, arm_r=24)]),
    21: dict(decor="crossing", cam=PUSH, actors=[_actor(SALIM, 400, y=1352, seed=0.6, arm_l=40, arm_r=44),
                                                 _actor(CARP, 660, y=1352, flip=True, seed=1.2, mute=True)]),
    22: dict(decor="crossing", cam=MORNING, actors=[_actor(CARP, 460, y=1352, seed=2.0, arm_l=48, arm_r=52)]),
    23: dict(decor="crossing", cam=WIDE, actors=[_actor(SALIM, 440, y=1352, seed=1.0, arm_l=34, arm_r=50)]),
    24: dict(decor="crossing", cam=PUSH, actors=[_actor(CARP, 480, y=1352, seed=0.9, arm_l=28, arm_r=38)]),
    25: dict(decor="crossing", cam=TILT, actors=[_actor(SALIM, 320, y=1352, seed=1.3), _actor(HODA, 520, y=1352, flip=True, seed=2.1),
                                                 _actor(FARM, 720, y=1352, flip=True, seed=0.5)]),
    26: dict(decor="streambank", cam=WIDE, actors=[_actor(SALIM, 400, seed=0.7), _actor(HODA, 640, flip=True, seed=1.5)]),
    27: dict(decor="crossing", cam=PUSH, actors=[_actor(SALIM, 470, y=1352, seed=1.8, arm_l=46, arm_r=52)]),
}


# ---------------------------------------------------------------- cards
def title_card():
    """Title background: dawn sky, far hills, empty foreground (text comes from ASS)."""
    cv = Canvas(R=2.0, seed=51)
    _sky(cv, [(0.0, hx("#C9DCE6")), (0.3, hx("#E3E9D8")), (0.55, hx("#F7EBC8")),
              (0.75, hx("#F3DDB4")), (1.0, hx("#DCC49C"))])
    _sun(cv, 780, 520, 104, (250, 206, 146))
    _birds(cv, (120, 380, 700, 560), n=5, seed=12)
    lay = cv.layer((-60, 1080, 1140, 1420))
    lay.poly([(-60, 1330), (200, 1160), (420, 1300), (660, 1130), (900, 1290),
              (1140, 1180), (1140, 1420), (-60, 1420)], (182, 192, 178))
    cv.paste(lay)
    lay = cv.layer((-60, 1330, 1140, 1630))
    lay.rr((-60, 1380, 1140, 1630), 0, (208, 184, 142))
    cv.paste(lay)
    rig.grass_clusters(cv, (-40, 1520, 1120, 1620), n=20, h=(28, 84), seed=23)
    return cv.img


def moral_card():
    """Moral background: dusk, low and dark enough for the caption band check."""
    cv = Canvas(R=2.0, seed=61)
    _sky(cv, [(0.0, hx("#7C8CA6")), (0.3, hx("#A8AEC0")), (0.55, hx("#CBBFB0")),
              (0.75, hx("#D8C6A8")), (1.0, hx("#BFAE94"))])
    _sun(cv, 300, 560, 80, (236, 190, 150))
    lay = cv.layer((-60, 1060, 1140, 1420))
    lay.poly([(-60, 1320), (180, 1150), (400, 1290), (620, 1120), (860, 1280),
              (1140, 1170), (1140, 1420), (-60, 1420)], (150, 156, 148))
    cv.paste(lay)
    lay = cv.layer((-60, 1330, 1140, 1640))
    lay.rr((-60, 1380, 1140, 1640), 0, (176, 156, 124))
    cv.paste(lay)
    rig.grass_clusters(cv, (-40, 1520, 1120, 1620), n=18, h=(26, 76), seed=31,
                       colours=[(92, 84, 62), (108, 96, 70), (84, 88, 62)])
    return cv.img


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep23/images")
    out.mkdir(parents=True, exist_ok=True)
    if "--cards" in sys.argv:
        title_card().convert("RGB").save(out / "title.png")
        moral_card().convert("RGB").save(out / "moral.png")
        print("cards written to", out)
