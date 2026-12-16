#!/usr/bin/env python3
"""scenes_ep18.py - «قِدرُ الصَّبر» (حكايات القرية ١٨) - 29 plates.

Act 1 (1-9)   وَرشَة الفَخّار          workshop (new)   grade amber
Act 2 (10-18) حَوش تَجفيف القِدَر      clayyard (new)   grade dust
Act 3 (19-27) باب الفُرن في الصَّباح   kilnyard (new)   grade dawn
"""
import math
import random

import episode_kit as EK
import figures as F
import props as P
import scene_kit as K
import scenes_ep03 as E3
from paperart import Canvas, hx, mix, shade

CLAY = hx("#B4713F")
CLAY_D = hx("#94582F")


def pots(cv, spots, seed=5):
    lay = cv.layer((0, 0, 1080, 1920))
    for (px, py, ps, col) in spots:
        lay.ell((px - 34 * ps, py - 44 * ps, px + 34 * ps, py + 44 * ps), col)
        lay.rr((px - 14 * ps, py - 62 * ps, px + 14 * ps, py - 34 * ps), 6, col)
        lay.ell((px - 22 * ps, py - 30 * ps, px + 22 * ps, py + 10 * ps), hx("#C98A55") + (140,))
    lay.wobble(amp=1.2, seed=seed)
    cv.paste(lay)


def workshop(cv, sun_x=800, sun_y=420, sun_r=80, seed=3):
    cv.fill_grad([(0.0, hx("#EBD3B0")), (0.4, hx("#F3DFBE")), (0.72, hx("#F7E9CC")), (1.0, hx("#E7CFA8"))])
    lay = cv.layer((0, 0, 1080, 1400))
    lay.rr((0, 0, 1080, 1400), 0, hx("#E4C79C"))
    lay.rr((60, 380, 420, 560), 8, hx("#C79A63"))
    lay.rr((76, 396, 404, 544), 6, hx("#B0854F"))
    for k in range(3):
        lay.rr((96, 410 + k * 46, 384, 440 + k * 46), 4, hx("#9E7542"))
    lay.rr((620, 240, 980, 330), 8, hx("#C79A63"))
    lay.rr((700, 560, 940, 840), 10, hx("#A87B4E"))
    lay.rr((714, 574, 926, 826), 6, hx("#F6DCA8"))
    lay.rr((816, 574, 824, 826), 4, hx("#A87B4E"))
    lay.rr((714, 694, 926, 702), 4, hx("#A87B4E"))
    for (hx_, hy_) in [(620, 380), (700, 400), (780, 372)]:
        lay.capsule((hx_, 300), (hx_, hy_ - 40), 3, hx("#8E6238"))
        lay.ell((hx_ - 22, hy_ - 44, hx_ + 22, hy_ + 20), hx("#B4713F"))
    lay.wobble(amp=1.4, seed=41)
    cv.paste(lay)
    # kiln arch on the left
    lay = cv.layer((40, 700, 360, 1300))
    lay.rr((60, 760, 340, 1290), 12, hx("#A9855C"))
    lay.ell((110, 900, 290, 1240), hx("#6B4A2E"))
    lay.ell((140, 960, 260, 1220), hx("#3E2A1C"))
    lay.ell((168, 1050, 232, 1130), hx("#C4703A"))
    lay.wobble(amp=1.5, seed=43)
    cv.paste(lay, shadow=dict(dx=8, dy=12, blur=16, alpha=70))
    P.ground(cv, 1290, hx("#D9B98E"), amp=10, seed=45)
    P.ground(cv, 1440, hx("#C9A87C"), amp=9, seed=47)
    # work table with clay
    lay = cv.layer((420, 1330, 860, 1560))
    lay.rr((436, 1400, 844, 1444), 10, hx("#A87B4E"))
    lay.rr((470, 1444, 494, 1540), 8, hx("#8E6238"))
    lay.rr((786, 1444, 810, 1540), 8, hx("#8E6238"))
    lay.wobble(amp=1.2, seed=49)
    cv.paste(lay, shadow=dict(dx=6, dy=10, blur=12, alpha=60))
    pots(cv, [(520, 1390, 0.6, CLAY), (700, 1388, 0.7, CLAY_D), (900, 1480, 0.9, CLAY)], seed=51)
    P.basket(cv, 240, 1650, 120, 86, hx("#B8844E"), hx("#E2B46C"))
    return dict(ground=1650)


