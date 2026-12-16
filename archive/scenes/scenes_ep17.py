#!/usr/bin/env python3
"""scenes_ep17.py - «عَصافيرُ الشِّتاء» (حكايات القرية ١٧) - 29 plates.

Act 1 (1-9)   بَيدَر القَمح في الشِّتاء  baydar (new)   grade cool
Act 2 (10-18) السَّطح والجيران          rooftop (new)  grade dust
Act 3 (19-27) الحَقل في الرَّبيع        field (new)    grade green
"""
import math
import random

import episode_kit as EK
import figures as F
import props as P
import scene_kit as K
import scenes_ep03 as E3
from paperart import Canvas, hx, mix, shade

HAY = hx("#D9C48A")
HAY_D = hx("#C2AA70")


def birds(cv, spots, seed=7, colour=(96, 92, 96)):
    lay = cv.layer((0, 0, 1080, 1920))
    for (bx, by, bs) in spots:
        lay.ell((bx - 16 * bs, by - 10 * bs, bx + 16 * bs, by + 10 * bs), colour)
        lay.ell((bx + 8 * bs, by - 18 * bs, bx + 26 * bs, by - 2 * bs), colour)
        lay.poly([(bx + 24 * bs, by - 10 * bs), (bx + 34 * bs, by - 6 * bs), (bx + 24 * bs, by - 2 * bs)],
                 (214, 168, 96))
    lay.wobble(amp=0.9, seed=seed)
    cv.paste(lay)


def baydar(cv, sun_x=800, sun_y=400, sun_r=80, seed=3):
    cv.fill_grad([(0.0, hx("#C9D8DE")), (0.36, hx("#DCE4DE")), (0.7, hx("#EDE4CC")), (1.0, hx("#E2D3B2"))])
    P.sun(cv, sun_x, sun_y, sun_r, (246, 226, 186), glow=0.6)
    P.hills(cv, (-30, 1000, 1120, 1150), hx("#B9C3A0"), amp=18, seed=4)
    P.house(cv, 150, 1210, 270, 240, hx("#DEC49C"), hx("#A87A52"), seed=5)
    P.palm(cv, 960, 1290, 400, hx("#6E5136"), hx("#5F8B5E"), seed=6)
    P.ground(cv, 1230, hx("#C8C79A"), amp=12, seed=7)
    P.ground(cv, 1410, HAY, amp=10, seed=8)
    # haystacks
    for (hx_, hy, hw) in [(300, 1500, 210), (760, 1520, 240)]:
        lay = cv.layer((hx_ - hw, hy - hw, hx_ + hw, hy + 40))
        lay.ell((hx_ - hw, hy - hw * 0.9, hx_ + hw, hy + 10), HAY)
        lay.ell((hx_ - hw * 0.7, hy - hw * 0.95, hx_ + hw * 0.7, hy - hw * 0.2), hx("#E4D19A"))
        for k in range(6):
            lay.line([(hx_ - hw * 0.8 + k * hw * 0.3, hy - hw * 0.5),
                      (hx_ - hw * 0.6 + k * hw * 0.3, hy + 4)], 3, HAY_D + (150,))
        lay.wobble(amp=1.5, seed=11 + hx_ % 17)
        cv.paste(lay, shadow=dict(dx=8, dy=12, blur=16, alpha=60))
    for (gx, gs) in [(180, 0.8), (520, 0.7), (940, 0.8)]:
        E3.grass(cv, gx, 1660, gs, seed=int(gx) % 89)
    P.basket(cv, 520, 1650, 120, 86, hx("#B8844E"), hx("#E2B46C"))
    return dict(ground=1650)


