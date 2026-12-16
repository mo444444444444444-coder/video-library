#!/usr/bin/env python3
"""scenes_ep19.py - «بابُ العِلم» (حكايات القرية ١٩) - 29 plates.

Act 1 (1-9)   الكُتّاب والمُعَلِّم       kuttab (new)    grade dust
Act 2 (10-18) تحت الشَّجَرَة           shadetree (new) grade green
Act 3 (19-27) المَغرب والسِّراج        sunset_bench (new) grade dusk
"""
import math
import random

import episode_kit as EK
import figures as F
import props as P
import scene_kit as K
import scenes_ep03 as E3
from paperart import Canvas, hx, mix, shade

WOOD = hx("#A87B4E")
WOOD_D = hx("#8A6238")


def books(cv, spots, seed=5):
    lay = cv.layer((0, 0, 1080, 1920))
    for (bx, by, bs, col) in spots:
        lay.rr((bx - 26 * bs, by - 20 * bs, bx + 26 * bs, by + 20 * bs), 4, col)
        lay.rr((bx - 26 * bs, by - 4 * bs, bx + 26 * bs, by + 2 * bs), 3, hx("#E8DCC0"))
    lay.wobble(amp=0.9, seed=seed)
    cv.paste(lay)


def kuttab(cv, sun_x=800, sun_y=420, sun_r=80, seed=3):
    cv.fill_grad([(0.0, hx("#EBD9BC")), (0.4, hx("#F2E3C8")), (0.72, hx("#F7EDD8")), (1.0, hx("#E6D2AE"))])
    lay = cv.layer((0, 0, 1080, 1400))
    lay.rr((0, 0, 1080, 1400), 0, hx("#E3CBA6"))
    # arched windows
    for wx in (150, 760):
        lay.rr((wx, 380, wx + 190, 760), 10, hx("#B0854F"))
        lay.ell((wx + 10, 340, wx + 180, 470), hx("#B0854F"))
        lay.rr((wx + 14, 394, wx + 176, 746), 6, hx("#F6E2B4"))
        lay.ell((wx + 24, 356, wx + 166, 464), hx("#F6E2B4"))
        lay.rr((wx + 90, 356, wx + 98, 746), 4, hx("#B0854F"))
        lay.rr((wx + 14, 560, wx + 176, 568), 4, hx("#B0854F"))
    # low table with books
    lay.rr((120, 900, 400, 960), 8, WOOD)
    lay.rr((120, 1040, 400, 1090), 8, WOOD)
    for (bx, by, bs, col) in [(170, 880, 0.8, hx("#8E5B3C")), (240, 878, 0.75, hx("#5F7A6A")),
                              (320, 880, 0.8, hx("#9C6B4A")), (190, 1020, 0.8, hx("#5F7A6A")),
                              (280, 1022, 0.75, hx("#8E5B3C"))]:
        lay.rr((bx - 26 * bs, by - 20 * bs, bx + 26 * bs, by + 20 * bs), 4, col)
    lay.capsule((560, 300), (560, 420), 4, hx("#8E6238"))
    lay.rr((520, 420, 600, 520), 8, hx("#D8B45E"))
    lay.rr((536, 436, 584, 504), 4, hx("#F6E2B4"))
    lay.rr((320, 1240, 780, 1300), 10, WOOD)
    lay.rr((360, 1300, 388, 1400), 8, WOOD_D)
    lay.rr((712, 1300, 740, 1400), 8, WOOD_D)
    lay.wobble(amp=1.3, seed=41)
    cv.paste(lay, shadow=dict(dx=8, dy=12, blur=16, alpha=65))
    P.ground(cv, 1400, hx("#D9BC90"), amp=9, seed=43)
    books(cv, [(430, 1210, 0.9, hx("#8E5B3C")), (520, 1212, 0.85, hx("#5F7A6A")),
               (610, 1210, 0.9, hx("#9C6B4A"))], seed=45)
    P.basket(cv, 900, 1650, 120, 86, hx("#B8844E"), hx("#E2B46C"))
    return dict(ground=1650)


