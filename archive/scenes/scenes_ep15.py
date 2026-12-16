#!/usr/bin/env python3
"""scenes_ep15.py - «نَخلَةُ الجَميع» (حكايات القرية ١٥) - 29 plates.

Act 1 (1-9)   حقل النخلة العطشى     garden (new)   grade cool
Act 2 (10-18) بناء الجدار           square (new)   grade amber
Act 3 (19-27) تحت النخلة عند الغروب grove (new)    grade green
"""
import math

import episode_kit as EK
import figures as F
import props as P
import scene_kit as K
import scenes_ep03 as E3
from paperart import Canvas, hx, mix, shade

SAND = hx("#D6B183")
SAND_D = hx("#C39A6B")


def garden(cv, sun_x=790, sun_y=430, sun_r=92, seed=3):
    cv.fill_grad([(0.0, hx("#D8E8E4")), (0.38, hx("#E6EFD6")), (0.72, hx("#F2E7C6")), (1.0, hx("#E8D5AE"))])
    P.sun(cv, sun_x, sun_y, sun_r, (252, 214, 142), glow=0.85)
    P.hills(cv, (-30, 990, 1120, 1140), hx("#A7BE8C"), amp=18, seed=5)
    P.house(cv, 170, 1200, 280, 240, hx("#E6CDA4"), hx("#A87752"), seed=6)
    P.palm(cv, 800, 1330, 520, hx("#6E5136"), hx("#4F8258"), seed=7)
    P.ground(cv, 1210, hx("#BFCE92"), amp=12, seed=11)
    P.ground(cv, 1400, SAND, amp=10, seed=15)
    # irrigation channel
    lay = cv.layer((100, 1330, 1000, 1480))
    lay.poly([(120, 1420), (980, 1400), (960, 1450), (140, 1470)], hx("#A9C7C4"))
    lay.poly([(140, 1428), (960, 1410), (950, 1436), (152, 1452)], hx("#7FA9AE"))
    lay.wobble(amp=1.4, seed=27)
    cv.paste(lay)
    for (rx, rs) in [(240, 0.9), (400, 0.7), (620, 0.8), (940, 0.75)]:
        E3.grass(cv, rx, 1660, rs, seed=int(rx) % 91)
    lay = cv.layer((300, 1420, 520, 1560))
    lay.rr((316, 1470, 500, 1540), 10, hx("#A87B4E"))
    lay.rr((324, 1440, 492, 1486), 10, hx("#C79A63"))
    lay.wobble(amp=1.2, seed=37)
    cv.paste(lay, shadow=dict(dx=6, dy=10, blur=12, alpha=55))
    P.basket(cv, 900, 1650, 130, 92, hx("#B8844E"), hx("#E2B46C"))
    return dict(ground=1650)


