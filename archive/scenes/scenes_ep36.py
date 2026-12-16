#!/usr/bin/env python3
"""scenes_ep36.py - «المِفتاحُ الصَّغير» - a warm old neighbourhood in the morning.

Look: a clean morning sky, mud-brick housefronts, palms; a stone well in the street,
a bakery with an awning and flatbreads, a carpenter's bench with planks and a saw, the
mosque wall with one small room door and its small brass lock, and that room inside
with the land papers on a low desk. Sunset closes the story.
"""
import math
import random

import rig
from paperart import Canvas, hx

from scenes_ep24 import (GROUND, BAND_Y, WALL_TOP, _actor, _sun, _birds, _hills,
                         _wall, _crowd, _stones, _seedling)
from scenes_ep25 import _housefront, _palms, room
from scenes_ep27 import yard_a

SAIF = dict(kind="boy", s=1.28, fig=dict(dress=hx("#EFE8D4"), vest=hx("#5C7E86")))
HUMMAM = dict(kind="boy", s=1.26, fig=dict(dress=hx("#DCD6C0"), vest=hx("#8A5A4A")))
ELDER = dict(kind="granny", s=1.34, fig=dict(dress=hx("#CFC8B2")))
BAKER = dict(kind="granny", s=1.34, fig=dict(dress=hx("#E0D2B6")))
CARP = dict(kind="granny", s=1.33, fig=dict(dress=hx("#B7AC94")))
OLDW = dict(kind="granny", s=1.30, fig=dict(dress=hx("#B9C6BE")))

CLOUD_MID = (168, 174, 180)
CLOUD_LIGHT = (214, 218, 222)
BRASS = (198, 158, 74)
BRASS_D = (150, 114, 48)
WOOD = (140, 108, 72)
WOOD_D = (104, 78, 50)


def _clouds(cv, seed=2301, n=3, y=(110, 330)):
    rnd = random.Random(seed)
    lay = cv.layer((-60, 40, 1140, 700))
    for i in range(n):
        cx = rnd.uniform(-40, 1080)
        cy = rnd.uniform(y[0], y[1])
        w = rnd.uniform(150, 250)
        for k in range(5):
            r = w * rnd.uniform(0.32, 0.56)
            dx = rnd.uniform(-w * 0.45, w * 0.45)
            dy = rnd.uniform(-r * 0.20, r * 0.20)
            lay.ell((cx + dx - r, cy + dy - r * 0.58, cx + dx + r, cy + dy + r * 0.58),
                    CLOUD_MID if k % 2 else (196, 202, 208))
        lay.ell((cx - w * 0.30, cy - w * 0.34, cx + w * 0.24, cy - w * 0.02), CLOUD_LIGHT)
        lay.ell((cx - w * 0.10, cy - w * 0.46, cx + w * 0.40, cy - w * 0.16), CLOUD_LIGHT)
    cv.paste(lay)


def _sky(cv, kind="morning"):
    if kind == "sunset":
        cv.fill_grad([(0.0, hx("#5E6A86")), (0.26, hx("#9C8C90")), (0.52, hx("#D9A882")),
                      (0.76, hx("#EFC79A")), (1.0, hx("#D9AE80"))])
        _sun(cv, 780, 470, 88, (250, 214, 168))
    elif kind == "warm":
        cv.fill_grad([(0.0, hx("#9CC0DA")), (0.30, hx("#D3DEDA")), (0.58, hx("#F2E8CA")),
                      (0.82, hx("#ECD3A8")), (1.0, hx("#D2B78E"))])
        _sun(cv, 720, 380, 82, (252, 234, 190))
    else:
        cv.fill_grad([(0.0, hx("#8FB6D6")), (0.32, hx("#C6D8DC")), (0.60, hx("#EEE7CB")),
                      (0.84, hx("#E9D2AC")), (1.0, hx("#D0B58C"))])
        _sun(cv, 740, 360, 78, (252, 232, 186))


def _ground(cv):
    lay = cv.layer((-60, GROUND - 30, 1140, BAND_Y + 40))
    lay.rr((-60, GROUND - 30, 1140, BAND_Y + 40), 0, (210, 184, 146))
    lay.rr((-60, GROUND - 30, 1140, GROUND + 20), 0, (188, 162, 126))
    cv.paste(lay)


