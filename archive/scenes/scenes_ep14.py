#!/usr/bin/env python3
"""scenes_ep14.py - «الكيسُ الَّذي وَجَدتُه» (حكايات القرية ١٤) - 29 plates.

Act 1 (1-9)   حقل الجار والطريق      farm_yard (new)   grade green
Act 2 (10-18) زُقاق الدكاكين          lane (new)        grade dust
Act 3 (19-27) فناء البيت عند المغرب   courtyard (new)   grade dusk
"""
import math

import episode_kit as EK
import figures as F
import props as P
import scene_kit as K
import scenes_ep03 as E3
from paperart import Canvas, hx, mix, shade

SOIL = hx("#CFA97A")
SOIL_D = hx("#B98F60")


def well(cv, x, y, r=110):
    lay = cv.layer((x - r * 2, y - r * 3, x + r * 2, y + r))
    lay.ell((x - r, y - r * 0.5, x + r, y + r * 0.4), hx("#9E9686"))
    lay.ell((x - r * 0.78, y - r * 0.44, x + r * 0.78, y + r * 0.2), hx("#6E6759"))
    lay.rr((x - r * 1.05, y - r * 1.5, x - r * 0.85, y - r * 0.2), 8, hx("#8C6A46"))
    lay.rr((x + r * 0.85, y - r * 1.5, x + r * 1.05, y - r * 0.2), 8, hx("#8C6A46"))
    lay.rr((x - r * 1.2, y - r * 1.62, x + r * 1.2, y - r * 1.44), 9, hx("#A6794C"))
    lay.capsule((x, y - r * 1.44), (x, y - r * 0.9), 5, hx("#C9B48C"))
    lay.wobble(amp=1.5, seed=61)
    cv.paste(lay, shadow=dict(dx=6, dy=10, blur=14, alpha=60))


def farm_yard(cv, sun_x=760, sun_y=420, sun_r=96, seed=5):
    cv.fill_grad([(0.0, hx("#DCEBC6")), (0.4, hx("#EDF0CE")), (0.72, hx("#F6E6BE")), (1.0, hx("#EEDCB0"))])
    P.sun(cv, sun_x, sun_y, sun_r, (252, 216, 140), glow=0.9)
    P.hills(cv, (-30, 1000, 1120, 1150), hx("#A9C08A"), amp=22, seed=3)
    P.house(cv, 190, 1210, 300, 250, hx("#E3C79B"), hx("#A87450"), seed=4)
    P.palm(cv, 980, 1270, 430, hx("#6E5136"), hx("#5B8F5C"), seed=3)
    P.ground(cv, 1220, hx("#B9C98C"), amp=12, seed=9)
    P.ground(cv, 1400, SOIL, amp=10, seed=17)
    well(cv, 830, 1450, 104)
    P.basket(cv, 210, 1640, 140, 96, hx("#B8844E"), hx("#E2B46C"))
    lay = cv.layer((380, 1420, 620, 1560))
    lay.rr((396, 1470, 600, 1540), 10, hx("#A87B4E"))
    lay.rr((404, 1440, 590, 1486), 10, hx("#C79A63"))
    lay.wobble(amp=1.2, seed=43)
    cv.paste(lay, shadow=dict(dx=6, dy=10, blur=12, alpha=60))
    for (gx, gs) in [(320, 0.9), (470, 0.7), (960, 0.85), (700, 0.6)]:
        E3.grass(cv, gx, 1660, gs, seed=int(gx) % 97)
    return dict(ground=1650)


