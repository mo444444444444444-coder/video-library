#!/usr/bin/env python3
"""scenes_ep21.py - «شَجَرَةُ اللَّيمون» (حكايات القرية ٢١) - 29 plates."""
import math
import random

import episode_kit as EK
import figures as F
import props as P
import scene_kit as K
import scenes_ep03 as E3
from paperart import Canvas, hx, mix, shade

LEAF = hx("#5C8C57")
LEAF_L = hx("#74A266")
LEMON = hx("#E8C24A")
SOIL = hx("#CDB183")


def lemon_tree(cv, x, y, h=520, r=170, seed=5, lemons=9):
    lay = cv.layer((x - r * 1.6, y - h - r, x + r * 1.6, y + 40))
    lay.poly([(x - 26, y), (x + 26, y), (x + 16, y - h * 0.62), (x - 16, y - h * 0.62)], hx("#6E5136"))
    lay.poly([(x - 4, y - h * 0.55), (x + 18, y - h * 0.6), (x + 120, y - h * 0.85), (x + 96, y - h * 0.95)], hx("#6E5136"))
    lay.poly([(x + 2, y - h * 0.72), (x - 16, y - h * 0.76), (x - 110, y - h * 0.95), (x - 88, y - h * 1.02)], hx("#6E5136"))
    for (cx_, cy_, cr) in [(x - r * 0.5, y - h * 0.95, r * 0.62), (x + r * 0.5, y - h * 0.98, r * 0.66),
                           (x, y - h * 1.18, r * 0.7), (x - r * 0.2, y - h * 0.85, r * 0.5)]:
        lay.ell((cx_ - cr, cy_ - cr * 0.78, cx_ + cr, cy_ + cr * 0.78), LEAF)
    for (cx_, cy_, cr) in [(x - r * 0.35, y - h * 1.1, r * 0.42), (x + r * 0.3, y - h * 0.92, r * 0.4)]:
        lay.ell((cx_ - cr, cy_ - cr * 0.75, cx_ + cr, cy_ + cr * 0.75), LEAF_L)
    rnd = random.Random(seed)
    for i in range(lemons):
        lx = x + rnd.uniform(-r * 0.9, r * 0.9)
        ly = y - h * rnd.uniform(0.72, 1.15)
        lay.ell((lx - 15, ly - 15, lx + 15, ly + 15), LEMON)
        lay.ell((lx - 9, ly - 11, lx + 1, ly - 1), hx("#F2DC96"))
    lay.wobble(amp=1.5, seed=seed)
    cv.paste(lay, shadow=dict(dx=8, dy=12, blur=18, alpha=60))


def orchard(cv, sun_x=800, sun_y=400, sun_r=88, seed=3):
    cv.fill_grad([(0.0, hx("#CFE2CF")), (0.34, hx("#E1EDD2")), (0.66, hx("#F3EAC8")), (1.0, hx("#E3D2AC"))])
    P.sun(cv, sun_x, sun_y, sun_r, (250, 216, 150), glow=0.85)
    lay = cv.layer((-30, 900, 1120, 1180))
    lay.poly([(-30, 1150), (200, 980), (480, 1120), (760, 960), (1120, 1100), (1120, 1180), (-30, 1180)],
             hx("#9DB292") + (165,))
    lay.wobble(amp=1.5, seed=41)
    cv.paste(lay)
    EK.fog(cv, y=1000, h=280, alpha=44, seed=11)
    P.hills(cv, (-30, 1080, 1120, 1180), hx("#A9BE8E"), amp=18, seed=4)
    P.ground(cv, 1240, hx("#C2CE92"), amp=11, seed=5)
    P.ground(cv, 1400, SOIL, amp=9, seed=6)
    lemon_tree(cv, 250, 1420, h=430, r=140, seed=13, lemons=7)
    lemon_tree(cv, 880, 1430, h=450, r=150, seed=17, lemons=8)
    P.basket(cv, 560, 1650, 130, 92, hx("#B8844E"), hx("#E2B46C"))
    for (gx, gs) in [(430, 0.8), (700, 0.7), (990, 0.85)]:
        E3.grass(cv, gx, 1660, gs, seed=int(gx) % 89)
    EK.foreground(cv, "branch", seed=53, colour=(46, 56, 40), alpha=105)
    return dict(ground=1650)


