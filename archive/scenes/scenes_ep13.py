#!/usr/bin/env python3
"""scenes_ep13.py - «الرَّغيفُ الَّذي قَسَمناه» (حكايات القرية ١٣) - 29 plates.

Act 1 (1-9)   بيت الجدة والضيف         scene_kit.kitchen   grade amber
Act 2 (10-18) السوق والمخبز            scenes_ep04.market  grade green
Act 3 (19-27) فناء الفرن               oven_yard (new)     grade dawn
"""
import math

import episode_kit as EK
import figures as F
import props as P
import scene_kit as K
import scenes_ep03 as E3
import scenes_ep04 as E4
from paperart import Canvas, hx, mix, shade

SAND = hx("#D8B585")
SAND_D = hx("#C69E6C")


def oven_yard(cv, sun_x=820, sun_y=450, sun_r=94, seed=5):
    cv.fill_grad([(0.0, hx("#F0C9A0")), (0.38, hx("#F6D9AE")), (0.7, hx("#F8E4BC")), (1.0, hx("#EFD2A4"))])
    P.sun(cv, sun_x, sun_y, sun_r, (250, 196, 116), glow=0.9)
    P.hills(cv, (-30, 1010, 1110, 1160), hx("#C3C48E"), amp=20, seed=4)
    P.house(cv, 220, 1230, 300, 260, hx("#DFB98C"), hx("#B07C50"), seed=2)
    P.palm(cv, 1010, 1290, 420, hx("#6E5136"), hx("#56875F"), seed=2)
    P.ground(cv, 1240, SAND, amp=12, seed=11)
    P.ground(cv, 1420, SAND_D, amp=10, seed=13)
    lay = cv.layer((620, 1200, 1000, 1560))
    lay.poly([(640, 1540), (980, 1540), (900, 1300), (720, 1300)], hx("#B4703E"))
    lay.ell((700, 1250, 920, 1380), hx("#C4834C"))
    lay.ell((742, 1300, 880, 1390), hx("#3A2A22"))
    lay.ell((756, 1316, 866, 1372), hx("#6E4426"))
    for k in range(4):
        lay.capsule((700 + k * 70, 1400), (690 + k * 70, 1530), 6, hx("#A0632F"))
    lay.wobble(amp=1.6, seed=31)
    cv.paste(lay, shadow=dict(dx=8, dy=12, blur=16, alpha=70))
    lay = cv.layer((360, 1440, 640, 1560))
    lay.rr((380, 1480, 620, 1540), 10, hx("#A87B4E"))
    for i in range(3):
        lay.ell((400 + i * 70, 1452, 470 + i * 70, 1500), hx("#E2B46C"))
    lay.wobble(amp=1.2, seed=41)
    cv.paste(lay, shadow=dict(dx=6, dy=10, blur=12, alpha=60))
    P.basket(cv, 180, 1660, 130, 92, hx("#B8844E"), hx("#E2B46C"))
    for (gx, gs) in [(520, 0.9), (620, 0.7), (960, 0.8)]:
        E3.grass(cv, gx, 1660, gs, seed=int(gx) % 97)
    return dict(ground=1660)


EK.DECOR["oven"] = oven_yard
EK.DECOR["kitchen"] = lambda cv, **kw: K.kitchen(cv, **kw)
EK.DECOR["market"] = lambda cv, **kw: E4.market(cv, **kw)
KC = lambda **kw: ("kitchen", dict(kw))
MK = lambda **kw: ("market", dict(kw))
OV = lambda **kw: ("oven", dict(kw))


def A(kind, x, y, s, preset="stand", **kw):
    d = EK.pose(preset)
    d.update(kw)
    return (kind, x, y, s, d)


def guest(cv, x, y, s=1.55, **kw):
    EK.elder(cv, x, y, s=s, dress="#E4DCC8", hair=(70, 60, 52), skin=(172, 120, 82), **kw)