def lane(cv, sun_x=840, sun_y=470, seed=7):
    cv.fill_grad([(0.0, hx("#E9CFAE")), (0.36, hx("#F2DCB8")), (0.7, hx("#F6E4C4")), (1.0, hx("#E3C9A2"))])
    lay = cv.layer((0, 0, 1080, 1500))
    lay.poly([(0, 0), (300, 0), (300, 1500), (0, 1500)], hx("#D9B98C"))
    lay.poly([(780, 0), (1080, 0), (1080, 1500), (780, 1500)], hx("#CFAC7C"))
    lay.rr((150, 300, 300, 1500), 0, hx("#C09A6C"))
    lay.rr((780, 260, 930, 1500), 0, hx("#B98F60"))
    for k in range(5):
        lay.rr((160, 380 + k * 240, 296, 460 + k * 240), 6, hx("#A88055") + (90,))
        lay.rr((786, 340 + k * 240, 922, 420 + k * 240), 6, hx("#A88055") + (80,))
    lay.wobble(amp=1.4, seed=71)
    cv.paste(lay)
    # shop front in the alley
    lay = cv.layer((340, 420, 760, 1520))
    lay.rr((348, 470, 752, 1500), 10, hx("#B98A58"))
    lay.rr((366, 500, 734, 1490), 6, hx("#8E6238"))
    lay.poly([(330, 470), (770, 470), (742, 386), (358, 386)], hx("#D9C7A2"))
    for k in range(6):
        lay.poly([(352 + k * 72, 388), (392 + k * 72, 388), (382 + k * 72, 468), (342 + k * 72, 468)],
                 hx("#C7A87E") if k % 2 == 0 else hx("#E4D6B4"))
    lay.rr((400, 620, 700, 640), 6, hx("#7A5330"))
    lay.rr((400, 900, 700, 920), 6, hx("#7A5330"))
    for i, cx in enumerate((440, 540, 640)):
        lay.ell((cx - 34, 940, cx + 34, 1000), hx("#C9A06A"))
        lay.ell((cx - 34, 820, cx + 34, 880), hx("#D2AC78"))
    lay.wobble(amp=1.3, seed=77)
    cv.paste(lay, shadow=dict(dx=8, dy=12, blur=16, alpha=70))
    P.ground(cv, 1300, hx("#D8BE96"), amp=10, seed=21)
    P.ground(cv, 1470, hx("#C7A87E"), amp=9, seed=23)
    P.basket(cv, 930, 1620, 120, 86, hx("#B8844E"), hx("#E2B46C"))
    lay = cv.layer((150, 1400, 330, 1560))
    lay.rr((166, 1450, 314, 1540), 10, hx("#A87B4E"))
    lay.rr((174, 1414, 306, 1456), 10, hx("#C79A63"))
    lay.wobble(amp=1.1, seed=51)
    cv.paste(lay, shadow=dict(dx=6, dy=10, blur=12, alpha=55))
    return dict(ground=1640)


def courtyard(cv, sun_x=880, sun_y=520, sun_r=80, seed=11):
    cv.fill_grad([(0.0, hx("#F3C7AE")), (0.34, hx("#F8D9BC")), (0.68, hx("#F6E3C8")), (1.0, hx("#E7C9A8"))])
    P.sun(cv, sun_x, sun_y, sun_r, (250, 176, 120), glow=0.8)
    lay = cv.layer((0, 380, 1080, 1300))
    lay.rr((60, 470, 700, 1290), 8, hx("#E4C49A"))
    lay.poly([(40, 470), (720, 470), (700, 392), (60, 392)], hx("#B98A58"))
    lay.rr((140, 640, 340, 1290), 6, hx("#9A6B40"))
    lay.rr((156, 656, 324, 1290), 4, hx("#7C5230"))
    lay.rr((430, 620, 640, 830), 6, hx("#8E6238"))
    lay.rr((446, 636, 624, 814), 4, hx("#F6DCA8"))
    lay.rr((530, 636, 538, 814), 3, hx("#8E6238"))
    lay.rr((446, 720, 624, 728), 3, hx("#8E6238"))
    lay.rr((60, 1250, 700, 1300), 6, hx("#CBAE84"))
    lay.wobble(amp=1.4, seed=83)
    cv.paste(lay, shadow=dict(dx=8, dy=12, blur=18, alpha=70))
    P.palm(cv, 900, 1320, 440, hx("#6E5136"), hx("#4F8258"), seed=6)
    P.ground(cv, 1300, hx("#D3B78E"), amp=11, seed=13)
    P.ground(cv, 1470, hx("#C2A277"), amp=9, seed=19)
    lay = cv.layer((240, 1440, 640, 1560))
    lay.rr((258, 1478, 622, 1528), 10, hx("#A87B4E"))
    lay.rr((272, 1450, 340, 1520), 8, hx("#B98A58"))
    lay.rr((540, 1450, 608, 1520), 8, hx("#B98A58"))
    lay.wobble(amp=1.2, seed=87)
    cv.paste(lay, shadow=dict(dx=6, dy=10, blur=12, alpha=60))
    P.basket(cv, 820, 1640, 130, 92, hx("#B8844E"), hx("#E2B46C"))
    for (gx, gs) in [(160, 0.8), (700, 0.7), (990, 0.85)]:
        E3.grass(cv, gx, 1660, gs, seed=int(gx) % 89)
    return dict(ground=1650)