def _base(kind="morning", seed=2301, houses=True):
    cv = Canvas(R=2.0, seed=seed)
    _sky(cv, kind)
    _clouds(cv, seed + 3, 2 if kind != "sunset" else 3)
    _hills(cv, (178, 188, 172), y=1015, h=160, seed=seed + 5)
    if houses:
        _housefront(cv, -60, 470, 1010, col=(212, 182, 144), door=200)
        _housefront(cv, 600, 1140, 1010, col=(204, 176, 140), roof=(150, 104, 72), door=800, win=2)
    _palms(cv, (60, 1030), GROUND - 6, h=600, seed=seed + 7)
    _ground(cv)
    rig.grass_clusters(cv, (-40, GROUND + 30, 1120, BAND_Y + 8), n=12, h=(32, 88), seed=seed + 11)
    return cv


def _lock(cv, x, y, s=1.0):
    """A small brass padlock hanging on a door: body, shackle, keyhole."""
    lay = cv.layer((x - 60 * s, y - 90 * s, x + 60 * s, y + 60 * s))
    lay.capsule((x - 20 * s, y - 52 * s), (x - 20 * s, y - 20 * s), 7 * s, (150, 150, 150))
    lay.capsule((x + 20 * s, y - 52 * s), (x + 20 * s, y - 20 * s), 7 * s, (150, 150, 150))
    lay.capsule((x - 20 * s, y - 56 * s), (x + 20 * s, y - 56 * s), 7 * s, (150, 150, 150))
    lay.rr((x - 26 * s, y - 24 * s, x + 26 * s, y + 30 * s), 6 * s, BRASS)
    lay.rr((x - 20 * s, y - 18 * s, x + 20 * s, y + 6 * s), 4 * s, BRASS_D)
    lay.ell((x - 5 * s, y + 2 * s, x + 5 * s, y + 14 * s), (86, 64, 30))
    cv.paste(lay)


def _papers(cv, x, y, n=5, s=1.0, seed=41):
    """A stack of land papers: pale sheets with ruled lines, slightly fanned."""
    rnd = random.Random(seed)
    lay = cv.layer((x - 220 * s, y - 160 * s, x + 220 * s, y + 90 * s))
    lay.ell((x - 170 * s, y + 6 * s, x + 170 * s, y + 56 * s), (150, 128, 100))
    for i in range(n):
        dx = rnd.uniform(-26, 26) * s
        dy = rnd.uniform(-16, 6) * s
        lay.rr((x - 150 * s + dx, y - 96 * s + dy, x + 150 * s + dx, y - 8 * s + dy), 4 * s,
               (242, 236, 218))
        for k in range(3):
            yy = y - 84 * s + dy + k * 24 * s
            lay.rr((x - 128 * s + dx, yy, x + 96 * s + dx, yy + 4 * s), 2 * s, (168, 160, 144))
    lay.rr((x - 150 * s, y - 96 * s, x + 150 * s, y - 8 * s), 4 * s, (248, 243, 228))
    for k in range(3):
        yy = y - 84 * s + k * 24 * s
        lay.rr((x - 128 * s, yy, x + 96 * s, yy + 4 * s), 2 * s, (172, 164, 148))
    cv.paste(lay)


def street_morning():
    return _base("morning", 2311).img