def square(cv, sun_x=760, sun_y=400, sun_r=96, seed=9):
    cv.fill_grad([(0.0, hx("#F2D6B0")), (0.4, hx("#F7E3C2")), (0.74, hx("#F9EBD2")), (1.0, hx("#EDD3AE"))])
    P.sun(cv, sun_x, sun_y, sun_r, (250, 198, 124), glow=0.9)
    P.hills(cv, (-30, 1010, 1110, 1150), hx("#C4C492"), amp=16, seed=8)
    P.house(cv, 620, 1230, 330, 280, hx("#E0BE94"), hx("#AE7C52"), seed=10)
    P.house(cv, 120, 1250, 260, 230, hx("#D8B78C"), hx("#A87752"), seed=12)
    P.ground(cv, 1250, hx("#D3B78C"), amp=12, seed=17)
    P.ground(cv, 1430, SAND_D, amp=10, seed=19)
    # half-built low wall
    lay = cv.layer((120, 1330, 980, 1520))
    lay.rr((140, 1390, 960, 1500), 8, hx("#B9A78A"))
    for row in range(2):
        for k in range(7):
            x0 = 152 + k * 116 + (18 if row % 2 else 0)
            lay.rr((x0, 1398 + row * 52, x0 + 104, 1444 + row * 52), 7, hx("#CBB99A") if (k + row) % 2 == 0 else hx("#BDAA8C"))
    lay.wobble(amp=1.4, seed=47)
    cv.paste(lay, shadow=dict(dx=6, dy=10, blur=14, alpha=60))
    lay = cv.layer((700, 1300, 900, 1560))
    lay.rr((706, 1330, 716, 1540), 5, hx("#9A7248"))
    lay.rr((886, 1330, 896, 1540), 5, hx("#9A7248"))
    for k in range(5):
        lay.rr((706, 1360 + k * 42, 896, 1368 + k * 42), 4, hx("#B58B58"))
    lay.wobble(amp=1.1, seed=53)
    cv.paste(lay, shadow=dict(dx=6, dy=10, blur=12, alpha=55))
    for (gx, gs) in [(250, 0.8), (520, 0.65), (990, 0.8)]:
        E3.grass(cv, gx, 1660, gs, seed=int(gx) % 83)
    P.basket(cv, 180, 1650, 140, 96, hx("#B8844E"), hx("#E2B46C"))
    return dict(ground=1650)


def grove(cv, sun_x=850, sun_y=470, sun_r=86, seed=13):
    cv.fill_grad([(0.0, hx("#F6D2B4")), (0.34, hx("#F8DEC0")), (0.7, hx("#F3E6C8")), (1.0, hx("#E4CFA8"))])
    P.sun(cv, sun_x, sun_y, sun_r, (250, 178, 118), glow=0.85)
    P.hills(cv, (-30, 1000, 1110, 1150), hx("#AFC08E"), amp=20, seed=14)
    P.palm(cv, 300, 1330, 540, hx("#6E5136"), hx("#4F8258"), seed=15)
    P.palm(cv, 880, 1330, 470, hx("#6E5136"), hx("#568A5E"), seed=16)
    P.ground(cv, 1230, hx("#C4D096"), amp=12, seed=21)
    P.ground(cv, 1410, SAND, amp=10, seed=23)
    # low finished wall
    lay = cv.layer((120, 1350, 980, 1520))
    lay.rr((140, 1410, 960, 1500), 8, hx("#C4B294"))
    for row in range(2):
        for k in range(7):
            x0 = 152 + k * 116 + (18 if row % 2 else 0)
            lay.rr((x0, 1416 + row * 44, x0 + 104, 1456 + row * 44), 7, hx("#D3C2A2") if (k + row) % 2 == 0 else hx("#C6B394"))
    lay.wobble(amp=1.3, seed=57)
    cv.paste(lay, shadow=dict(dx=6, dy=10, blur=14, alpha=55))
    lay = cv.layer((380, 1430, 620, 1560))
    lay.rr((396, 1478, 604, 1540), 10, hx("#A87B4E"))
    lay.rr((404, 1448, 596, 1494), 10, hx("#C79A63"))
    lay.wobble(amp=1.2, seed=63)
    cv.paste(lay, shadow=dict(dx=6, dy=10, blur=12, alpha=55))
    P.basket(cv, 760, 1650, 130, 92, hx("#B8844E"), hx("#E2B46C"))
    for (gx, gs) in [(200, 0.85), (660, 0.7), (980, 0.8)]:
        E3.grass(cv, gx, 1660, gs, seed=int(gx) % 79)
    return dict(ground=1650)


EK.DECOR["garden"] = garden
EK.DECOR["square"] = square
EK.DECOR["grove"] = grove
GD = lambda **kw: ("garden", dict(kw))
SQ = lambda **kw: ("square", dict(kw))
GR = lambda **kw: ("grove", dict(kw))


def A(kind, x, y, s, preset="stand", **kw):
    d = EK.pose(preset)
    d.update(kw)
    return (kind, x, y, s, d)