def shedpath(cv, sun_x=830, sun_y=430, sun_r=86, seed=7):
    cv.fill_grad([(0.0, hx("#F4D8C4")), (0.34, hx("#F9E4CC")), (0.66, hx("#F8EDD8")), (1.0, hx("#E9D4B2"))])
    P.sun(cv, sun_x, sun_y, sun_r, (250, 190, 132), glow=0.8)
    lay = cv.layer((-30, 930, 1120, 1180))
    lay.poly([(-30, 1160), (240, 1000), (540, 1130), (840, 990), (1120, 1120), (1120, 1180), (-30, 1180)],
             hx("#C0BFA0") + (160,))
    lay.wobble(amp=1.4, seed=55)
    cv.paste(lay)
    EK.fog(cv, y=1030, h=250, alpha=40, seed=13)
    P.house(cv, 120, 1210, 300, 250, hx("#E2C79C"), hx("#A87A52"), seed=8)
    lay = cv.layer((520, 880, 900, 1300))
    lay.rr((540, 940, 880, 1290), 10, hx("#C79A63"))
    lay.rr((566, 966, 854, 1290), 8, hx("#8E6238"))
    lay.rr((580, 980, 620, 1290), 6, hx("#A87B4E"))
    lay.rr((800, 980, 840, 1290), 6, hx("#A87B4E"))
    lay.capsule((660, 1000), (660, 1180), 6, hx("#9A7248"))
    lay.rr((620, 1170, 700, 1210), 8, hx("#B58B58"))
    lay.wobble(amp=1.3, seed=57)
    cv.paste(lay, shadow=dict(dx=8, dy=12, blur=16, alpha=65))
    P.ground(cv, 1260, hx("#CFC296"), amp=10, seed=9)
    lay = cv.layer((0, 1300, 1080, 1600))
    lay.poly([(360, 1600), (760, 1600), (600, 1330), (500, 1330)], hx("#C7A87C"))
    lay.wobble(amp=1.4, seed=59)
    cv.paste(lay)
    P.basket(cv, 240, 1650, 120, 86, hx("#B8844E"), hx("#E2B46C"))
    for (gx, gs) in [(880, 0.8), (990, 0.7)]:
        E3.grass(cv, gx, 1660, gs, seed=int(gx) % 83)
    EK.foreground(cv, "grass", seed=61, colour=(52, 46, 36), alpha=135)
    return dict(ground=1650)


def harvest(cv, sun_x=760, sun_y=470, sun_r=90, seed=15):
    cv.fill_grad([(0.0, hx("#CBDDE2")), (0.34, hx("#DCE8E0")), (0.66, hx("#EFE8CE")), (1.0, hx("#DFD0AC"))])
    P.sun(cv, sun_x, sun_y, sun_r, (250, 226, 178), glow=0.7)
    lay = cv.layer((-30, 920, 1120, 1180))
    lay.poly([(-30, 1160), (220, 990), (520, 1120), (820, 980), (1120, 1110), (1120, 1180), (-30, 1180)],
             hx("#A8B49A") + (165,))
    lay.wobble(amp=1.5, seed=63)
    cv.paste(lay)
    EK.fog(cv, y=1020, h=260, alpha=42, seed=17)
    P.house(cv, 700, 1230, 280, 240, hx("#E0BE94"), hx("#AE7C52"), seed=16)
    P.palm(cv, 150, 1290, 400, hx("#6E5136"), hx("#56875F"), seed=18)
    P.ground(cv, 1250, hx("#C9CE9C"), amp=11, seed=19)
    P.ground(cv, 1420, hx("#D2B78C"), amp=9, seed=20)
    for (bx, by) in [(300, 1560), (760, 1580)]:
        lay = cv.layer((bx - 130, by - 120, bx + 130, by + 20))
        lay.rr((bx - 120, by - 70, bx + 120, by), 8, hx("#A87B4E"))
        for k in range(6):
            lay.ell((bx - 100 + k * 36, by - 96, bx - 64 + k * 36, by - 60), LEMON)
        for k in range(5):
            lay.ell((bx - 82 + k * 36, by - 78, bx - 46 + k * 36, by - 42), LEMON)
        lay.wobble(amp=1.2, seed=bx % 71)
        cv.paste(lay, shadow=dict(dx=6, dy=10, blur=14, alpha=55))
    for (gx, gs) in [(560, 0.7), (990, 0.8)]:
        E3.grass(cv, gx, 1660, gs, seed=int(gx) % 79)
    EK.foreground(cv, "grass", seed=67, colour=(48, 52, 38), alpha=140)
    return dict(ground=1650)