def rooftop(cv, sun_x=830, sun_y=430, sun_r=84, seed=9):
    cv.fill_grad([(0.0, hx("#F2D9B6")), (0.36, hx("#F7E6C6")), (0.7, hx("#F8EEDA")), (1.0, hx("#EBD6B4"))])
    P.sun(cv, sun_x, sun_y, sun_r, (250, 200, 130), glow=0.85)
    P.hills(cv, (-30, 1010, 1110, 1160), hx("#C6C79A"), amp=16, seed=10)
    P.house(cv, 620, 1260, 300, 250, hx("#DFBE92"), hx("#AD7B52"), seed=11)
    P.house(cv, 140, 1280, 240, 210, hx("#D6B489"), hx("#A87752"), seed=12)
    P.ground(cv, 1300, hx("#D7BC92"), amp=10, seed=13)
    P.ground(cv, 1440, hx("#C6A87C"), amp=9, seed=14)
    # rooftop railing
    lay = cv.layer((60, 1330, 1020, 1560))
    lay.rr((80, 1370, 1000, 1396), 8, hx("#B78C5C"))
    lay.rr((80, 1500, 1000, 1524), 8, hx("#B78C5C"))
    for k in range(9):
        lay.rr((100 + k * 112, 1372, 118 + k * 112, 1524), 6, hx("#C79A63"))
    lay.wobble(amp=1.3, seed=21)
    cv.paste(lay, shadow=dict(dx=6, dy=10, blur=14, alpha=60))
    # feeding tray on the railing
    lay = cv.layer((380, 1300, 660, 1400))
    lay.rr((396, 1322, 644, 1364), 8, hx("#A87B4E"))
    lay.rr((404, 1330, 636, 1352), 6, hx("#E2B46C"))
    lay.wobble(amp=1.1, seed=23)
    cv.paste(lay, shadow=dict(dx=5, dy=8, blur=10, alpha=55))
    P.basket(cv, 860, 1650, 120, 86, hx("#B8844E"), hx("#E2B46C"))
    return dict(ground=1650)


def field(cv, sun_x=780, sun_y=410, sun_r=92, seed=15):
    cv.fill_grad([(0.0, hx("#D7E9CC")), (0.36, hx("#E7F0CF")), (0.7, hx("#F4EBC8")), (1.0, hx("#E7D6AE"))])
    P.sun(cv, sun_x, sun_y, sun_r, (252, 214, 140), glow=0.9)
    P.hills(cv, (-30, 1000, 1120, 1150), hx("#A9C086"), amp=20, seed=16)
    P.house(cv, 170, 1200, 260, 230, hx("#E2C79C"), hx("#A87A52"), seed=17)
    P.palm(cv, 930, 1290, 430, hx("#6E5136"), hx("#4F8258"), seed=18)
    P.ground(cv, 1220, hx("#B9CB8E"), amp=12, seed=19)
    P.ground(cv, 1400, hx("#CDB383"), amp=10, seed=20)
    # wheat rows
    lay = cv.layer((60, 1250, 1030, 1450))
    for k in range(9):
        x0 = 80 + k * 108
        lay.capsule((x0, 1440), (x0 + 6, 1270), 6, hx("#C9A45E"))
        for j in range(4):
            lay.ell((x0 - 12, 1284 + j * 34, x0 + 18, 1316 + j * 34), hx("#E0BE72"))
    lay.wobble(amp=1.4, seed=27)
    cv.paste(lay)
    # fence
    lay = cv.layer((40, 1420, 1040, 1560))
    lay.rr((60, 1470, 1020, 1492), 6, hx("#B78C5C"))
    for k in range(7):
        lay.rr((90 + k * 152, 1436, 108 + k * 152, 1540), 6, hx("#C79A63"))
    lay.wobble(amp=1.2, seed=31)
    cv.paste(lay, shadow=dict(dx=5, dy=9, blur=12, alpha=55))
    for (gx, gs) in [(240, 0.8), (640, 0.7), (980, 0.8)]:
        E3.grass(cv, gx, 1660, gs, seed=int(gx) % 83)
    P.basket(cv, 760, 1650, 130, 92, hx("#B8844E"), hx("#E2B46C"))
    return dict(ground=1650)


