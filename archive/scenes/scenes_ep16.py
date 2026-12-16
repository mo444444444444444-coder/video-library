#!/usr/bin/env python3
"""scenes_ep16.py - «الفانوسُ في اللَّيل» (حكايات القرية ١٦) - 29 plates.

Act 1 (1-6)   البيت في اللَّيل          night_room (new)  grade moon
Act 2 (7-18)  الزُّقاق تحت المطر        wet_lane (new)    grade cool
Act 3 (19-27) باب الجَدَّة والفجر      granny_door (new) grade dawn
"""
import math
import random

import episode_kit as EK
import figures as F
import props as P
import scene_kit as K
import scenes_ep03 as E3
from paperart import Canvas, hx, mix, shade


def rain(cv, n=90, seed=5, alpha=70):
    lay = cv.layer((0, 0, 1080, 1920))
    rnd = random.Random(seed)
    for _ in range(n):
        x = rnd.uniform(0, 1080)
        y = rnd.uniform(0, 1800)
        ln = rnd.uniform(40, 90)
        lay.line([(x, y), (x - ln * 0.22, y + ln)], 3, (222, 232, 244) + (alpha,))
    lay.wobble(amp=0.8, seed=seed)
    cv.paste(lay)


def night_room(cv, seed=3):
    K.kitchen(cv, night=True, jar_present=True)
    rain(cv, n=60, seed=7, alpha=45)
    return dict(ground=1560)