EK.DECOR["farm"] = farm_yard
EK.DECOR["lane"] = lane
EK.DECOR["yard"] = courtyard
FM = lambda **kw: ("farm", dict(kw))
LN = lambda **kw: ("lane", dict(kw))
YD = lambda **kw: ("yard", dict(kw))


def A(kind, x, y, s, preset="stand", **kw):
    d = EK.pose(preset)
    d.update(kw)
    return (kind, x, y, s, d)


def mother(cv, x, y, s=1.6, **kw):
    EK.elder(cv, x, y, s=s, dress="#D9A98E", hair=(58, 46, 38), skin=(196, 140, 98), **kw)


def shop(cv, x, y, s=1.58, **kw):
    EK.elder(cv, x, y, s=s, dress="#DCE3D2", hair=(178, 176, 170), skin=(166, 116, 78), **kw)


EK.FIG["mother"] = mother
EK.FIG["shop"] = shop

PLAN = [
    dict(decor=FM(), actors=[A("boy", 420, 1650, 1.56, "walk", expr="happy")]),
    dict(decor=FM(), actors=[A("boy", 480, 1650, 1.54, "rest", expr="surprise")],
         props=[("bread", (700, 1560, 0.8))]),
    dict(decor=FM(), actors=[A("boy", 520, 1650, 1.56, "hold", expr="shock")]),
    dict(decor=FM(), actors=[A("boy", 520, 1650, 1.56, "think", expr="happy")]),
    dict(decor=FM(), actors=[A("boy", 520, 1650, 1.56, "ask", expr="worried")]),
    dict(decor=FM(), actors=[A("boy", 400, 1650, 1.54, "walk", expr="worried"),
         A("girl", 740, 1640, 1.5, "rest", expr="happy", flip=True)]),
    dict(decor=FM(), actors=[A("boy", 520, 1650, 1.56, "rest", expr="worried")]),
    dict(decor=FM(), actors=[A("girl", 400, 1640, 1.52, "ask", expr="worried"),
         A("boy", 720, 1650, 1.48, "rest", expr="scared", flip=True)]),
    dict(decor=FM(), actors=[A("boy", 520, 1650, 1.56, "hold", expr="sorry")]),
    # act 2 - lane
    dict(decor=LN(), actors=[A("boy", 420, 1640, 1.54, "walk", expr="worried")]),
    dict(decor=LN(), actors=[A("shop", 560, 1630, 1.58, "down", expr="sad")]),
    dict(decor=LN(), actors=[A("shop", 520, 1630, 1.58, "open", expr="sad")]),
    dict(decor=LN(), actors=[A("boy", 480, 1640, 1.56, "rest", expr="scared"),
         A("shop", 800, 1630, 1.5, "rest", expr="sad", flip=True)]),
    dict(decor=LN(), actors=[A("shop", 520, 1630, 1.6, "ask", expr="worried")]),
    dict(decor=LN(), actors=[A("boy", 520, 1640, 1.56, "think", expr="sorry")]),
    dict(decor=LN(), actors=[A("boy", 420, 1640, 1.54, "give", expr="sorry"),
         A("shop", 700, 1630, 1.56, "take", expr="surprise", flip=True)]),
    dict(decor=LN(), actors=[A("shop", 400, 1630, 1.58, "joy", expr="grin"),
         A("boy", 720, 1640, 1.48, "rest", expr="sorry", flip=True)]),
    dict(decor=LN(), actors=[A("boy", 520, 1640, 1.56, "rest", expr="sorry")]),
    # act 3 - courtyard at dusk
    dict(decor=YD(), actors=[A("boy", 400, 1650, 1.54, "walk", expr="happy"),
         A("mother", 720, 1640, 1.62, "rest", expr="happy", flip=True)]),
    dict(decor=YD(), actors=[A("mother", 520, 1640, 1.62, "ask", expr="happy")]),
    dict(decor=YD(), actors=[A("boy", 420, 1650, 1.54, "talk", expr="happy"),
         A("mother", 720, 1640, 1.58, "rest", expr="happy", flip=True)]),
    dict(decor=YD(), actors=[A("mother", 520, 1640, 1.62, "open", expr="grin")]),
    dict(decor=YD(sun_x=900, sun_y=560), actors=[A("shop", 400, 1640, 1.58, "walk", expr="happy"),
         A("boy", 720, 1650, 1.48, "rest", expr="surprise", flip=True)]),
    dict(decor=YD(sun_x=900, sun_y=560), actors=[A("shop", 400, 1640, 1.58, "give", expr="happy"),
         A("boy", 720, 1650, 1.48, "take", expr="happy", flip=True)],
         props=[("bread", (560, 1550, 0.9))]),
    dict(decor=YD(sun_x=900, sun_y=560), actors=[A("shop", 400, 1640, 1.58, "lift", expr="grin"),
         A("boy", 720, 1650, 1.48, "rest", expr="happy", flip=True)]),
    dict(decor=YD(sun_x=900, sun_y=560), actors=[A("boy", 520, 1650, 1.58, "hold", expr="happy")]),
    dict(decor=YD(sun_x=900, sun_y=560), actors=[A("boy", 420, 1650, 1.54, "joy", expr="grin"),
         A("mother", 720, 1640, 1.58, "joy", expr="grin", flip=True)]),
]


