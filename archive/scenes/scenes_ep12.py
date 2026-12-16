#!/usr/bin/env python3
"""scenes_ep12.py - «حَقلُ سَليم» (حكايات القرية ١٢) - 29 plates.

Act 1 (1-9)   الحقل صباحًا             decor_lib.field   grade green
Act 2 (10-18) الحقل عطشان وحشيش        decor_lib.field   grade dust
Act 3 (19-27) البيدر والحصاد           thresh (new)      grade amber
"""
import math

import decor_lib as D
import episode_kit as EK
import figures as F
import props as P
import scene_kit as K
import scenes_ep03 as E3
from paperart import Canvas, hx, mix, shade

SAND = hx("#D2AC72")
SAND_D = hx("#BE9660")


def thresh(cv, sun_x=840, sun_y=430, sun_r=96, hay=2, seed=5):
    cv.fill_grad([(0.0, hx("#8FBCD0")), (0.42, hx("#E4D3A6")), (0.72, hx("#F2DDAE")), (1.0, hx("#EFD49A"))])
    P.sun(cv, sun_x, sun_y, sun_r, (250, 200, 120), glow=0.9)
    P.birds(cv, [(320, 340), (400, 300), (474, 352)], 0.8)
    P.hills(cv, (-30, 1000, 1110, 1150), hx("#BCC08A"), amp=20, seed=4)
    P.house(cv, 200, 1230, 280, 240, hx("#DFB98C"), hx("#B07C50"), seed=2)
    P.palm(cv, 1010, 1290, 430, hx("#6E5136"), hx("#56875F"), seed=2)
    P.ground(cv, 1230, SAND, amp=12, seed=11)
    P.ground(cv, 1400, SAND_D, amp=10, seed=13)
    for i in range(hay):
        x = 760 + i * 190
        lay = cv.layer((x - 200, 1300, x + 200, 1600))
        lay.poly([(x - 160, 1590), (x + 160, 1590), (x + 78, 1330), (x - 78, 1330)], hx("#B8892E"))
        lay.poly([(x - 150, 1584), (x + 150, 1584), (x + 70, 1340), (x - 70, 1340)], hx("#D2A63E"))
        for k in range(6):
            lay.capsule((x - 90 + k * 36, 1350 + k * 16), (x - 70 + k * 36, 1570), 6, hx("#9C7222"))
        lay.wobble(amp=1.6, seed=31 + i)
        cv.paste(lay, shadow=dict(dx=8, dy=12, blur=16, alpha=65))
    # wheat sheaves
    lay = cv.layer((300, 1400, 620, 1640))
    for i in range(7):
        x = 320 + i * 42
        lay.capsule((x, 1630), (x + 14, 1440), 7, hx("#C9A04E"))
        lay.ell((x + 4, 1420, x + 26, 1450), hx("#E0BE६E".replace("६", "6")))
    lay.wobble(amp=1.2, seed=41)
    cv.paste(lay, shadow=dict(dx=6, dy=10, blur=12, alpha=55))
    P.basket(cv, 560, 1660, 130, 92, hx("#B8844E"), hx("#E2B46C"))
    return dict(ground=1660)


EK.DECOR["thresh"] = thresh
EK.DECOR["field"] = lambda cv, **kw: D.field(cv, **kw)
F12 = lambda **kw: ("field", dict(kw))
T = lambda **kw: ("thresh", dict(kw))


def A(kind, x, y, s, preset="stand", **kw):
    d = EK.pose(preset)
    d.update(kw)
    return (kind, x, y, s, d)