def clayyard(cv, sun_x=790, sun_y=420, sun_r=92, seed=7):
    cv.fill_grad([(0.0, hx("#F0D3AE")), (0.36, hx("#F6E1BE")), (0.7, hx("#F8ECD2")), (1.0, hx("#EBD2AC"))])
    P.sun(cv, sun_x, sun_y, sun_r, (250, 198, 128), glow=0.9)
    P.hills(cv, (-30, 1000, 1110, 1150), hx("#C3C495"), amp=18, seed=8)
    P.house(cv, 620, 1230, 320, 260, hx("#E0BE94"), hx("#AE7C52"), seed=9)
    P.palm(cv, 150, 1290, 400, hx("#6E5136"), hx("#56875F"), seed=10)
    P.ground(cv, 1230, hx("#D5B98C"), amp=11, seed=11)
    P.ground(cv, 1410, hx("#C4A576"), amp=9, seed=12)
    # drying racks
    for (rx, ry) in [(260, 1480), (760, 1500)]:
        lay = cv.layer((rx - 200, ry - 200, rx + 200, ry + 60))
        lay.rr((rx - 180, ry - 150, rx - 168, ry + 40), 5, hx("#9A7248"))
        lay.rr((rx + 168, ry - 150, rx + 180, ry + 40), 5, hx("#9A7248"))
        for k in range(3):
            lay.rr((rx - 180, ry - 140 + k * 60, rx + 180, ry - 128 + k * 60), 5, hx("#B58B58"))
        lay.wobble(amp=1.2, seed=13 + rx % 17)
        cv.paste(lay, shadow=dict(dx=6, dy=10, blur=12, alpha=55))
        pots(cv, [(rx - 120, ry - 110, 0.8, CLAY), (rx - 20, ry - 50, 0.9, CLAY_D),
                  (rx + 100, ry - 110, 0.75, CLAY)], seed=17 + rx % 11)
    for (gx, gs) in [(180, 0.8), (560, 0.7), (980, 0.85)]:
        E3.grass(cv, gx, 1660, gs, seed=int(gx) % 89)
    P.basket(cv, 940, 1650, 120, 86, hx("#B8844E"), hx("#E2B46C"))
    return dict(ground=1650)


def kilnyard(cv, sun_x=840, sun_y=440, sun_r=84, seed=15):
    cv.fill_grad([(0.0, hx("#F6D8B8")), (0.36, hx("#F8E4C6")), (0.7, hx("#F6EBD4")), (1.0, hx("#E8D0AE"))])
    P.sun(cv, sun_x, sun_y, sun_r, (250, 186, 124), glow=0.8)
    P.hills(cv, (-30, 1010, 1110, 1160), hx("#C6C79A"), amp=16, seed=16)
    P.house(cv, 140, 1240, 250, 220, hx("#DDBB90"), hx("#A87752"), seed=17)
    P.palm(cv, 960, 1300, 420, hx("#6E5136"), hx("#4F8258"), seed=18)
    P.ground(cv, 1250, hx("#D6BA90"), amp=10, seed=19)
    P.ground(cv, 1420, hx("#C5A679"), amp=9, seed=20)
    # big kiln mouth
    lay = cv.layer((30, 900, 460, 1520))
    lay.rr((50, 960, 440, 1510), 14, hx("#A9855C"))
    lay.ell((100, 1060, 390, 1470), hx("#6B4A2E"))
    lay.ell((130, 1120, 360, 1450), hx("#432C1D"))
    lay.ell((170, 1250, 320, 1400), hx("#C4703A"))
    lay.ell((210, 1300, 280, 1370), hx("#E8A45C"))
    lay.wobble(amp=1.6, seed=21)
    cv.paste(lay, shadow=dict(dx=8, dy=12, blur=18, alpha=70))
    P.basket(cv, 880, 1650, 130, 92, hx("#B8844E"), hx("#E2B46C"))
    for (gx, gs) in [(200, 0.8), (700, 0.65), (990, 0.8)]:
        E3.grass(cv, gx, 1660, gs, seed=int(gx) % 83)
    return dict(ground=1650)


EK.DECOR["workshop"] = workshop
EK.DECOR["clayyard"] = clayyard
EK.DECOR["kilnyard"] = kilnyard
WS = lambda **kw: ("workshop", dict(kw))
CY = lambda **kw: ("clayyard", dict(kw))
KY = lambda **kw: ("kilnyard", dict(kw))


def A(kind, x, y, s, preset="stand", **kw):
    d = EK.pose(preset)
    d.update(dict(kw))
    return (kind, x, y, s, d)


def uncle(cv, x, y, s=1.6, **kw):
    EK.elder(cv, x, y, s=s, dress="#DCD2BE", hair=(120, 104, 88), skin=(176, 122, 82), **kw)


def kid(cv, x, y, s=1.32, **kw):
    EK.elder(cv, x, y, s=s, dress="#E6D8B8", hair=(48, 36, 28), skin=(200, 146, 104), **kw)


EK.FIG["uncle"] = uncle
EK.FIG["toddler"] = kid