def shadetree(cv, sun_x=790, sun_y=420, sun_r=92, seed=7):
    cv.fill_grad([(0.0, hx("#DCEBCE")), (0.36, hx("#E9F0D2")), (0.7, hx("#F5EBCA")), (1.0, hx("#E7D6AE"))])
    P.sun(cv, sun_x, sun_y, sun_r, (252, 212, 138), glow=0.9)
    P.hills(cv, (-30, 1000, 1120, 1150), hx("#A9C086"), amp=20, seed=8)
    P.house(cv, 860, 1240, 240, 220, hx("#DFBE92"), hx("#AD7B52"), seed=9)
    P.ground(cv, 1230, hx("#BACC90"), amp=12, seed=10)
    P.ground(cv, 1410, hx("#CDB383"), amp=10, seed=11)
    # big shady tree
    lay = cv.layer((120, 300, 760, 1400))
    lay.poly([(412, 1360), (478, 1360), (462, 760), (430, 760)], hx("#6E5136"))
    lay.poly([(440, 900), (466, 906), (566, 792), (534, 780)], hx("#6E5136"))
    lay.poly([(444, 968), (416, 974), (322, 866), (352, 852)], hx("#6E5136"))
    lay.poly([(452, 840), (474, 846), (528, 764), (504, 754)], hx("#7A5B3C"))
    for (cx_, cy_, cr) in [(360, 640, 190), (560, 600, 210), (450, 500, 200), (250, 560, 150)]:
        lay.ell((cx_ - cr, cy_ - cr * 0.8, cx_ + cr, cy_ + cr * 0.8), hx("#5C8C57"))
    for (cx_, cy_, cr) in [(400, 560, 120), (520, 660, 110)]:
        lay.ell((cx_ - cr, cy_ - cr * 0.8, cx_ + cr, cy_ + cr * 0.8), hx("#6E9C60"))
    lay.wobble(amp=1.6, seed=13)
    cv.paste(lay, shadow=dict(dx=8, dy=14, blur=18, alpha=60))
    # rug under the tree
    lay = cv.layer((380, 1400, 1000, 1560))
    lay.ell((400, 1420, 980, 1550), hx("#C88A62"))
    lay.ell((450, 1440, 930, 1530), hx("#D9A87C"))
    lay.wobble(amp=1.4, seed=17)
    cv.paste(lay)
    for (gx, gs) in [(200, 0.85), (700, 0.7), (980, 0.8)]:
        E3.grass(cv, gx, 1660, gs, seed=int(gx) % 89)
    return dict(ground=1650)


def sunset_bench(cv, sun_x=820, sun_y=560, sun_r=96, seed=15):
    cv.fill_grad([(0.0, hx("#F4C7A6")), (0.34, hx("#F7D7B4")), (0.68, hx("#F6E4C6")), (1.0, hx("#E4CBA6"))])
    P.sun(cv, sun_x, sun_y, sun_r, (248, 166, 108), glow=0.85)
    P.hills(cv, (-30, 1010, 1110, 1160), hx("#B9BC8C"), amp=18, seed=16)
    P.house(cv, 140, 1250, 250, 220, hx("#DDBB90"), hx("#A87752"), seed=17)
    P.palm(cv, 960, 1310, 430, hx("#6E5136"), hx("#4F8258"), seed=18)
    P.ground(cv, 1260, hx("#CFB78E"), amp=10, seed=19)
    P.ground(cv, 1430, hx("#BFA279"), amp=9, seed=20)
    # wooden bench
    lay = cv.layer((300, 1330, 780, 1560))
    lay.rr((320, 1390, 760, 1424), 10, WOOD)
    lay.rr((340, 1424, 366, 1540), 8, WOOD_D)
    lay.rr((714, 1424, 740, 1540), 8, WOOD_D)
    lay.rr((320, 1330, 760, 1362), 10, hx("#B58B58"))
    lay.rr((352, 1362, 372, 1400), 6, WOOD_D)
    lay.rr((708, 1362, 728, 1400), 6, WOOD_D)
    lay.wobble(amp=1.2, seed=21)
    cv.paste(lay, shadow=dict(dx=6, dy=10, blur=14, alpha=60))
    # lantern on the wall
    P.lantern(cv, 300, 1180, 0.9)
    for (gx, gs) in [(220, 0.8), (640, 0.65), (990, 0.8)]:
        E3.grass(cv, gx, 1660, gs, seed=int(gx) % 83)
    P.basket(cv, 880, 1650, 120, 86, hx("#B8844E"), hx("#E2B46C"))
    return dict(ground=1650)