PLAN = [
    dict(decor=F12(sun_x=820, sun_y=420, crop="wheat"), actors=[A("boy", 420, 1590, 1.52, "walk", expr="happy"),
         A("granny", 700, 1580, 1.64, "walk2", expr="happy", flip=True)]),
    dict(decor=F12(sun_x=830, sun_y=430, crop="wheat"), actors=[A("granny", 400, 1580, 1.66, "point", expr="happy"),
         A("boy", 720, 1590, 1.48, "rest", expr="happy", flip=True)]),
    dict(decor=F12(sun_x=840, sun_y=430, crop="wheat"), actors=[A("boy", 520, 1590, 1.56, "hold", expr="happy", crouch=0.9)]),
    dict(decor=F12(sun_x=850, sun_y=440, crop="wheat"), actors=[A("boy", 520, 1590, 1.54, "hold", expr="grin", crouch=0.9)],
         props=[("jar", (700, 1560, 120, 88))]),
    dict(decor=F12(sun_x=860, sun_y=440, crop="wheat"), actors=[A("boy", 500, 1590, 1.58, "ask", expr="worried"),
         A("granny", 780, 1580, 1.62, "rest", expr="happy", flip=True)]),
    dict(decor=F12(sun_x=870, sun_y=450, crop="wheat"), actors=[A("granny", 520, 1580, 1.68, "open", expr="happy")]),
    dict(decor=F12(sun_x=880, sun_y=450, crop="wheat"), actors=[A("boy", 460, 1590, 1.54, "hold", expr="happy", crouch=0.8)],
         props=[("jar", (660, 1560, 116, 84))]),
    dict(decor=F12(sun_x=890, sun_y=460, crop="wheat"), actors=[A("boy", 540, 1590, 1.58, "joy", expr="grin")]),
    dict(decor=F12(sun_x=900, sun_y=460, crop="wheat"), actors=[A("boy", 520, 1590, 1.56, "lift", expr="grin")]),
    # act 2 - dry field
    dict(decor=F12(sun_x=840, sun_y=400, crop="wheat"), actors=[A("boy", 420, 1590, 1.52, "joy", expr="grin"),
         A("kid", 700, 1590, 1.44, "joy", expr="grin", dress="#C97A4E", flip=True)],
         props=[("ball", (560, 1500, 30))]),
    dict(decor=F12(sun_x=850, sun_y=400, crop="wheat"), actors=[A("boy", 520, 1590, 1.56, "rest", expr="happy")]),
    dict(decor=F12(sun_x=860, sun_y=390, crop="wheat"), actors=[A("boy", 400, 1590, 1.50, "rest", expr="worried"),
         A("kid", 700, 1590, 1.44, "joy", expr="grin", dress="#C97A4E", flip=True)]),
    dict(decor=F12(sun_x=870, sun_y=380, crop="wheat"), actors=[A("boy", 540, 1590, 1.56, "rest", expr="shock")],
         props=[("dust", (620, 1450, 60))]),
    dict(decor=F12(sun_x=880, sun_y=380, crop="wheat"), actors=[A("granny", 400, 1580, 1.66, "point", expr="worried"),
         A("boy", 720, 1590, 1.48, "rest", expr="sorry", flip=True)]),
    dict(decor=F12(sun_x=890, sun_y=390, crop="wheat"), actors=[A("boy", 520, 1590, 1.56, "sad", expr="sad", crouch=0.7)]),
    dict(decor=F12(sun_x=900, sun_y=390, crop="wheat"), actors=[A("granny", 420, 1580, 1.66, "open", expr="happy"),
         A("boy", 720, 1590, 1.48, "rest", expr="sad", flip=True)]),
    dict(decor=F12(sun_x=280, sun_y=420, crop="wheat"), actors=[A("boy", 460, 1590, 1.54, "hold", expr="happy", crouch=0.8)],
         props=[("jar", (660, 1560, 116, 84))]),
    dict(decor=F12(sun_x=300, sun_y=430, crop="wheat"), actors=[A("boy", 520, 1590, 1.56, "hold", expr="happy", crouch=1.0)]),
    dict(decor=F12(sun_x=320, sun_y=440, crop="wheat"), actors=[A("boy", 500, 1590, 1.54, "walk", expr="happy"),
         A("granny", 760, 1580, 1.62, "rest", expr="happy", flip=True)]),
    # act 3 - harvest
    dict(decor=T(sun_x=840, sun_y=430), actors=[A("boy", 420, 1650, 1.52, "walk", expr="grin"),
         A("granny", 700, 1640, 1.64, "walk2", expr="happy", flip=True)]),
    dict(decor=T(sun_x=850, sun_y=440), actors=[A("boy", 400, 1650, 1.54, "joy", expr="grin"),
         A("kid", 700, 1650, 1.44, "joy", expr="grin", dress="#C97A4E", flip=True)]),
    dict(decor=T(sun_x=860, sun_y=440), actors=[A("boy", 500, 1650, 1.58, "hold", expr="happy", crouch=0.8)]),
    dict(decor=T(sun_x=870, sun_y=450), actors=[A("boy", 520, 1650, 1.58, "lift", expr="grin")]),
    dict(decor=T(sun_x=880, sun_y=450), actors=[A("boy", 480, 1650, 1.56, "rest", expr="happy"),
         A("granny", 760, 1640, 1.62, "open", expr="happy", flip=True)]),
    dict(decor=T(sun_x=890, sun_y=460), actors=[A("granny", 420, 1640, 1.66, "give", expr="happy"),
         A("boy", 720, 1650, 1.48, "take", expr="grin", flip=True)],
         props=[("bread", (570, 1520, 1.0))]),
    dict(decor=T(sun_x=900, sun_y=460), actors=[A("boy", 540, 1650, 1.58, "rest", expr="grin")],
         props=[("bread", (700, 1560, 0.9))]),
    dict(decor=T(sun_x=910, sun_y=470), actors=[A("boy", 440, 1650, 1.56, "joy", expr="grin"),
         A("granny", 740, 1640, 1.64, "joy", expr="grin", flip=True)]),
]