def friend(cv, x, y, s=1.5, **kw):
    EK.elder(cv, x, y, s=s, dress="#CFE0D2", hair=(46, 34, 28), skin=(196, 138, 96), **kw)


def mother(cv, x, y, s=1.62, **kw):
    EK.elder(cv, x, y, s=s, dress="#D8A98C", hair=(58, 46, 38), skin=(198, 142, 100), **kw)


EK.FIG["friend"] = friend
EK.FIG["mother"] = mother

PLAN = [
    dict(decor=GD(), actors=[A("boy", 420, 1650, 1.54, "walk", expr="worried")]),
    dict(decor=GD(), actors=[A("boy", 520, 1650, 1.56, "hold", expr="happy")]),
    dict(decor=GD(), actors=[A("boy", 480, 1650, 1.54, "carry", expr="worried")]),
    dict(decor=GD(), actors=[A("boy", 520, 1650, 1.54, "sad", expr="sad")]),
    dict(decor=GD(), actors=[A("boy", 520, 1650, 1.56, "down", expr="sad")]),
    dict(decor=GD(), actors=[A("friend", 400, 1650, 1.52, "walk", expr="happy"),
         A("boy", 740, 1650, 1.48, "rest", expr="surprise", flip=True)]),
    dict(decor=GD(), actors=[A("friend", 420, 1650, 1.52, "carry", expr="happy"),
         A("boy", 700, 1650, 1.5, "carry", expr="happy", flip=True)]),
    dict(decor=GD(), actors=[A("boy", 420, 1650, 1.54, "lift", expr="grin"),
         A("friend", 720, 1650, 1.5, "rest", expr="happy", flip=True)]),
    dict(decor=GD(), actors=[A("boy", 400, 1650, 1.52, "talk", expr="happy"),
         A("friend", 720, 1650, 1.5, "rest", expr="happy", flip=True)]),
    # act 2 - square
    dict(decor=SQ(), actors=[A("boy", 400, 1650, 1.52, "rest", expr="surprise"),
         A("friend", 720, 1650, 1.5, "point", expr="worried", flip=True)]),
    dict(decor=SQ(), actors=[A("friend", 520, 1650, 1.54, "talk", expr="worried")]),
    dict(decor=SQ(), actors=[A("boy", 400, 1650, 1.52, "hold", expr="happy"),
         A("friend", 720, 1650, 1.5, "hold", expr="happy", flip=True)]),
    dict(decor=SQ(), actors=[A("boy", 520, 1650, 1.54, "down", expr="tired")]),
    dict(decor=SQ(), actors=[A("friend", 520, 1650, 1.56, "ask", expr="happy")]),
    dict(decor=SQ(), actors=[A("boy", 400, 1650, 1.52, "carry", expr="happy"),
         A("friend", 700, 1650, 1.5, "carry", expr="happy", flip=True)]),
    dict(decor=SQ(), actors=[A("boy", 400, 1650, 1.5, "rest", expr="shock"),
         A("friend", 700, 1650, 1.5, "rest", expr="shock", flip=True)]),
    dict(decor=SQ(), actors=[A("boy", 420, 1650, 1.52, "lift", expr="grin"),
         A("friend", 720, 1650, 1.5, "lift", expr="grin", flip=True)]),
    dict(decor=SQ(), actors=[A("boy", 400, 1650, 1.52, "rest", expr="happy"),
         A("friend", 720, 1650, 1.5, "rest", expr="happy", flip=True)]),
    # act 3 - grove
    dict(decor=GR(), actors=[A("mother", 400, 1650, 1.62, "walk", expr="happy"),
         A("boy", 720, 1650, 1.48, "rest", expr="happy", flip=True)]),
    dict(decor=GR(), actors=[A("mother", 380, 1650, 1.6, "give", expr="happy"),
         A("boy", 660, 1650, 1.48, "take", expr="happy", flip=True),
         A("friend", 880, 1650, 1.4, "rest", expr="happy", flip=True)]),
    dict(decor=GR(), actors=[A("mother", 520, 1650, 1.62, "talk", expr="happy")]),
    dict(decor=GR(), actors=[A("boy", 400, 1650, 1.52, "rest", expr="happy"),
         A("friend", 720, 1650, 1.5, "rest", expr="happy", flip=True)]),
    dict(decor=GR(), actors=[A("friend", 520, 1650, 1.54, "point", expr="grin")]),
    dict(decor=GR(), actors=[A("boy", 400, 1650, 1.52, "think", expr="happy"),
         A("friend", 720, 1650, 1.5, "rest", expr="happy", flip=True)]),
    dict(decor=GR(), actors=[A("boy", 360, 1650, 1.5, "open", expr="happy"),
         A("friend", 660, 1650, 1.46, "rest", expr="grin", flip=True),
         A("girl", 880, 1650, 1.4, "joy", expr="grin", flip=True)]),
    dict(decor=GR(), actors=[A("girl", 380, 1650, 1.46, "joy", expr="grin"),
         A("boy", 700, 1650, 1.5, "joy", expr="grin", flip=True)]),
    dict(decor=GR(), actors=[A("boy", 420, 1650, 1.52, "lift", expr="grin"),
         A("friend", 720, 1650, 1.5, "joy", expr="grin", flip=True)]),
]


