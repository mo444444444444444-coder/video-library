#!/usr/bin/env python3
"""scenes_ep22.py - «ظِلُّ العَمِّ» (حكايات القرية ٢٢) - 29 plates."""
import math
import random

import episode_kit as EK
import figures as F
import props as P
import scene_kit as K
import scenes_ep03 as E3
from paperart import Canvas, hx, mix, shade

STONE = hx("#B8AF98")
STONE_D = hx("#9A927C")
SAND = hx("#D3B78C")


def sundial(cv, x, y, w=300, seed=5):
    lay = cv.layer((x - w, y - w, x + w, y + w * 0.6))
    lay.ell((x - w * 0.95, y - w * 0.34, x + w * 0.95, y + w * 0.34), STONE)
    lay.ell((x - w * 0.78, y - w * 0.26, x + w * 0.78, y + w * 0.24), hx("#CBC3AC"))
    for k in range(8):
        a = -math.pi * 0.85 + k * math.pi * 0.24
        lay.capsule((x + w * 0.2 * math.cos(a), y + w * 0.08 * math.sin(a)),
                    (x + w * 0.72 * math.cos(a), y + w * 0.22 * math.sin(a)), 4, STONE_D)
    lay.poly([(x - 14, y), (x + 14, y), (x + 4, y - w * 0.5), (x - 4, y - w * 0.5)], hx("#8E8874"))
    lay.wobble(amp=1.2, seed=seed)
    cv.paste(lay, shadow=dict(dx=8, dy=12, blur=16, alpha=60))
    # long shadow on the ground
    lay = cv.layer((x - w, y, x + w * 2.2, y + w * 0.5))
    lay.poly([(x, y + w * 0.1), (x + w * 1.9, y + w * 0.42), (x + w * 1.9, y + w * 0.5), (x, y + w * 0.2)],
             (60, 52, 44) + (70,))
    lay.wobble(amp=1.4, seed=seed + 3)
    cv.paste(lay)


def dialyard(cv, sun_x=780, sun_y=380, sun_r=90, seed=3):
    cv.fill_grad([(0.0, hx("#F2D6B0")), (0.34, hx("#F8E3C4")), (0.66, hx("#F9EFDA")), (1.0, hx("#E9D2AC"))])
    P.sun(cv, sun_x, sun_y, sun_r, (250, 202, 132), glow=0.9)
    lay = cv.layer((-30, 900, 1120, 1180))
    lay.poly([(-30, 1150), (210, 985), (500, 1120), (790, 965), (1120, 1105), (1120, 1180), (-30, 1180)],
             hx("#C2BE9E") + (160,))
    lay.wobble(amp=1.5, seed=41)
    cv.paste(lay)
    EK.fog(cv, y=1010, h=270, alpha=42, seed=11)
    P.house(cv, 640, 1210, 320, 260, hx("#E2C79C"), hx("#A87A52"), seed=4)
    P.house(cv, 110, 1240, 260, 220, hx("#DAB98C"), hx("#A87752"), seed=5)
    P.ground(cv, 1250, hx("#D2BC92"), amp=11, seed=6)
    P.ground(cv, 1420, SAND, amp=9, seed=7)
    sundial(cv, 540, 1520, w=270, seed=13)
    for (gx, gs) in [(200, 0.8), (900, 0.75)]:
        E3.grass(cv, gx, 1660, gs, seed=int(gx) % 89)
    EK.foreground(cv, "grass", seed=53, colour=(50, 46, 36), alpha=130)
    return dict(ground=1650)


def cartstop(cv, sun_x=820, sun_y=430, sun_r=86, seed=9):
    cv.fill_grad([(0.0, hx("#F0D8C0")), (0.34, hx("#F7E5CE")), (0.66, hx("#F8EFDC")), (1.0, hx("#E8D3B2"))])
    P.sun(cv, sun_x, sun_y, sun_r, (250, 194, 130), glow=0.8)
    lay = cv.layer((-30, 930, 1120, 1180))
    lay.poly([(-30, 1160), (230, 1000), (530, 1130), (830, 990), (1120, 1120), (1120, 1180), (-30, 1180)],
             hx("#C0BC9C") + (155,))
    lay.wobble(amp=1.4, seed=55)
    cv.paste(lay)
    EK.fog(cv, y=1030, h=250, alpha=40, seed=15)
    P.house(cv, 760, 1230, 280, 230, hx("#E0BE94"), hx("#AE7C52"), seed=10)
    P.palm(cv, 140, 1290, 420, hx("#6E5136"), hx("#56875F"), seed=11)
    P.ground(cv, 1260, hx("#D6BE92"), amp=10, seed=12)
    # road
    lay = cv.layer((0, 1290, 1080, 1620))
    lay.poly([(0, 1600), (1080, 1580), (1080, 1330), (0, 1350)], hx("#C9AE84"))
    for k in range(6):
        lay.capsule((120 + k * 160, 1470 + (k % 3) * 20), (250 + k * 160, 1464 + (k % 3) * 20), 4,
                    hx("#B79C74") + (150,))
    lay.wobble(amp=1.3, seed=57)
    cv.paste(lay)
    # cart
    lay = cv.layer((560, 1260, 980, 1520))
    lay.rr((600, 1330, 940, 1440), 12, hx("#A87B4E"))
    lay.rr((620, 1350, 920, 1420), 8, hx("#C79A63"))
    lay.ell((600, 1420, 700, 1510), hx("#8E6238"))
    lay.ell((840, 1420, 940, 1510), hx("#8E6238"))
    lay.ell((625, 1440, 675, 1490), hx("#B58B58"))
    lay.ell((865, 1440, 915, 1490), hx("#B58B58"))
    lay.wobble(amp=1.2, seed=59)
    cv.paste(lay, shadow=dict(dx=6, dy=10, blur=14, alpha=55))
    for (gx, gs) in [(240, 0.8), (990, 0.7)]:
        E3.grass(cv, gx, 1660, gs, seed=int(gx) % 83)
    EK.foreground(cv, "reeds", seed=61, colour=(52, 46, 36), alpha=130)
    return dict(ground=1650)