EK.DECOR["baydar"] = baydar
EK.DECOR["rooftop"] = rooftop
EK.DECOR["field"] = field
BY = lambda **kw: ("baydar", dict(kw))
RF = lambda **kw: ("rooftop", dict(kw))
FD = lambda **kw: ("field", dict(kw))


def A(kind, x, y, s, preset="stand", **kw):
    d = EK.pose(preset)
    d.update(kw)
    return (kind, x, y, s, d)


def grandpa(cv, x, y, s=1.62, **kw):
    EK.elder(cv, x, y, s=s, dress="#E3DCC6", hair=(184, 182, 176), skin=(170, 118, 80), **kw)


def mother(cv, x, y, s=1.6, **kw):
    EK.elder(cv, x, y, s=s, dress="#D8AA8C", hair=(58, 46, 38), skin=(198, 142, 100), **kw)


def neighbour(cv, x, y, s=1.56, **kw):
    EK.elder(cv, x, y, s=s, dress="#CFD8C6", hair=(150, 148, 144), skin=(176, 124, 86), **kw)


EK.FIG["grandpa"] = grandpa
EK.FIG["mother"] = mother
EK.FIG["neighbour"] = neighbour

PLAN = [
    dict(decor=BY(), actors=[A("boy", 400, 1650, 1.52, "walk", expr="happy"),
         A("grandpa", 720, 1650, 1.6, "rest", expr="happy", flip=True)]),
    dict(decor=BY(), actors=[A("boy", 520, 1650, 1.56, "ask", expr="surprise")]),
    dict(decor=BY(), actors=[A("boy", 400, 1650, 1.52, "point", expr="worried"),
         A("grandpa", 720, 1650, 1.56, "rest", expr="sad", flip=True)]),
    dict(decor=BY(), actors=[A("grandpa", 520, 1650, 1.6, "talk", expr="sad")]),
    dict(decor=BY(), actors=[A("boy", 520, 1650, 1.56, "give", expr="happy")]),
    dict(decor=BY(), actors=[A("boy", 520, 1650, 1.54, "rest", expr="happy")]),
    dict(decor=BY(), actors=[A("grandpa", 520, 1650, 1.6, "point", expr="happy")]),
    dict(decor=BY(), actors=[A("boy", 520, 1650, 1.56, "hold", expr="happy")]),
    dict(decor=BY(), actors=[A("boy", 520, 1650, 1.54, "lift", expr="grin")]),
    # act 2 - rooftop
    dict(decor=RF(), actors=[A("boy", 520, 1650, 1.56, "rest", expr="surprise")]),
    dict(decor=RF(), actors=[A("boy", 520, 1650, 1.54, "joy", expr="grin")]),
    dict(decor=RF(), actors=[A("mother", 520, 1650, 1.6, "ask", expr="happy")]),
    dict(decor=RF(), actors=[A("boy", 520, 1650, 1.56, "talk", expr="happy")]),
    dict(decor=RF(), actors=[A("boy", 520, 1650, 1.54, "hold", expr="happy")]),
    dict(decor=RF(), actors=[A("neighbour", 400, 1650, 1.58, "give", expr="happy"),
         A("boy", 720, 1650, 1.48, "take", expr="happy", flip=True)]),
    dict(decor=RF(), actors=[A("boy", 520, 1650, 1.56, "lift", expr="grin")]),
    dict(decor=RF(), actors=[A("grandpa", 400, 1650, 1.6, "point", expr="happy"),
         A("boy", 720, 1650, 1.48, "rest", expr="happy", flip=True)]),
    dict(decor=RF(), actors=[A("boy", 520, 1650, 1.56, "think", expr="happy")]),
    # act 3 - field
    dict(decor=FD(), actors=[A("boy", 400, 1650, 1.52, "walk", expr="happy"),
         A("grandpa", 720, 1650, 1.6, "rest", expr="grin", flip=True)]),
    dict(decor=FD(), actors=[A("grandpa", 520, 1650, 1.6, "talk", expr="happy")]),
    dict(decor=FD(), actors=[A("boy", 520, 1650, 1.56, "talk", expr="happy")]),
    dict(decor=FD(), actors=[A("grandpa", 520, 1650, 1.6, "open", expr="happy")]),
    dict(decor=FD(), actors=[A("boy", 360, 1650, 1.5, "joy", expr="grin"),
         A("grandpa", 640, 1650, 1.56, "rest", expr="happy", flip=True),
         A("girl", 860, 1650, 1.4, "walk", expr="happy", flip=True)]),
    dict(decor=FD(), actors=[A("boy", 420, 1650, 1.52, "rest", expr="happy"),
         A("grandpa", 740, 1650, 1.58, "rest", expr="happy", flip=True)]),
    dict(decor=FD(), actors=[A("girl", 400, 1650, 1.46, "ask", expr="happy"),
         A("boy", 700, 1650, 1.5, "rest", expr="happy", flip=True)]),
    dict(decor=FD(), actors=[A("boy", 520, 1650, 1.56, "talk", expr="happy")]),
    dict(decor=FD(), actors=[A("boy", 400, 1650, 1.52, "open", expr="happy"),
         A("girl", 700, 1650, 1.46, "joy", expr="grin", flip=True)]),
]