def street_well():
    cv = _base("morning", 2321)
    lay = cv.layer((280, GROUND - 470, 800, GROUND + 170))
    lay.ell((300, GROUND + 50, 780, GROUND + 156), (152, 132, 104))          # shadow
    lay.rr((330, GROUND - 210, 730, GROUND + 86), 26, (182, 174, 158))       # stone drum
    lay.rr((342, GROUND - 232, 718, GROUND - 190), 18, (200, 192, 174))      # rim
    lay.ell((366, GROUND - 244, 694, GROUND - 186), (92, 84, 74))            # dark opening
    for k in range(4):                                                        # stone courses
        yy = GROUND - 176 + k * 66
        lay.rr((342, yy, 718, yy + 5), 2, (168, 160, 144))
    for k in range(3):                                                        # vertical joints
        x = 420 + k * 96
        lay.rr((x, GROUND - 176, x + 4, GROUND + 70), 2, (170, 162, 146))
    lay.rr((344, GROUND - 452, 372, GROUND - 208), 8, WOOD)                  # left post
    lay.rr((688, GROUND - 452, 716, GROUND - 208), 8, WOOD)                  # right post
    lay.rr((330, GROUND - 486, 730, GROUND - 448), 8, WOOD_D)                # crossbar
    lay.rr((356, GROUND - 470, 372, GROUND - 300), 6, WOOD_D)                # brace
    lay.rr((688, GROUND - 470, 704, GROUND - 300), 6, WOOD_D)
    lay.capsule((530, GROUND - 448), (530, GROUND - 396), 3.4, (208, 196, 166))  # rope
    lay.rr((498, GROUND - 402, 562, GROUND - 332), 10, (150, 120, 84))       # bucket
    lay.ell((502, GROUND - 410, 558, GROUND - 382), (118, 94, 64))
    lay.rr((498, GROUND - 366, 562, GROUND - 360), 3, (120, 96, 66))         # hoop
    cv.paste(lay)
    return cv.img


def bakery():
    cv = _base("morning", 2331)
    lay = cv.layer((500, GROUND - 660, 1140, GROUND + 150))
    lay.rr((520, GROUND - 600, 1130, GROUND + 40), 10, (208, 178, 138))      # shop wall
    lay.rr((504, GROUND - 648, 1140, GROUND - 596), 8, (150, 104, 72))       # roof band
    lay.rr((600, GROUND - 580, 900, GROUND - 470), 8, (122, 100, 78))        # window
    for k in range(5):                                                        # awning stripes
        x = 512 + k * 124
        lay.rr((x, GROUND - 596, x + 62, GROUND - 486), 4,
               (198, 98, 80) if k % 2 == 0 else (240, 232, 216))
    lay.rr((504, GROUND - 494, 1140, GROUND - 478), 4, (170, 134, 98))       # awning edge
    lay.rr((560, GROUND - 262, 1090, GROUND - 218), 8, WOOD)                 # counter top
    lay.rr((578, GROUND - 218, 602, GROUND + 10), 5, WOOD_D)                 # counter legs
    lay.rr((1048, GROUND - 218, 1072, GROUND + 10), 5, WOOD_D)
    lay.ell((566, GROUND - 206, 1084, GROUND + 14), (154, 132, 104))         # contact shadow
    for k in range(4):                                                        # flatbreads on the counter
        bx = 660 + k * 100
        lay.ell((bx - 38, GROUND - 302, bx + 38, GROUND - 248), (210, 166, 104))
        lay.ell((bx - 26, GROUND - 296, bx + 24, GROUND - 262), (234, 198, 140))
        for d in range(3):
            lay.capsule((bx - 18 + d * 14, GROUND - 288), (bx - 6 + d * 14, GROUND - 272), 2, (186, 146, 92))
    cv.paste(lay)
    return cv.img