def dawnfield(cv, sun_x=760, sun_y=520, sun_r=100, seed=17):
    cv.fill_grad([(0.0, hx("#F7CDB4")), (0.32, hx("#F9DCC2")), (0.64, hx("#F7E8CE")), (1.0, hx("#E5CFA8"))])
    P.sun(cv, sun_x, sun_y, sun_r, (250, 168, 110), glow=0.85)
    lay = cv.layer((-30, 920, 1120, 1180))
    lay.poly([(-30, 1160), (220, 995), (520, 1125), (820, 985), (1120, 1115), (1120, 1180), (-30, 1180)],
             hx("#B4AE8E") + (165,))
    lay.wobble(amp=1.5, seed=63)
    cv.paste(lay)
    EK.fog(cv, y=1020, h=260, alpha=44, seed=19)
    P.house(cv, 150, 1250, 250, 220, hx("#DDBB90"), hx("#A87752"), seed=18)
    P.palm(cv, 950, 1310, 430, hx("#6E5136"), hx("#4F8258"), seed=19)
    P.ground(cv, 1270, hx("#CFC296"), amp=10, seed=20)
    # young wheat rows
    lay = cv.layer((60, 1300, 1030, 1500))
    for k in range(9):
        x0 = 90 + k * 106
        lay.capsule((x0, 1490), (x0 + 5, 1330), 6, hx("#C9A45E"))
        for j in range(3):
            lay.ell((x0 - 11, 1340 + j * 30, x0 + 16, 1368 + j * 30), hx("#E0BE72"))
    lay.wobble(amp=1.4, seed=65)
    cv.paste(lay)
    P.ground(cv, 1520, SAND, amp=9, seed=21)
    for (gx, gs) in [(260, 0.8), (700, 0.7)]:
        E3.grass(cv, gx, 1660, gs, seed=int(gx) % 79)
    return dict(ground=1650)


EK.DECOR["dialyard"] = dialyard
EK.DECOR["cartstop"] = cartstop
EK.DECOR["dawnfield"] = dawnfield
DY = lambda **kw: ("dialyard", dict(kw))
CS = lambda **kw: ("cartstop", dict(kw))
DF = lambda **kw: ("dawnfield", dict(kw))


def A(kind, x, y, s, preset="stand", **kw):
    d = EK.pose(preset)
    d.update(kw)
    return (kind, x, y, s, d)


def uncle(cv, x, y, s=1.62, **kw):
    EK.elder(cv, x, y, s=s, dress="#DCD2BE", hair=(118, 102, 84), skin=(176, 122, 82), **kw)


def neighbour(cv, x, y, s=1.56, **kw):
    EK.elder(cv, x, y, s=s, dress="#CFD8C6", hair=(150, 148, 144), skin=(176, 124, 86), **kw)


def friend(cv, x, y, s=1.5, **kw):
    EK.elder(cv, x, y, s=s, dress="#CFE0D2", hair=(46, 34, 28), skin=(196, 138, 96), **kw)


EK.FIG["uncle"] = uncle
EK.FIG["neighbour"] = neighbour
EK.FIG["friend"] = friend