def title_bg(cv):
    farm_yard(cv)
    F.boy(cv, 420, 1650, s=1.56, expr="happy", **EK.pose("hold"))
    EK.bread(cv, 640, 1560, 0.9)


def moral_bg(cv):
    cv.fill_grad([(0.0, hx("#EFD8BC")), (0.55, hx("#E2C6A4")), (1.0, hx("#CFB189"))])
    lay = cv.layer((0, 0, 1080, 1920))
    for (x0, y0, x1, y1, r) in [(46, 46, 1034, 1874, 34), (62, 62, 1018, 1858, 26)]:
        lay.d.rounded_rectangle(lay._b((x0, y0, x1, y1)), radius=r * lay.R,
                                outline=hx("#9C7B4C") + (160,), width=max(2, int(4 * lay.R)))
    for (cx_, cy_) in [(90, 90), (990, 90), (90, 1830), (990, 1830)]:
        lay.ell((cx_ - 11, cy_ - 11, cx_ + 11, cy_ + 11), hx("#9C7B4C"))
    lay.wobble(amp=1.0, seed=59)
    cv.paste(lay)
    P.basket(cv, 300, 1860, 140, 96, hx("#B8844E"), hx("#E2B46C"))
    P.basket(cv, 760, 1870, 110, 78, hx("#B8844E"), hx("#E2B46C"))


PLATES = {"title": title_bg, "moral": moral_bg}
for _i in range(1, 28):
    PLATES[f"s{_i:02d}"] = (lambda i: (lambda cv: EK.draw_scene(cv, PLAN[i - 1])))(_i)
ORDER = ["title"] + [f"s{i:02d}" for i in range(1, 28)] + ["moral"]
LOOK_FOR = {"title": "green", "moral": None}
for _i in range(1, 28):
    LOOK_FOR[f"s{_i:02d}"] = "green" if _i <= 9 else ("dust" if _i <= 18 else "dusk")


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/downloads/kids-pipeline/episodes/ep14/images")
    ap.add_argument("--R", type=float, default=1.0)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    names = a.only.split(",") if a.only else ORDER
    for i, n in enumerate(names):
        cv = Canvas(R=a.R, seed=i + 141)
        PLATES[n](cv)
        EK.save_plate(cv, f"{a.out}/{n}.png", look=LOOK_FOR.get(n), vig=0.30, scrim=0.34)
        print("wrote", n, flush=True)


if __name__ == "__main__":
    main()