def carpenter():
    cv = _base("morning", 2341)
    lay = cv.layer((60, GROUND - 560, 620, GROUND + 150))
    lay.rr((80, GROUND - 400, 600, GROUND + 40), 10, (198, 168, 130))        # workshop wall
    lay.rr((60, GROUND - 452, 620, GROUND - 396), 6, (150, 104, 72))         # roof edge
    lay.rr((140, GROUND - 396, 380, GROUND - 220), 6, (118, 96, 72))         # doorway
    lay.rr((140, GROUND - 396, 380, GROUND - 372), 4, (92, 74, 54))
    lay.rr((110, GROUND - 210, 560, GROUND - 160), 8, WOOD)                  # bench top
    lay.rr((130, GROUND - 160, 152, GROUND + 30), 4, WOOD_D)
    lay.rr((516, GROUND - 160, 538, GROUND + 30), 4, WOOD_D)
    for k in range(3):                                                        # planks on the bench
        yy = GROUND - 190 - k * 16
        lay.rr((160, yy, 500, yy + 12), 3, (176, 142, 96))
    lay.rr((200, GROUND - 236, 340, GROUND - 214), 5, (150, 150, 150))       # saw blade
    lay.rr((330, GROUND - 250, 372, GROUND - 214), 6, (96, 66, 40))          # saw handle
    for k in range(6):
        rnd = random.Random(2400 + k)
        x = rnd.uniform(180, 520)
        y = rnd.uniform(GROUND - 150, GROUND - 20)
        lay.capsule((x, y), (x + 18, y + 6), 2.4, (198, 168, 120))           # shavings
    lay.ell((146, GROUND - 128, 528, GROUND - 20), (152, 130, 102))
    cv.paste(lay)
    # two flat planks leaning on the wall, each with its own shadow
    lay2 = cv.layer((560, GROUND - 520, 760, GROUND + 40))
    for k, dx in enumerate((0, 46)):
        pts = [(596 + dx, GROUND - 470), (628 + dx, GROUND - 470),
               (662 + dx, GROUND - 8), (630 + dx, GROUND - 8)]
        lay2.poly([(x + 8, y + 8) for x, y in pts], (150, 128, 100))
        lay2.poly(pts, (182, 148, 100) if k == 0 else (168, 134, 90))
    lay2.ell((586, GROUND - 26, 726, GROUND + 14), (150, 128, 100))
    cv.paste(lay2)
    return cv.img


def mosque_door():
    """The mosque wall: a big arched door, and beside it the small room door with the
    small brass lock that the story turns on."""
    cv = _base("morning", 2351, houses=False)
    lay = cv.layer((-60, GROUND - 700, 1140, GROUND + 60))
    lay.rr((-60, GROUND - 660, 1140, GROUND + 40), 0, (206, 180, 142))       # mosque wall
    for k in range(8):                                                        # courses
        yy = GROUND - 620 + k * 74
        lay.rr((-60, yy, 1140, yy + 4), 2, (190, 164, 128))
    lay.rr((-60, GROUND - 716, 1140, GROUND - 650), 8, (150, 104, 72))       # roof band
    # the big arched door
    lay.rr((150, GROUND - 500, 470, GROUND + 20), 10, (120, 88, 58))
    lay.ell((150, GROUND - 640, 470, GROUND - 380), (120, 88, 58))
    lay.ell((176, GROUND - 620, 444, GROUND - 396), (150, 110, 72))
    lay.rr((176, GROUND - 500, 444, GROUND + 20), 0, (150, 110, 72))
    lay.rr((306, GROUND - 620, 314, GROUND + 20), 3, (110, 80, 52))
    for k in range(3):
        yy = GROUND - 460 + k * 140
        lay.rr((176, yy, 444, yy + 5), 2, (132, 96, 62))
    # the small room door with its small lock
    lay.rr((660, GROUND - 380, 860, GROUND + 20), 6, (128, 96, 64))
    lay.rr((676, GROUND - 364, 844, GROUND + 20), 4, (156, 116, 78))
    lay.rr((676, GROUND - 364, 844, GROUND - 348), 3, (118, 88, 58))
    lay.ell((700, GROUND - 140, 820, GROUND - 60), (140, 104, 70))
    cv.paste(lay)
    _lock(cv, 812, GROUND - 200, s=1.0)
    return cv.img