EK.FIG["guest"] = guest

PLAN = [
    dict(decor=KC(jar_present=True), actors=[A("granny", 400, 1560, 1.66, "open", expr="happy"),
         A("guest", 720, 1570, 1.56, "rest", expr="happy", flip=True)]),
    dict(decor=KC(), actors=[A("guest", 540, 1570, 1.58, "talk", expr="sad")]),
    dict(decor=KC(), actors=[A("granny", 400, 1560, 1.66, "open", expr="grin"),
         A("guest", 720, 1570, 1.54, "rest", expr="happy", flip=True)]),
    dict(decor=KC(), actors=[A("granny", 400, 1560, 1.64, "hold", expr="happy")],
         props=[("bread", (560, 1400, 1.0))]),
    dict(decor=KC(), actors=[A("boy", 520, 1570, 1.56, "rest", expr="worried")]),
    dict(decor=KC(), actors=[A("boy", 520, 1570, 1.54, "hold", expr="worried", crouch=0.8)]),
    dict(decor=KC(), actors=[A("granny", 400, 1560, 1.66, "rest", expr="worried"),
         A("boy", 720, 1570, 1.48, "rest", expr="scared", flip=True)]),
    dict(decor=KC(), actors=[A("guest", 520, 1570, 1.56, "rest", expr="happy")]),
    dict(decor=KC(), actors=[A("boy", 520, 1570, 1.56, "sad", expr="sorry")]),
    # act 2 - market
    dict(decor=MK(tone="day"), actors=[A("granny", 400, 1560, 1.64, "rest", expr="happy"),
         A("boy", 720, 1570, 1.48, "rest", expr="sad", flip=True)]),
    dict(decor=MK(tone="day"), actors=[A("granny", 400, 1560, 1.66, "point", expr="happy"),
         A("boy", 720, 1570, 1.48, "rest", expr="worried", flip=True)]),
    dict(decor=MK(tone="day"), actors=[A("boy", 520, 1570, 1.56, "talk", expr="sorry")]),
    dict(decor=MK(tone="day"), actors=[A("granny", 520, 1560, 1.66, "talk", expr="happy")]),
    dict(decor=MK(tone="day"), actors=[A("boy", 520, 1570, 1.58, "think", expr="worried")]),
    dict(decor=MK(tone="day"), actors=[A("granny", 400, 1560, 1.66, "point", expr="happy"),
         A("boy", 720, 1570, 1.48, "rest", expr="happy", flip=True)]),
    dict(decor=MK(tone="day"), actors=[A("boy", 420, 1570, 1.52, "walk", expr="happy"),
         A("baker", 740, 1560, 1.56, "rest", expr="happy", flip=True)],
         props=[("bread", (560, 1450, 0.9))]),
    dict(decor=MK(tone="day"), actors=[A("boy", 420, 1570, 1.52, "rest", expr="worried"),
         A("elder", 740, 1560, 1.52, "rest", expr="sad", dress="#D8CBB2", flip=True)]),
    dict(decor=MK(tone="day"), actors=[A("boy", 400, 1570, 1.52, "give", expr="happy"),
         A("elder", 700, 1560, 1.52, "take", expr="happy", dress="#D8CBB2", flip=True)],
         props=[("bread", (560, 1450, 0.85))]),
    dict(decor=MK(tone="day"), actors=[A("elder", 400, 1560, 1.54, "lift", expr="grin"),
         A("boy", 720, 1570, 1.48, "rest", expr="happy", flip=True)]),
    # act 3 - oven yard
    dict(decor=OV(sun_x=820, sun_y=450), actors=[A("boy", 400, 1650, 1.52, "walk", expr="happy"),
         A("granny", 720, 1640, 1.64, "rest", expr="happy", flip=True)]),
    dict(decor=OV(sun_x=830, sun_y=460), actors=[A("granny", 520, 1640, 1.66, "hold", expr="happy")]),
    dict(decor=OV(sun_x=840, sun_y=460), actors=[A("boy", 480, 1650, 1.56, "rest", expr="worried"),
         A("granny", 780, 1640, 1.62, "rest", expr="happy", flip=True)]),
    dict(decor=OV(sun_x=850, sun_y=470), actors=[A("granny", 400, 1640, 1.66, "talk", expr="happy"),
         A("boy", 720, 1650, 1.48, "rest", expr="shock", flip=True)]),
    dict(decor=OV(sun_x=860, sun_y=470), actors=[A("boy", 520, 1650, 1.58, "lift", expr="grin")],
         props=[("bread", (700, 1540, 1.0))]),
    dict(decor=OV(sun_x=870, sun_y=480), actors=[A("boy", 520, 1650, 1.58, "joy", expr="grin")]),
    dict(decor=OV(sun_x=880, sun_y=480), actors=[A("granny", 400, 1640, 1.66, "open", expr="happy"),
         A("boy", 720, 1650, 1.48, "joy", expr="grin", flip=True)]),
    dict(decor=OV(sun_x=890, sun_y=490), actors=[A("boy", 420, 1650, 1.56, "rest", expr="happy"),
         A("granny", 740, 1640, 1.64, "rest", expr="happy", flip=True)],
         props=[("bread", (570, 1560, 1.0))]),
]