EK.DECOR["kuttab"] = kuttab
EK.DECOR["shadetree"] = shadetree
EK.DECOR["bench"] = sunset_bench
KT = lambda **kw: ("kuttab", dict(kw))
ST = lambda **kw: ("shadetree", dict(kw))
BN = lambda **kw: ("bench", dict(kw))


def A(kind, x, y, s, preset="stand", **kw):
    d = EK.pose(preset)
    d.update(kw)
    return (kind, x, y, s, d)


def teacher(cv, x, y, s=1.62, **kw):
    EK.elder(cv, x, y, s=s, dress="#DCE0CE", hair=(150, 148, 142), skin=(172, 120, 82), **kw)


def mother(cv, x, y, s=1.6, **kw):
    EK.elder(cv, x, y, s=s, dress="#D8AA8C", hair=(58, 46, 38), skin=(198, 142, 100), **kw)


def friend(cv, x, y, s=1.5, **kw):
    EK.elder(cv, x, y, s=s, dress="#CFE0D2", hair=(46, 34, 28), skin=(196, 138, 96), **kw)


def smallboy(cv, x, y, s=1.3, **kw):
    EK.elder(cv, x, y, s=s, dress="#E6D8B8", hair=(48, 36, 28), skin=(202, 148, 106), **kw)


EK.FIG["teacher"] = teacher
EK.FIG["mother"] = mother
EK.FIG["friend"] = friend
EK.FIG["smallboy"] = smallboy

PLAN = [
    dict(decor=KT(), actors=[A("boy", 520, 1650, 1.56, "ask", expr="happy")]),
    dict(decor=KT(), actors=[A("boy", 400, 1650, 1.52, "ask", expr="happy"),
         A("mother", 720, 1650, 1.58, "rest", expr="happy", flip=True)]),
    dict(decor=KT(), actors=[A("mother", 520, 1650, 1.6, "talk", expr="happy")]),
    dict(decor=KT(), actors=[A("boy", 400, 1650, 1.52, "ask", expr="happy"),
         A("teacher", 720, 1650, 1.6, "rest", expr="happy", flip=True)]),
    dict(decor=KT(), actors=[A("teacher", 520, 1650, 1.6, "give", expr="happy")]),
    dict(decor=KT(), actors=[A("boy", 520, 1650, 1.54, "hold", expr="worried")]),
    dict(decor=KT(), actors=[A("boy", 520, 1650, 1.54, "sad", expr="sad")]),
    dict(decor=ST(), actors=[A("boy", 400, 1650, 1.5, "walk", expr="surprise"),
         A("friend", 720, 1650, 1.52, "down", expr="happy", flip=True)]),
    dict(decor=ST(), actors=[A("friend", 520, 1650, 1.56, "talk", expr="happy")]),
    # act 2 - reading together
    dict(decor=ST(), actors=[A("boy", 520, 1650, 1.54, "ask", expr="surprise")]),
    dict(decor=ST(), actors=[A("friend", 520, 1650, 1.56, "open", expr="happy")]),
    dict(decor=ST(), actors=[A("boy", 400, 1650, 1.5, "down", expr="happy"),
         A("friend", 700, 1650, 1.52, "down", expr="happy", flip=True)]),
    dict(decor=ST(), actors=[A("boy", 520, 1650, 1.54, "down", expr="happy")]),
    dict(decor=ST(), actors=[A("boy", 520, 1650, 1.56, "lift", expr="grin")]),
    dict(decor=ST(), actors=[A("boy", 400, 1650, 1.52, "point", expr="grin"),
         A("mother", 720, 1650, 1.58, "rest", expr="happy", flip=True)]),
    dict(decor=ST(), actors=[A("mother", 520, 1650, 1.6, "open", expr="grin")]),
    dict(decor=KT(), actors=[A("teacher", 400, 1650, 1.6, "ask", expr="happy"),
         A("boy", 720, 1650, 1.48, "rest", expr="happy", flip=True)]),
    dict(decor=KT(), actors=[A("boy", 520, 1650, 1.56, "ask", expr="happy")]),
    # act 3 - bench at sunset
    dict(decor=BN(), actors=[A("teacher", 400, 1650, 1.6, "rest", expr="happy"),
         A("boy", 720, 1650, 1.48, "talk", expr="happy", flip=True)]),
    dict(decor=BN(), actors=[A("boy", 520, 1650, 1.54, "talk", expr="happy")]),
    dict(decor=BN(), actors=[A("teacher", 520, 1650, 1.6, "open", expr="happy")]),
    dict(decor=BN(), actors=[A("boy", 400, 1650, 1.52, "walk", expr="happy"),
         A("friend", 720, 1650, 1.5, "rest", expr="happy", flip=True)]),
    dict(decor=BN(), actors=[A("boy", 360, 1650, 1.5, "point", expr="happy"),
         A("friend", 640, 1650, 1.48, "rest", expr="surprise", flip=True),
         A("smallboy", 880, 1650, 1.3, "rest", expr="sad", flip=True)]),
    dict(decor=BN(), actors=[A("boy", 400, 1650, 1.52, "open", expr="happy"),
         A("smallboy", 760, 1650, 1.34, "rest", expr="happy", flip=True)]),
    dict(decor=BN(), actors=[A("boy", 340, 1650, 1.48, "down", expr="happy"),
         A("friend", 620, 1650, 1.46, "down", expr="happy"),
         A("smallboy", 880, 1650, 1.3, "down", expr="happy", flip=True)]),
    dict(decor=BN(), actors=[A("friend", 400, 1650, 1.5, "lift", expr="grin"),
         A("smallboy", 700, 1650, 1.34, "joy", expr="grin", flip=True)]),
    dict(decor=BN(), actors=[A("boy", 520, 1650, 1.56, "joy", expr="grin")]),
]