PLAN = [
    dict(decor=WS(), actors=[A("boy", 560, 1650, 1.52, "rest", expr="happy")]),
    dict(decor=WS(), actors=[A("boy", 400, 1650, 1.52, "ask", expr="happy"),
         A("uncle", 720, 1650, 1.6, "rest", expr="happy", flip=True)]),
    dict(decor=WS(), actors=[A("uncle", 520, 1650, 1.6, "talk", expr="happy")]),
    dict(decor=WS(), actors=[A("uncle", 520, 1650, 1.6, "hold", expr="happy")]),
    dict(decor=WS(), actors=[A("boy", 520, 1650, 1.54, "talk", expr="worried")]),
    dict(decor=WS(), actors=[A("boy", 520, 1650, 1.56, "lift", expr="shock")]),
    dict(decor=WS(), actors=[A("boy", 520, 1650, 1.54, "rest", expr="sad")]),
    dict(decor=WS(), actors=[A("uncle", 520, 1650, 1.6, "talk", expr="sad")]),
    dict(decor=WS(), actors=[A("boy", 520, 1650, 1.52, "down", expr="sorry", crouch=0.9)]),
    # act 2 - clay yard
    dict(decor=CY(), actors=[A("uncle", 400, 1650, 1.58, "point", expr="happy"),
         A("boy", 720, 1650, 1.48, "rest", expr="worried", flip=True)]),
    dict(decor=CY(), actors=[A("boy", 520, 1650, 1.56, "hold", expr="happy")]),
    dict(decor=CY(), actors=[A("boy", 520, 1650, 1.54, "lift", expr="happy")]),
    dict(decor=CY(), actors=[A("uncle", 520, 1650, 1.6, "open", expr="happy")]),
    dict(decor=CY(), actors=[A("boy", 520, 1650, 1.54, "lift", expr="grin")]),
    dict(decor=CY(), actors=[A("boy", 400, 1650, 1.5, "rest", expr="surprise"),
         A("toddler", 700, 1650, 1.2, "ask", expr="happy", flip=True)]),
    dict(decor=CY(), actors=[A("boy", 520, 1650, 1.54, "rest", expr="shock")]),
    dict(decor=CY(), actors=[A("boy", 520, 1650, 1.52, "sad", expr="sorry")]),
    dict(decor=CY(), actors=[A("uncle", 520, 1650, 1.6, "talk", expr="happy")]),
    # act 3 - kiln yard
    dict(decor=KY(), actors=[A("boy", 560, 1650, 1.56, "hold", expr="happy")]),
    dict(decor=KY(), actors=[A("boy", 500, 1650, 1.5, "rest", expr="happy"),
         A("uncle", 780, 1650, 1.58, "down", expr="happy", flip=True)]),
    dict(decor=KY(), actors=[A("uncle", 600, 1650, 1.6, "open", expr="surprise")]),
    dict(decor=KY(), actors=[A("uncle", 520, 1650, 1.58, "lift", expr="grin"),
         A("boy", 800, 1650, 1.48, "rest", expr="surprise", flip=True)]),
    dict(decor=KY(), actors=[A("uncle", 520, 1650, 1.58, "give", expr="happy"),
         A("boy", 800, 1650, 1.5, "take", expr="grin", flip=True)]),
    dict(decor=KY(), actors=[A("boy", 600, 1650, 1.54, "talk", expr="sad")]),
    dict(decor=KY(), actors=[A("uncle", 600, 1650, 1.6, "open", expr="happy")]),
    dict(decor=KY(), actors=[A("boy", 520, 1650, 1.52, "carry", expr="happy"),
         A("uncle", 800, 1650, 1.56, "rest", expr="happy", flip=True)]),
    dict(decor=KY(), actors=[A("boy", 600, 1650, 1.56, "lift", expr="grin")]),
]


def title_bg(cv):
    workshop(cv)
    F.boy(cv, 440, 1650, s=1.54, expr="happy", **EK.pose("hold"))
    pots(cv, [(720, 1600, 1.0, CLAY), (860, 1620, 0.85, CLAY_D)], seed=31)


def moral_bg(cv):
    cv.fill_grad([(0.0, hx("#EFDCC0")), (0.55, hx("#E3CCA8")), (1.0, hx("#CFB68C"))])
    lay = cv.layer((0, 0, 1080, 1920))
    for (x0, y0, x1, y1, r) in [(46, 46, 1034, 1874, 34), (62, 62, 1018, 1858, 26)]:
        lay.d.rounded_rectangle(lay._b((x0, y0, x1, y1)), radius=r * lay.R,
                                outline=hx("#8E6B42") + (160,), width=max(2, int(4 * lay.R)))
    for (cx_, cy_) in [(90, 90), (990, 90), (90, 1830), (990, 1830)]:
        lay.ell((cx_ - 11, cy_ - 11, cx_ + 11, cy_ + 11), hx("#8E6B42"))
    lay.wobble(amp=1.0, seed=77)
    cv.paste(lay)
    pots(cv, [(300, 1850, 1.0, CLAY), (740, 1856, 0.85, CLAY_D)], seed=37)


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
    ap.add_argument("--out", default="/downloads/kids-pipeline/episodes/ep18/images")
    ap.add_argument("--R", type=float, default=1.0)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    names = a.only.split(",") if a.only else ORDER
    for i, n in enumerate(names):
        cv = Canvas(R=a.R, seed=i + 181)
        PLATES[n](cv)
        EK.save_plate(cv, f"{a.out}/{n}.png", look=LOOK_FOR.get(n), vig=0.30, scrim=0.34)
        print("wrote", n, flush=True)


if __name__ == "__main__":
    main()