EK.DECOR["orchard"] = orchard
EK.DECOR["shedpath"] = shedpath
EK.DECOR["harvest"] = harvest
OR = lambda **kw: ("orchard", dict(kw))
SP = lambda **kw: ("shedpath", dict(kw))
HV = lambda **kw: ("harvest", dict(kw))


def A(kind, x, y, s, preset="stand", **kw):
    d = EK.pose(preset)
    d.update(kw)
    return (kind, x, y, s, d)


def granny2(cv, x, y, s=1.6, **kw):
    EK.elder(cv, x, y, s=s, dress="#E6DCC6", hair=(180, 178, 172), skin=(172, 120, 82), **kw)


def uncle(cv, x, y, s=1.62, **kw):
    EK.elder(cv, x, y, s=s, dress="#D8DCC8", hair=(118, 102, 84), skin=(176, 122, 82), **kw)


def neighbour(cv, x, y, s=1.56, **kw):
    EK.elder(cv, x, y, s=s, dress="#CFD8C6", hair=(150, 148, 144), skin=(176, 124, 86), **kw)


EK.FIG["granny2"] = granny2
EK.FIG["uncle"] = uncle
EK.FIG["neighbour"] = neighbour

PLAN = [
    dict(decor=OR(), actors=[A("boy", 520, 1650, 1.56, "ask", expr="surprise")]),
    dict(decor=OR(), actors=[A("boy", 400, 1650, 1.52, "ask", expr="worried"),
         A("granny2", 720, 1650, 1.6, "rest", expr="happy", flip=True)]),
    dict(decor=OR(), actors=[A("granny2", 520, 1650, 1.6, "talk", expr="happy")]),
    dict(decor=OR(), actors=[A("boy", 520, 1650, 1.56, "lift", expr="happy")]),
    dict(decor=OR(), actors=[A("granny2", 520, 1650, 1.6, "open", expr="happy")]),
    dict(decor=OR(), actors=[A("uncle", 400, 1650, 1.62, "point", expr="happy"),
         A("boy", 720, 1650, 1.48, "rest", expr="happy", flip=True)]),
    dict(decor=OR(), actors=[A("granny2", 400, 1650, 1.58, "point", expr="happy"),
         A("boy", 720, 1650, 1.48, "rest", expr="happy", flip=True)]),
    dict(decor=OR(), actors=[A("boy", 520, 1650, 1.54, "hold", expr="happy")]),
    dict(decor=OR(), actors=[A("boy", 520, 1650, 1.56, "point", expr="grin")]),
    dict(decor=SP(), actors=[A("granny2", 400, 1650, 1.58, "point", expr="happy"),
         A("boy", 720, 1650, 1.48, "rest", expr="happy", flip=True)]),
    dict(decor=SP(), actors=[A("boy", 520, 1650, 1.54, "ask", expr="surprise")]),
    dict(decor=SP(), actors=[A("boy", 520, 1650, 1.56, "ask", expr="worried")]),
    dict(decor=SP(), actors=[A("granny2", 520, 1650, 1.6, "talk", expr="happy")]),
    dict(decor=SP(), actors=[A("boy", 520, 1650, 1.54, "think", expr="happy")]),
    dict(decor=SP(), actors=[A("boy", 520, 1650, 1.56, "lift", expr="grin")]),
    dict(decor=SP(), actors=[A("granny2", 520, 1650, 1.6, "open", expr="happy")]),
    dict(decor=SP(), actors=[A("boy", 400, 1650, 1.52, "down", expr="happy"),
         A("uncle", 720, 1650, 1.58, "rest", expr="happy", flip=True)]),
    dict(decor=SP(), actors=[A("uncle", 520, 1650, 1.6, "talk", expr="happy")]),
    dict(decor=HV(), actors=[A("boy", 400, 1650, 1.52, "walk", expr="happy"),
         A("granny2", 720, 1650, 1.58, "rest", expr="happy", flip=True)]),
    dict(decor=HV(), actors=[A("boy", 520, 1650, 1.54, "talk", expr="sad")]),
    dict(decor=HV(), actors=[A("uncle", 520, 1650, 1.6, "open", expr="happy")]),
    dict(decor=HV(), actors=[A("boy", 520, 1650, 1.56, "point", expr="grin")]),
    dict(decor=HV(), actors=[A("boy", 400, 1650, 1.52, "lift", expr="grin"),
         A("granny2", 720, 1650, 1.58, "joy", expr="grin", flip=True)]),
    dict(decor=HV(), actors=[A("boy", 420, 1650, 1.52, "give", expr="happy"),
         A("neighbour", 720, 1650, 1.56, "take", expr="happy", flip=True)]),
    dict(decor=HV(), actors=[A("neighbour", 520, 1650, 1.58, "joy", expr="grin")]),
    dict(decor=HV(), actors=[A("boy", 520, 1650, 1.56, "talk", expr="happy")]),
    dict(decor=HV(), actors=[A("boy", 520, 1650, 1.56, "joy", expr="grin")]),
]