def title_bg(cv):
    shadetree(cv)
    F.boy(cv, 440, 1650, s=1.54, expr="happy", **EK.pose("open"))
    books(cv, [(700, 1600, 1.0, hx("#8E5B3C")), (800, 1610, 0.85, hx("#5F7A6A"))], seed=31)


def moral_bg(cv):
    cv.fill_grad([(0.0, hx("#E9DFC4")), (0.55, hx("#DED2AC")), (1.0, hx("#C9BB92"))])
    lay = cv.layer((0, 0, 1080, 1920))
    for (x0, y0, x1, y1, r) in [(46, 46, 1034, 1874, 34), (62, 62, 1018, 1858, 26)]:
        lay.d.rounded_rectangle(lay._b((x0, y0, x1, y1)), radius=r * lay.R,
                                outline=hx("#8A7848") + (160,), width=max(2, int(4 * lay.R)))
    for (cx_, cy_) in [(90, 90), (990, 90), (90, 1830), (990, 1830)]:
        lay.ell((cx_ - 11, cy_ - 11, cx_ + 11, cy_ + 11), hx("#8A7848"))
    lay.wobble(amp=1.0, seed=79)
    cv.paste(lay)
    books(cv, [(320, 1850, 1.1, hx("#8E5B3C")), (760, 1856, 0.9, hx("#5F7A6A"))], seed=33)


PLATES = {"title": title_bg, "moral": moral_bg}
for _i in range(1, 28):
    PLATES[f"s{_i:02d}"] = (lambda i: (lambda cv: EK.draw_scene(cv, PLAN[i - 1])))(_i)
ORDER = ["title"] + [f"s{i:02d}" for i in range(1, 28)] + ["moral"]
LOOK_FOR = {"title": "green", "moral": None}
for _i in range(1, 28):
    LOOK_FOR[f"s{_i:02d}"] = "dust" if _i <= 9 else ("green" if _i <= 18 else "dusk")


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/downloads/kids-pipeline/episodes/ep19/images")
    ap.add_argument("--R", type=float, default=1.0)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    names = a.only.split(",") if a.only else ORDER
    for i, n in enumerate(names):
        cv = Canvas(R=a.R, seed=i + 191)
        PLATES[n](cv)
        EK.save_plate(cv, f"{a.out}/{n}.png", look=LOOK_FOR.get(n), vig=0.30, scrim=0.34)
        print("wrote", n, flush=True)


if __name__ == "__main__":
    main()