def title_bg(cv):
    baydar(cv)
    F.boy(cv, 420, 1650, s=1.54, expr="happy", **EK.pose("give"))
    birds(cv, [(620, 1420, 1.0), (700, 1380, 0.8), (560, 1360, 0.9)], seed=13)


def moral_bg(cv):
    cv.fill_grad([(0.0, hx("#E9E0C6")), (0.55, hx("#DED2AE")), (1.0, hx("#CBBE96"))])
    lay = cv.layer((0, 0, 1080, 1920))
    for (x0, y0, x1, y1, r) in [(46, 46, 1034, 1874, 34), (62, 62, 1018, 1858, 26)]:
        lay.d.rounded_rectangle(lay._b((x0, y0, x1, y1)), radius=r * lay.R,
                                outline=hx("#8C7A4E") + (160,), width=max(2, int(4 * lay.R)))
    for (cx_, cy_) in [(90, 90), (990, 90), (90, 1830), (990, 1830)]:
        lay.ell((cx_ - 11, cy_ - 11, cx_ + 11, cy_ + 11), hx("#8C7A4E"))
    lay.wobble(amp=1.0, seed=73)
    cv.paste(lay)
    birds(cv, [(320, 1840, 1.1), (760, 1852, 0.9), (540, 1870, 0.8)], seed=17)


PLATES = {"title": title_bg, "moral": moral_bg}
for _i in range(1, 28):
    PLATES[f"s{_i:02d}"] = (lambda i: (lambda cv: EK.draw_scene(cv, PLAN[i - 1])))(_i)
ORDER = ["title"] + [f"s{i:02d}" for i in range(1, 28)] + ["moral"]
LOOK_FOR = {"title": "cool", "moral": None}
for _i in range(1, 28):
    LOOK_FOR[f"s{_i:02d}"] = "cool" if _i <= 9 else ("dust" if _i <= 18 else "green")


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/downloads/kids-pipeline/episodes/ep17/images")
    ap.add_argument("--R", type=float, default=1.0)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    names = a.only.split(",") if a.only else ORDER
    for i, n in enumerate(names):
        cv = Canvas(R=a.R, seed=i + 171)
        PLATES[n](cv)
        EK.save_plate(cv, f"{a.out}/{n}.png", look=LOOK_FOR.get(n), vig=0.30, scrim=0.34)
        print("wrote", n, flush=True)


if __name__ == "__main__":
    main()