def title_bg(cv):
    D.field(cv, sun_x=820, sun_y=420, crop="wheat")
    F.boy(cv, 400, 1590, s=1.56, expr="grin", **EK.pose("joy"))
    F.granny(cv, 720, 1580, s=1.66, expr="happy", flip=True, **EK.pose("open"))


def moral_bg(cv):
    cv.fill_grad([(0.0, hx("#E8D2A6")), (0.55, hx("#DCC292")), (1.0, hx("#C9AE7C"))])
    lay = cv.layer((0, 0, 1080, 1920))
    for (x0, y0, x1, y1, r) in [(46, 46, 1034, 1874, 34), (62, 62, 1018, 1858, 26)]:
        lay.d.rounded_rectangle(lay._b((x0, y0, x1, y1)), radius=r * lay.R,
                                outline=hx("#A2813F") + (160,), width=max(2, int(4 * lay.R)))
    for (cx_, cy_) in [(90, 90), (990, 90), (90, 1830), (990, 1830)]:
        lay.ell((cx_ - 11, cy_ - 11, cx_ + 11, cy_ + 11), hx("#A2813F"))
    lay.wobble(amp=1.0, seed=57)
    cv.paste(lay)
    D.wheat_row(cv, 1880, 80, 420, 10, 150, hx("#D9B45E"), seed=7)
    D.wheat_row(cv, 1890, 660, 1000, 10, 150, hx("#D9B45E"), seed=9)
    P.basket(cv, 900, 1840, 120, 86, hx("#B8844E"), hx("#E2B46C"))


PLATES = {"title": title_bg, "moral": moral_bg}
for _i in range(1, 28):
    PLATES[f"s{_i:02d}"] = (lambda i: (lambda cv: EK.draw_scene(cv, PLAN[i - 1])))(_i)
ORDER = ["title"] + [f"s{i:02d}" for i in range(1, 28)] + ["moral"]
LOOK_FOR = {"title": "green", "moral": None}
for _i in range(1, 28):
    LOOK_FOR[f"s{_i:02d}"] = "green" if _i <= 9 else ("dust" if _i <= 18 else "amber")


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/downloads/kids-pipeline/episodes/ep12/images")
    ap.add_argument("--R", type=float, default=1.0)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    names = a.only.split(",") if a.only else ORDER
    for i, n in enumerate(names):
        cv = Canvas(R=a.R, seed=i + 101)
        PLATES[n](cv)
        EK.save_plate(cv, f"{a.out}/{n}.png", look=LOOK_FOR.get(n), vig=0.30, scrim=0.34)
        print("wrote", n, flush=True)


if __name__ == "__main__":
    main()