def mosque_room():
    """Inside the small room: plaster walls, the door with its small lock, a low desk
    with the land papers, a rug, a lamp and a window with morning light."""
    cv = Canvas(R=2.0, seed=2361)
    cv.fill_grad([(0.0, hx("#C9BFA6")), (0.45, hx("#DED2B4")), (1.0, hx("#C4B294"))])
    lay = cv.layer((-60, -60, 1140, BAND_Y + 40))
    lay.rr((-60, -60, 1140, GROUND - 120), 0, (216, 202, 176))               # wall
    lay.rr((-60, GROUND - 132, 1140, GROUND + 40), 0, (170, 138, 100))       # floor
    lay.rr((-60, GROUND - 148, 1140, GROUND - 124), 6, (128, 100, 72))       # skirting
    lay.rr((-60, -60, 1140, 96), 0, (198, 182, 156))                         # ceiling edge
    cv.paste(lay)
    # the door on the left, ajar, with the small lock
    lay2 = cv.layer((40, GROUND - 620, 420, GROUND + 40))
    lay2.rr((60, GROUND - 600, 400, GROUND + 20), 8, (128, 96, 64))
    lay2.rr((78, GROUND - 584, 382, GROUND + 20), 6, (162, 122, 82))
    for k in range(4):
        yy = GROUND - 540 + k * 132
        lay2.rr((78, yy, 382, yy + 5), 2, (140, 104, 70))
    lay2.ell((120, GROUND - 300, 340, GROUND - 120), (140, 104, 70))
    cv.paste(lay2)
    _lock(cv, 356, GROUND - 300, s=1.15)
    # window with morning light
    lay3 = cv.layer((700, 200, 1000, 660))
    lay3.rr((686, 186, 1014, 674), 10, (150, 116, 78))
    lay3.rr((700, 200, 1000, 660), 8, (206, 224, 232))
    lay3.rr((700, 200, 1000, 280), 6, (226, 238, 240))
    lay3.rr((844, 200, 860, 660), 4, (150, 116, 78))
    lay3.rr((700, 420, 1000, 434), 4, (150, 116, 78))
    cv.paste(lay3)
    # rug
    lay4 = cv.layer((240, GROUND - 130, 900, GROUND + 60))
    lay4.ell((260, GROUND - 116, 880, GROUND + 40), (176, 122, 96))
    lay4.ell((300, GROUND - 96, 840, GROUND + 20), (196, 148, 112))
    lay4.ell((360, GROUND - 78, 780, GROUND + 6), (168, 116, 92))
    cv.paste(lay4)
    # the low desk with the land papers
    lay5 = cv.layer((380, GROUND - 220, 820, GROUND + 40))
    lay5.ell((400, GROUND - 40, 800, GROUND + 30), (140, 116, 88))
    lay5.rr((420, GROUND - 150, 780, GROUND - 120), 8, WOOD)
    lay5.rr((440, GROUND - 120, 462, GROUND + 10), 4, WOOD_D)
    lay5.rr((738, GROUND - 120, 760, GROUND + 10), 4, WOOD_D)
    cv.paste(lay5)
    _papers(cv, 600, GROUND - 168, n=5, s=0.72)
    # lamp hanging from the ceiling
    lay6 = cv.layer((480, 90, 680, 380))
    lay6.capsule((578, 90), (578, 240), 2.4, (110, 92, 70))
    lay6.rr((540, 240, 616, 268), 6, (120, 100, 76))
    lay6.ell((536, 250, 620, 320), (250, 226, 168))
    lay6.ell((552, 262, 604, 306), (255, 244, 206))
    cv.paste(lay6)
    return cv.img


def street_sunset():
    return _base("sunset", 2371).img