def title_bg(cv):
    K.kitchen(cv, jar_present=True)
    F.boy(cv, 400, 1570, s=1.56, expr="grin", **EK.pose("joy"))
    F.granny(cv, 720, 1560, s=1.66, expr="happy", flip=True, **EK.pose("open"))
    EK.bread(cv, 560, 1450, 1.0)


def moral_bg(cv):
    cv.fill_grad([(0.0, hx("#EBD8B6")), (0.55, hx("#DFC8A0")), (1.0, hx("#CDB387"))])
    lay = cv.layer((0, 0, 1080, 1920))
    for (x0, y0, x1, y1, r) in [(46, 46, 1034, 1874, 34), (62, 62, 1018, 1858, 26)]:
        lay.d.rounded_rectangle(lay._b((x0, y0, x1, y1)), radius=r * lay.R,
                                outline=hx("#A08150") + (160,), width=max(2, int(4 * lay.R)))
    for (cx_, cy_) in [(90, 90), (990, 90), (90, 1830), (990, 1830)]:
        lay.ell((cx_ - 11, cy_ - 11, cx_ + 11, cy_ + 11), hx("#A08150"))
    lay.wobble(amp=1.0, seed=57)
    cv.paste(lay)
    EK.bread(cv, 300, 1850, 1.1)
    EK.bread(cv, 700, 1860, 0.9)
    P.basket(cv, 940, 1880, 120, 86, hx("#B8844E"), hx("#E2B46C"))


PLATES = {"title": title_bg, "moral": moral_bg}
for _i in range(1, 28):
    PLATES[f"s{_i:02d}"] = (lambda i: (lambda cv: EK.draw_scene(cv, PLAN[i - 1])))(_i)
ORDER = ["title"] + [f"s{i:02d}" for i in range(1, 28)] + ["moral"]
LOOK_FOR = {"title": "amber", "moral": None}
for _i in range(1, 28):
    LOOK_FOR[f"s{_i:02d}"] = "amber" if _i <= 9 else ("green" if _i <= 18 else "dawn")


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/downloads/kids-pipeline/episodes/ep13/images")
    ap.add_argument("--R", type=float, default=1.0)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    names = a.only.split(",") if a.only else ORDER
    for i, n in enumerate(names):
        cv = Canvas(R=a.R, seed=i + 121)
        PLATES[n](cv)
        EK.save_plate(cv, f"{a.out}/{n}.png", look=LOOK_FOR.get(n), vig=0.30, scrim=0.34)
        print("wrote", n, flush=True)


if __name__ == "__main__":
    main()