def title_bg(cv):
    orchard(cv)
    F.boy(cv, 440, 1650, s=1.54, expr="happy", **EK.pose("lift"))


def moral_bg(cv):
    cv.fill_grad([(0.0, hx("#DCE7D6")), (0.5, hx("#CBDCC4")), (1.0, hx("#B8CBB2"))])
    lay = cv.layer((0, 0, 1080, 1920))
    for (x0, y0, x1, y1, r) in [(46, 46, 1034, 1874, 34), (62, 62, 1018, 1858, 26)]:
        lay.d.rounded_rectangle(lay._b((x0, y0, x1, y1)), radius=r * lay.R,
                                outline=hx("#5E7454") + (170,), width=max(2, int(4 * lay.R)))
    for (cx_, cy_) in [(90, 90), (990, 90), (90, 1830), (990, 1830)]:
        lay.ell((cx_ - 11, cy_ - 11, cx_ + 11, cy_ + 11), hx("#5E7454"))
    lay.wobble(amp=1.0, seed=85)
    cv.paste(lay)
    lay = cv.layer((150, 1790, 930, 1890))
    for k in range(5):
        lay.ell((200 + k * 140, 1820, 260 + k * 140, 1876), LEMON)
    lay.wobble(amp=1.3, seed=87)
    cv.paste(lay)


PLATES = {"title": title_bg, "moral": moral_bg}
for _i in range(1, 28):
    PLATES[f"s{_i:02d}"] = (lambda i: (lambda cv: EK.draw_scene(cv, PLAN[i - 1])))(_i)
ORDER = ["title"] + [f"s{i:02d}" for i in range(1, 28)] + ["moral"]
LOOK_FOR = {"title": "green", "moral": None}
for _i in range(1, 28):
    LOOK_FOR[f"s{_i:02d}"] = "green" if _i <= 9 else ("dawn" if _i <= 18 else "cool")


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/downloads/kids-pipeline/episodes/ep21/images")
    ap.add_argument("--R", type=float, default=1.0)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    names = a.only.split(",") if a.only else ORDER
    for i, n in enumerate(names):
        cv = Canvas(R=a.R, seed=i + 211)
        PLATES[n](cv)
        EK.save_plate(cv, f"{a.out}/{n}.png", look=LOOK_FOR.get(n), vig=0.32, scrim=0.36)
        print("wrote", n, flush=True)


if __name__ == "__main__":
    main()