DECOR = dict(street_morning=street_morning, street_well=street_well, bakery=bakery,
             carpenter=carpenter, mosque_door=mosque_door, mosque_room=mosque_room,
             street_sunset=street_sunset, room=room)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="street_morning", cam=A, actors=[]),
    2: dict(decor="street_morning", cam=B, actors=[_actor(SAIF, 620, seed=1.1, arm_l=56, arm_r=62)]),
    3: dict(decor="street_well", cam=C, actors=[_actor(SAIF, 600, seed=1.4, arm_l=52, arm_r=60)]),
    4: dict(decor="street_well", cam=D, actors=[_actor(SAIF, 640, seed=1.8, arm_l=48, arm_r=76)]),
    5: dict(decor="street_well", cam=E, actors=[_actor(SAIF, 560, seed=2.0, arm_l=54, arm_r=58),
                                                _actor(HUMMAM, 800, flip=True, seed=1.3, arm_l=58, arm_r=52)]),
    6: dict(decor="street_well", cam=F, actors=[_actor(SAIF, 560, seed=1.6, arm_l=58, arm_r=54),
                                                _actor(HUMMAM, 800, flip=True, seed=2.1, arm_l=60, arm_r=48)]),
    7: dict(decor="street_morning", cam=A, actors=[_actor(SAIF, 600, seed=1.2, arm_l=58, arm_r=56),
                                                   _actor(HUMMAM, 840, flip=True, seed=1.9, arm_l=56, arm_r=58)]),
    8: dict(decor="bakery", cam=B, actors=[_actor(BAKER, 700, seed=1.0, arm_l=62, arm_r=44),
                                           _actor(SAIF, 420, seed=1.7, arm_l=56, arm_r=58)]),
    9: dict(decor="carpenter", cam=C, actors=[_actor(CARP, 400, seed=1.5, arm_l=64, arm_r=42),
                                              _actor(SAIF, 780, flip=True, seed=2.2, arm_l=56, arm_r=58)]),
    10: dict(decor="street_morning", cam=D, actors=[_actor(OLDW, 660, seed=1.4, arm_l=58, arm_r=54),
                                                    _actor(SAIF, 400, seed=0.9, arm_l=54, arm_r=58)]),
    11: dict(decor="mosque_door", cam=E, actors=[]),
    12: dict(decor="mosque_door", cam=F, actors=[_actor(ELDER, 520, seed=1.6, arm_l=70, arm_r=44)]),
    13: dict(decor="mosque_door", cam=A, actors=[_actor(ELDER, 520, seed=2.0, arm_l=52, arm_r=56),
                                                 _actor(SAIF, 760, flip=True, seed=1.1, arm_l=56, arm_r=58)]),
    14: dict(decor="mosque_door", cam=B, actors=[_actor(ELDER, 540, seed=1.3, arm_l=58, arm_r=52),
                                                 _actor(SAIF, 780, flip=True, seed=1.8, arm_l=54, arm_r=60)]),
    15: dict(decor="mosque_door", cam=C, actors=[_actor(ELDER, 540, seed=1.9, arm_l=64, arm_r=46)]),
    16: dict(decor="mosque_door", cam=D, actors=[_actor(SAIF, 560, seed=2.3, arm_l=44, arm_r=84),
                                                 _actor(ELDER, 800, flip=True, seed=1.2, arm_l=76, arm_r=40)]),
    17: dict(decor="mosque_door", cam=E, actors=[_actor(ELDER, 600, seed=1.0, arm_l=88, arm_r=88)]),
    18: dict(decor="mosque_room", cam=F, actors=[_actor(SAIF, 560, seed=1.5, arm_l=56, arm_r=58),
                                                 _actor(ELDER, 820, flip=True, seed=2.0, arm_l=54, arm_r=56)]),
    19: dict(decor="mosque_room", cam=A, actors=[_actor(ELDER, 460, seed=1.7, arm_l=72, arm_r=48)]),
    20: dict(decor="mosque_room", cam=B, actors=[_actor(SAIF, 560, seed=1.2, arm_l=56, arm_r=58),
                                                 _actor(ELDER, 820, flip=True, seed=1.6, arm_l=56, arm_r=54)]),
    21: dict(decor="mosque_room", cam=C, actors=[]),
    22: dict(decor="mosque_room", cam=D, actors=[_actor(ELDER, 700, seed=2.2, arm_l=74, arm_r=46),
                                                 _actor(SAIF, 460, seed=1.1, arm_l=54, arm_r=58)]),
    23: dict(decor="mosque_room", cam=E, actors=[_actor(SAIF, 560, seed=1.9, arm_l=56, arm_r=58),
                                                 _actor(HUMMAM, 820, flip=True, seed=1.4, arm_l=58, arm_r=52)]),
    24: dict(decor="mosque_room", cam=F, actors=[_actor(ELDER, 640, seed=1.3, arm_l=80, arm_r=44),
                                                 _actor(SAIF, 420, seed=2.0, arm_l=56, arm_r=60)]),
    25: dict(decor="mosque_room", cam=A, actors=[_actor(SAIF, 600, seed=1.6, arm_l=58, arm_r=54)]),
    26: dict(decor="street_sunset", cam=B, actors=[]),
    27: dict(decor="street_sunset", cam=C, actors=[_actor(SAIF, 640, seed=1.4, arm_l=56, arm_r=58),
                                                   _actor(HUMMAM, 840, flip=True, seed=1.9, arm_l=58, arm_r=54)]),
}


def title_card():
    return street_morning()


def moral_card():
    return street_sunset()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep36/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