PLAN = [
    dict(decor=CS(), actors=[A("boy", 520, 1650, 1.56, "walk", expr="worried")]),
    dict(decor=CS(), actors=[A("uncle", 520, 1650, 1.6, "talk", expr="happy")]),
    dict(decor=CS(), actors=[A("boy", 400, 1650, 1.52, "ask", expr="sad"),
         A("uncle", 720, 1650, 1.58, "rest", expr="happy", flip=True)]),
    dict(decor=DY(), actors=[A("uncle", 400, 1650, 1.6, "point", expr="happy"),
         A("boy", 720, 1650, 1.48, "rest", expr="surprise", flip=True)]),
    dict(decor=DY(), actors=[A("uncle", 520, 1650, 1.6, "open", expr="happy")]),
    dict(decor=DY(), actors=[A("boy", 520, 1650, 1.54, "point", expr="surprise")]),
    dict(decor=DY(), actors=[A("uncle", 520, 1650, 1.6, "talk", expr="happy")]),
    dict(decor=DY(), actors=[A("boy", 520, 1650, 1.54, "down", expr="happy")]),
    dict(decor=DY(), actors=[A("boy", 520, 1650, 1.56, "rest", expr="surprise")]),
    # act 2 - cart stop again
    dict(decor=CS(), actors=[A("boy", 520, 1650, 1.54, "talk", expr="grin")]),
    dict(decor=CS(), actors=[A("uncle", 520, 1650, 1.6, "open", expr="happy")]),
    dict(decor=CS(), actors=[A("boy", 520, 1650, 1.56, "point", expr="happy")]),
    dict(decor=CS(), actors=[A("boy", 400, 1650, 1.52, "rest", expr="happy"),
         A("neighbour", 720, 1650, 1.56, "joy", expr="grin", flip=True)]),
    dict(decor=CS(), actors=[A("neighbour", 520, 1650, 1.58, "talk", expr="happy")]),
    dict(decor=CS(), actors=[A("boy", 520, 1650, 1.54, "talk", expr="happy")]),
    dict(decor=CS(), actors=[A("boy", 520, 1650, 1.56, "ask", expr="worried")]),
    dict(decor=CS(), actors=[A("uncle", 520, 1650, 1.6, "talk", expr="happy")]),
    dict(decor=CS(), actors=[A("boy", 520, 1650, 1.54, "hold", expr="happy")]),
    # act 3 - dawn field
    dict(decor=DF(), actors=[A("boy", 400, 1650, 1.52, "walk", expr="happy"),
         A("uncle", 720, 1650, 1.58, "rest", expr="happy", flip=True)]),
    dict(decor=DF(), actors=[A("uncle", 520, 1650, 1.6, "talk", expr="happy")]),
    dict(decor=DF(), actors=[A("boy", 520, 1650, 1.54, "ask", expr="happy")]),
    dict(decor=DF(), actors=[A("boy", 400, 1650, 1.52, "point", expr="grin"),
         A("friend", 720, 1650, 1.5, "rest", expr="surprise", flip=True)]),
    dict(decor=DF(), actors=[A("friend", 520, 1650, 1.54, "joy", expr="grin")]),
    dict(decor=DF(), actors=[A("boy", 520, 1650, 1.56, "lift", expr="grin")]),
    dict(decor=DF(), actors=[A("uncle", 400, 1650, 1.58, "open", expr="happy"),
         A("boy", 720, 1650, 1.48, "rest", expr="happy", flip=True)]),
    dict(decor=DF(), actors=[A("boy", 520, 1650, 1.54, "joy", expr="grin")]),
    dict(decor=DF(), actors=[A("friend", 400, 1650, 1.5, "rest", expr="happy"),
         A("boy", 720, 1650, 1.48, "joy", expr="grin", flip=True)]),
]


def title_bg(cv):
    dialyard(cv)
    F.boy(cv, 300, 1650, s=1.54, expr="happy", **EK.pose("point"))


def moral_bg(cv):
    cv.fill_grad([(0.0, hx("#EFE2C6")), (0.5, hx("#DFD0AC")), (1.0, hx("#CABA92"))])
    lay = cv.layer((0, 0, 1080, 1920))
    for (x0, y0, x1, y1, r) in [(46, 46, 1034, 1874, 34), (62, 62, 1018, 1858, 26)]:
        lay.d.rounded_rectangle(lay._b((x0, y0, x1, y1)), radius=r * lay.R,
                                outline=hx("#8A7850") + (165,), width=max(2, int(4 * lay.R)))
    for (cx_, cy_) in [(90, 90), (990, 90), (90, 1830), (990, 1830)]:
        lay.ell((cx_ - 11, cy_ - 11, cx_ + 11, cy_ + 11), hx("#8A7850"))
    lay.wobble(amp=1.0, seed=89)
    cv.paste(lay)
    sundial(cv, 540, 1830, w=140, seed=31)


PLATES = {"title": title_bg, "moral": moral_bg}
for _i in range(1, 28):
    PLATES[f"s{_i:02d}"] = (lambda i: (lambda cv: EK.draw_scene(cv, PLAN[i - 1])))(_i)
ORDER = ["title"] + [f"s{i:02d}" for i in range(1, 28)] + ["moral"]
LOOK_FOR = {"title": "amber", "moral": None}
for _i in range(1, 28):
    LOOK_FOR[f"s{_i:02d}"] = "amber" if _i <= 9 else ("dust" if _i <= 18 else "dawn")


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/downloads/kids-pipeline/episodes/ep22/images")
    ap.add_argument("--R", type=float, default=1.0)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    names = a.only.split(",") if a.only else ORDER
    for i, n in enumerate(names):
        cv = Canvas(R=a.R, seed=i + 221)
        PLATES[n](cv)
        EK.save_plate(cv, f"{a.out}/{n}.png", look=LOOK_FOR.get(n), vig=0.32, scrim=0.36)
        print("wrote", n, flush=True)


if __name__ == "__main__":
    main()