def title_bg(cv):
    garden(cv)
    F.boy(cv, 400, 1650, s=1.54, expr="happy", **EK.pose("lift"))
    EK.bread(cv, 640, 1560, 0.9)


def moral_bg(cv):
    cv.fill_grad([(0.0, hx("#E7DFC4")), (0.55, hx("#DCD0AE")), (1.0, hx("#C9BB94"))])
    lay = cv.layer((0, 0, 1080, 1920))
    for (x0, y0, x1, y1, r) in [(46, 46, 1034, 1874, 34), (62, 62, 1018, 1858, 26)]:
        lay.d.rounded_rectangle(lay._b((x0, y0, x1, y1)), radius=r * lay.R,
                                outline=hx("#8E7C50") + (160,), width=max(2, int(4 * lay.R)))
    for (cx_, cy_) in [(90, 90), (990, 90), (90, 1830), (990, 1830)]:
        lay.ell((cx_ - 11, cy_ - 11, cx_ + 11, cy_ + 11), hx("#8E7C50"))
    lay.wobble(amp=1.0, seed=67)
    cv.paste(lay)
    P.basket(cv, 320, 1860, 140, 96, hx("#B8844E"), hx("#E2B46C"))
    P.basket(cv, 760, 1870, 110, 78, hx("#B8844E"), hx("#E2B46C"))


PLATES = {"title": title_bg, "moral": moral_bg}
for _i in range(1, 28):
    PLATES[f"s{_i:02d}"] = (lambda i: (lambda cv: EK.draw_scene(cv, PLAN[i - 1])))(_i)
ORDER = ["title"] + [f"s{i:02d}" for i in range(1, 28)] + ["moral"]
LOOK_FOR = {"title": "cool", "moral": None}
for _i in range(1, 28):
    LOOK_FOR[f"s{_i:02d}"] = "cool" if _i <= 9 else ("amber" if _i <= 18 else "green")


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/downloads/kids-pipeline/episodes/ep15/images")
    ap.add_argument("--R", type=float, default=1.0)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    names = a.only.split(",") if a.only else ORDER
    for i, n in enumerate(names):
        cv = Canvas(R=a.R, seed=i + 151)
        PLATES[n](cv)
        EK.save_plate(cv, f"{a.out}/{n}.png", look=LOOK_FOR.get(n), vig=0.30, scrim=0.34)
        print("wrote", n, flush=True)


if __name__ == "__main__":
    main()