def wet_lane(cv, seed=9):
    cv.fill_grad([(0.0, hx("#3A4A6B")), (0.34, hx("#4A5B7C")), (0.68, hx("#5A6A86")), (1.0, hx("#42506B"))])
    P.moon(cv, 820, 380, 66)
    lay = cv.layer((0, 0, 1080, 1400))
    lay.poly([(0, 0), (300, 0), (300, 1400), (0, 1400)], hx("#43506A"))
    lay.poly([(780, 0), (1080, 0), (1080, 1400), (780, 1400)], hx("#3C4860"))
    lay.rr((150, 260, 300, 1400), 0, hx("#4E5A72"))
    lay.rr((780, 230, 930, 1400), 0, hx("#46516A"))
    for k in range(4):
        lay.rr((170, 340 + k * 280, 292, 420 + k * 280), 6, hx("#5A6680") + (110,))
        lay.rr((790, 310 + k * 280, 916, 390 + k * 280), 6, hx("#5A667E") + (100,))
    lay.rr((360, 520, 720, 1400), 8, hx("#4A5670"))
    lay.rr((380, 560, 700, 1380), 6, hx("#3B465C"))
    lay.wobble(amp=1.4, seed=33)
    cv.paste(lay)
    P.ground(cv, 1300, hx("#6B6A78"), amp=8, seed=41)
    P.ground(cv, 1470, hx("#5D5C6C"), amp=7, seed=43)
    lay = cv.layer((120, 1280, 980, 1400))
    for (px, py, pw) in [(260, 1338, 170), (600, 1358, 210), (880, 1330, 140)]:
        lay.ell((px - pw // 2, py - 26, px + pw // 2, py + 26), hx("#8FA2BC") + (200,))
        lay.ell((px - pw // 3, py - 14, px + pw // 4, py + 8), hx("#B6C6DC") + (150,))
    lay.wobble(amp=1.2, seed=47)
    cv.paste(lay)
    rain(cv, n=100, seed=11, alpha=75)
    return dict(ground=1640)


def granny_door(cv, seed=13):
    cv.fill_grad([(0.0, hx("#F6D6C0")), (0.36, hx("#F8E1C8")), (0.7, hx("#F4E9D2")), (1.0, hx("#E7D0AE"))])
    P.sun(cv, 860, 460, 80, (252, 196, 138), glow=0.8)
    lay = cv.layer((60, 380, 700, 1300))
    lay.rr((70, 470, 690, 1290), 8, hx("#E0C098"))
    lay.poly([(50, 470), (710, 470), (690, 396), (70, 396)], hx("#B98A58"))
    lay.rr((300, 620, 470, 1290), 6, hx("#8A5C38"))
    lay.rr((316, 636, 454, 1290), 4, hx("#6E4527"))
    lay.ell((352, 940, 418, 990), hx("#D8B45E"))
    lay.rr((110, 640, 250, 840), 6, hx("#8E6238"))
    lay.rr((122, 652, 238, 828), 4, hx("#F2CE84"))
    lay.rr((70, 1250, 690, 1300), 6, hx("#CBAE84"))
    lay.wobble(amp=1.3, seed=53)
    cv.paste(lay, shadow=dict(dx=8, dy=12, blur=18, alpha=70))
    P.palm(cv, 900, 1300, 420, hx("#6E5136"), hx("#4F8258"), seed=8)
    P.ground(cv, 1290, hx("#D2B68C"), amp=10, seed=61)
    P.ground(cv, 1460, hx("#C0A075"), amp=9, seed=63)
    for (gx, gs) in [(180, 0.8), (700, 0.7), (980, 0.8)]:
        E3.grass(cv, gx, 1660, gs, seed=int(gx) % 89)
    P.basket(cv, 780, 1650, 130, 92, hx("#B8844E"), hx("#E2B46C"))
    return dict(ground=1650)


EK.DECOR["nightroom"] = night_room
EK.DECOR["wetlane"] = wet_lane
EK.DECOR["gdoor"] = granny_door
NR = lambda **kw: ("nightroom", dict(kw))
WL = lambda **kw: ("wetlane", dict(kw))
GD = lambda **kw: ("gdoor", dict(kw))


def A(kind, x, y, s, preset="stand", **kw):
    d = EK.pose(preset)
    d.update(kw)
    return (kind, x, y, s, d)


def mother(cv, x, y, s=1.62, **kw):
    EK.elder(cv, x, y, s=s, dress="#D6A98C", hair=(58, 46, 38), skin=(198, 142, 100), **kw)


def granny2(cv, x, y, s=1.6, **kw):
    EK.elder(cv, x, y, s=s, dress="#E6DCC6", hair=(178, 176, 170), skin=(172, 120, 82), **kw)


EK.FIG["mother"] = mother
EK.FIG["granny2"] = granny2

PLAN = [
    dict(decor=NR(), actors=[A("boy", 520, 1560, 1.56, "rest", expr="surprise")]),
    dict(decor=NR(), actors=[A("boy", 520, 1560, 1.54, "down", expr="scared", crouch=0.9)]),
    dict(decor=NR(), actors=[A("boy", 520, 1560, 1.56, "sad", expr="worried")]),
    dict(decor=NR(), actors=[A("boy", 520, 1560, 1.56, "rest", expr="surprise")]),
    dict(decor=NR(), actors=[A("boy", 480, 1560, 1.56, "hold", expr="worried")],
         props=[("lantern", (700, 1460, 1.0))]),
    dict(decor=NR(), actors=[A("mother", 400, 1560, 1.62, "ask", expr="worried"),
         A("boy", 720, 1560, 1.48, "rest", expr="worried", flip=True)]),
    dict(decor=WL(), actors=[A("boy", 420, 1640, 1.54, "walk", expr="worried")],
         props=[("lantern", (560, 1520, 1.0))]),
    dict(decor=WL(), actors=[A("boy", 400, 1640, 1.52, "rest", expr="surprise"),
         A("girl", 720, 1640, 1.46, "sad", expr="sad", flip=True)]),
    dict(decor=WL(), actors=[A("boy", 420, 1640, 1.54, "ask", expr="worried"),
         A("girl", 720, 1640, 1.46, "rest", expr="sad", flip=True)]),
    dict(decor=WL(), actors=[A("girl", 520, 1640, 1.5, "talk", expr="sad")]),
    dict(decor=WL(), actors=[A("boy", 400, 1640, 1.52, "open", expr="happy"),
         A("girl", 720, 1640, 1.46, "rest", expr="surprise", flip=True)]),
    dict(decor=WL(), actors=[A("boy", 380, 1640, 1.52, "walk", expr="happy"),
         A("girl", 640, 1640, 1.44, "walk", expr="happy", flip=True)],
         props=[("lantern", (520, 1520, 0.95))]),
    dict(decor=WL(), actors=[A("girl", 520, 1640, 1.5, "talk", expr="scared")]),
    dict(decor=WL(), actors=[A("boy", 520, 1640, 1.56, "talk", expr="happy")]),
    dict(decor=WL(), actors=[A("girl", 400, 1640, 1.48, "joy", expr="grin"),
         A("boy", 700, 1640, 1.5, "rest", expr="happy", flip=True)]),
    dict(decor=WL(), actors=[A("boy", 420, 1640, 1.52, "point", expr="happy"),
         A("girl", 700, 1640, 1.46, "rest", expr="happy", flip=True)],
         props=[("lantern", (560, 1520, 0.95))]),
    dict(decor=GD(), actors=[A("granny2", 400, 1650, 1.6, "open", expr="surprise"),
         A("girl", 720, 1650, 1.46, "joy", expr="grin", flip=True)]),
    dict(decor=GD(), actors=[A("girl", 400, 1650, 1.48, "talk", expr="happy"),
         A("granny2", 720, 1650, 1.56, "rest", expr="happy", flip=True)]),
    dict(decor=GD(), actors=[A("granny2", 380, 1650, 1.6, "give", expr="happy"),
         A("boy", 700, 1650, 1.5, "take", expr="happy", flip=True)]),
    dict(decor=NR(), actors=[A("boy", 420, 1560, 1.52, "walk", expr="tired")],
         props=[("lantern", (560, 1460, 1.0))]),
    dict(decor=NR(), actors=[A("mother", 400, 1560, 1.6, "open", expr="worried"),
         A("boy", 720, 1560, 1.48, "rest", expr="tired", flip=True)]),
    dict(decor=NR(), actors=[A("mother", 520, 1560, 1.62, "talk", expr="worried")]),
    dict(decor=NR(), actors=[A("boy", 520, 1560, 1.56, "talk", expr="happy")]),
    dict(decor=NR(), actors=[A("mother", 520, 1560, 1.62, "open", expr="happy")]),
    dict(decor=GD(), actors=[A("girl", 400, 1650, 1.48, "walk", expr="happy"),
         A("granny2", 660, 1650, 1.54, "walk", expr="happy", flip=True),
         A("boy", 880, 1650, 1.4, "rest", expr="surprise", flip=True)]),
    dict(decor=GD(), actors=[A("granny2", 400, 1650, 1.58, "give", expr="happy"),
         A("boy", 700, 1650, 1.5, "take", expr="grin", flip=True)],
         props=[("lantern", (560, 1560, 1.0))]),
    dict(decor=GD(), actors=[A("boy", 420, 1650, 1.52, "lift", expr="grin"),
         A("girl", 700, 1650, 1.46, "joy", expr="grin", flip=True)]),
]


def title_bg(cv):
    wet_lane(cv)
    F.boy(cv, 420, 1640, s=1.54, expr="happy", **EK.pose("hold"))
    P.lantern(cv, 620, 1520, 1.0)


def moral_bg(cv):
    cv.fill_grad([(0.0, hx("#CFD6E4")), (0.55, hx("#BFC8DA")), (1.0, hx("#AEB8CC"))])
    lay = cv.layer((0, 0, 1080, 1920))
    for (x0, y0, x1, y1, r) in [(46, 46, 1034, 1874, 34), (62, 62, 1018, 1858, 26)]:
        lay.d.rounded_rectangle(lay._b((x0, y0, x1, y1)), radius=r * lay.R,
                                outline=hx("#6E7A96") + (170,), width=max(2, int(4 * lay.R)))
    for (cx_, cy_) in [(90, 90), (990, 90), (90, 1830), (990, 1830)]:
        lay.ell((cx_ - 11, cy_ - 11, cx_ + 11, cy_ + 11), hx("#6E7A96"))
    lay.wobble(amp=1.0, seed=71)
    cv.paste(lay)
    P.lantern(cv, 300, 1850, 1.1)
    P.lantern(cv, 740, 1860, 0.9)


PLATES = {"title": title_bg, "moral": moral_bg}
for _i in range(1, 28):
    PLATES[f"s{_i:02d}"] = (lambda i: (lambda cv: EK.draw_scene(cv, PLAN[i - 1])))(_i)
ORDER = ["title"] + [f"s{i:02d}" for i in range(1, 28)] + ["moral"]
LOOK_FOR = {"title": "cool", "moral": None}
for _i in range(1, 28):
    LOOK_FOR[f"s{_i:02d}"] = "moon" if _i <= 6 else ("cool" if _i <= 19 else "dawn")


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/downloads/kids-pipeline/episodes/ep16/images")
    ap.add_argument("--R", type=float, default=1.0)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    names = a.only.split(",") if a.only else ORDER
    for i, n in enumerate(names):
        cv = Canvas(R=a.R, seed=i + 161)
        PLATES[n](cv)
        EK.save_plate(cv, f"{a.out}/{n}.png", look=LOOK_FOR.get(n), vig=0.30, scrim=0.34)
        print("wrote", n, flush=True)


if __name__ == "__main__":
    main()
