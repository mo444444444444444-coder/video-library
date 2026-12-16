#!/usr/bin/env python3
"""scenes_ep20.py - «جارُنا وَالماء» (حكايات القرية ٢٠) - 29 plates.

Layered plates: gradient sky, light source, fog band, far silhouettes,
mid ground, near foreground element, vignette.
Act 1 (1-9)   الطاحونة على النَّهر   rivermill (new)  grade cool  fog+föreground reeds
Act 2 (10-18) شاطِئ التُّرعة          reedbank (new)   grade amber fog+foreground branch
Act 3 (19-27) طريق التَّلَّة           hillroad (new)   grade dusk  fog+foreground grass
"""
import math
import random

import episode_kit as EK
import figures as F
import props as P
import scene_kit as K
import scenes_ep03 as E3
from paperart import Canvas, hx, mix, shade

WATER = hx("#7FA9AE")
WATER_D = hx("#5F8A94")
STONE = hx("#B9AE96")
STONE_D = hx("#9A9078")


def wheel(cv, x, y, r=150, seed=5):
    lay = cv.layer((x - r * 1.4, y - r * 1.4, x + r * 1.4, y + r * 1.4))
    for k in range(12):
        a = k * math.pi / 6
        lay.capsule((x, y), (x + r * math.cos(a), y + r * math.sin(a)), 8, hx("#A87B4E"))
    for k in range(24):
        a = k * math.pi / 12
        lay.rr((x + (r - 12) * math.cos(a) - 15, y + (r - 12) * math.sin(a) - 15,
                x + (r - 12) * math.cos(a) + 15, y + (r - 12) * math.sin(a) + 15), 6, hx("#C79A63"))
    for k in range(6):
        a = k * math.pi / 3
        lay.capsule((x + r * 0.35 * math.cos(a), y + r * 0.35 * math.sin(a)),
                    (x + r * 0.9 * math.cos(a), y + r * 0.9 * math.sin(a)), 5, hx("#B58B58"))
    lay.ell((x - 22, y - 22, x + 22, y + 22), hx("#7A5B3C"))
    lay.wobble(amp=1.2, seed=seed)
    cv.paste(lay, shadow=dict(dx=6, dy=10, blur=14, alpha=55))


def rivermill(cv, sun_x=780, sun_y=400, sun_r=84, seed=3):
    cv.fill_grad([(0.0, hx("#BFD3DA")), (0.34, hx("#D5E1DC")), (0.66, hx("#EDE6CE")), (1.0, hx("#E3D2B0"))])
    P.sun(cv, sun_x, sun_y, sun_r, (250, 224, 176), glow=0.7)
    # far silhouette ridge
    lay = cv.layer((-30, 900, 1120, 1200))
    lay.poly([(-30, 1150), (180, 980), (420, 1120), (700, 960), (980, 1110), (1120, 1040), (1120, 1200), (-30, 1200)],
             hx("#9FB09A") + (170,))
    lay.wobble(amp=1.6, seed=41)
    cv.paste(lay)
    EK.fog(cv, y=1000, h=280, alpha=44, seed=11)
    P.hills(cv, (-30, 1080, 1120, 1180), hx("#A9BE8E"), amp=18, seed=4)
    # mill house
    lay = cv.layer((90, 700, 520, 1300))
    lay.rr((110, 820, 500, 1290), 10, hx("#E0C49C"))
    lay.poly([(90, 830), (520, 830), (470, 720), (140, 720)], hx("#B08154"))
    lay.rr((250, 980, 360, 1290), 6, hx("#8A5C38"))
    lay.rr((300, 900, 420, 1000), 6, hx("#F2CE84"))
    lay.wobble(amp=1.3, seed=43)
    cv.paste(lay, shadow=dict(dx=8, dy=12, blur=16, alpha=65))
    P.ground(cv, 1270, hx("#C9CE9C"), amp=10, seed=45)
    # river band
    lay = cv.layer((0, 1300, 1080, 1520))
    lay.poly([(0, 1330), (1080, 1310), (1080, 1500), (0, 1520)], WATER)
    for k in range(9):
        y0 = 1350 + k * 18
        lay.capsule((60 + k * 40, y0), (240 + k * 60, y0 - 6), 4, WATER_D + (150,))
    lay.wobble(amp=1.4, seed=47)
    cv.paste(lay)
    wheel(cv, 700, 1280, 150, seed=49)
    P.ground(cv, 1560, hx("#D3B78C"), amp=8, seed=51)
    EK.foreground(cv, "reeds", seed=53, colour=(44, 50, 42), alpha=150)
    return dict(ground=1650)


def reedbank(cv, sun_x=820, sun_y=430, sun_r=90, seed=7):
    cv.fill_grad([(0.0, hx("#F0D6B2")), (0.34, hx("#F7E3C2")), (0.66, hx("#F8EDD6")), (1.0, hx("#E9D2AC"))])
    P.sun(cv, sun_x, sun_y, sun_r, (250, 198, 130), glow=0.9)
    lay = cv.layer((-30, 940, 1120, 1180))
    lay.poly([(-30, 1160), (220, 1000), (520, 1130), (820, 990), (1120, 1120), (1120, 1180), (-30, 1180)],
             hx("#C3C6A0") + (160,))
    lay.wobble(amp=1.4, seed=55)
    cv.paste(lay)
    EK.fog(cv, y=1030, h=250, alpha=40, seed=13)
    P.house(cv, 760, 1210, 280, 240, hx("#E2C79C"), hx("#A87A52"), seed=8)
    P.palm(cv, 120, 1270, 400, hx("#6E5136"), hx("#56875F"), seed=9)
    P.ground(cv, 1240, hx("#C6CC96"), amp=11, seed=10)
    # canal
    lay = cv.layer((0, 1300, 1080, 1470))
    lay.poly([(0, 1330), (1080, 1320), (1080, 1460), (0, 1470)], WATER)
    for k in range(7):
        lay.capsule((80 + k * 70, 1370 + (k % 3) * 22), (260 + k * 70, 1364 + (k % 3) * 22), 4, WATER_D + (140,))
    lay.wobble(amp=1.3, seed=57)
    cv.paste(lay)
    # reed clumps on the bank (behind actors)
    for (rx, rs) in [(300, 1.0), (620, 0.8), (900, 0.9)]:
        lay = cv.layer((rx - 60, 1240, rx + 60, 1420))
        for i in range(6):
            lay.capsule((rx - 40 + i * 16, 1410), (rx - 50 + i * 18, 1410 - 150 * rs), 5, hx("#6E8C5A"))
        lay.wobble(amp=1.2, seed=rx % 71)
        cv.paste(lay)
    P.ground(cv, 1520, hx("#D2B78C"), amp=9, seed=59)
    EK.foreground(cv, "branch", seed=61, colour=(52, 44, 32), alpha=120)
    return dict(ground=1650)


def hillroad(cv, sun_x=850, sun_y=520, sun_r=92, seed=15):
    cv.fill_grad([(0.0, hx("#F2C6A8")), (0.34, hx("#F7D9B8")), (0.68, hx("#F7E6CA")), (1.0, hx("#E6CCA6"))])
    P.sun(cv, sun_x, sun_y, sun_r, (248, 170, 112), glow=0.85)
    lay = cv.layer((-30, 880, 1120, 1200))
    lay.poly([(-30, 1170), (240, 950), (560, 1120), (860, 930), (1120, 1090), (1120, 1200), (-30, 1200)],
             hx("#B0AE92") + (170,))
    lay.wobble(amp=1.6, seed=63)
    cv.paste(lay)
    EK.fog(cv, y=1010, h=260, alpha=42, seed=17)
    P.hills(cv, (-30, 1100, 1120, 1200), hx("#B9BC8C"), amp=16, seed=16)
    P.house(cv, 150, 1250, 240, 210, hx("#DDBB90"), hx("#A87752"), seed=17)
    P.palm(cv, 960, 1310, 420, hx("#6E5136"), hx("#4F8258"), seed=18)
    P.ground(cv, 1260, hx("#CFC296"), amp=10, seed=19)
    # winding path
    lay = cv.layer((0, 1300, 1080, 1700))
    lay.poly([(380, 1700), (700, 1700), (560, 1400), (470, 1310), (400, 1310)], hx("#C7A87C"))
    lay.wobble(amp=1.5, seed=65)
    cv.paste(lay)
    P.ground(cv, 1460, hx("#C0A277"), amp=9, seed=20)
    for (gx, gs) in [(240, 0.8), (700, 0.65), (990, 0.8)]:
        E3.grass(cv, gx, 1660, gs, seed=int(gx) % 83)
    EK.foreground(cv, "grass", seed=67, colour=(48, 50, 38), alpha=140)
    return dict(ground=1650)


EK.DECOR["rivermill"] = rivermill
EK.DECOR["reedbank"] = reedbank
EK.DECOR["hillroad"] = hillroad
RM = lambda **kw: ("rivermill", dict(kw))
RB = lambda **kw: ("reedbank", dict(kw))
HR = lambda **kw: ("hillroad", dict(kw))


def A(kind, x, y, s, preset="stand", **kw):
    d = EK.pose(preset)
    d.update(kw)
    return (kind, x, y, s, d)


def miller(cv, x, y, s=1.6, **kw):
    EK.elder(cv, x, y, s=s, dress="#D8DCC8", hair=(120, 104, 86), skin=(176, 122, 82), **kw)


def mother(cv, x, y, s=1.58, **kw):
    EK.elder(cv, x, y, s=s, dress="#D8AA8C", hair=(58, 46, 38), skin=(198, 142, 100), **kw)


def neighbour(cv, x, y, s=1.58, **kw):
    EK.elder(cv, x, y, s=s, dress="#CFD8C6", hair=(150, 148, 144), skin=(176, 124, 86), **kw)


EK.FIG["miller"] = miller
EK.FIG["mother"] = mother
EK.FIG["neighbour"] = neighbour

PLAN = [
    dict(decor=RM(), actors=[A("boy", 520, 1650, 1.56, "ask", expr="surprise")]),
    dict(decor=RM(), actors=[A("boy", 520, 1650, 1.54, "point", expr="surprise")]),
    dict(decor=RM(), actors=[A("boy", 400, 1650, 1.52, "ask", expr="worried"),
         A("mother", 720, 1650, 1.56, "rest", expr="happy", flip=True)]),
    dict(decor=RM(), actors=[A("mother", 520, 1650, 1.58, "talk", expr="happy")]),
    dict(decor=RM(), actors=[A("boy", 520, 1650, 1.54, "rest", expr="shock")]),
    dict(decor=RM(), actors=[A("boy", 520, 1650, 1.56, "open", expr="shock")]),
    dict(decor=RM(), actors=[A("miller", 400, 1650, 1.6, "talk", expr="happy"),
         A("boy", 720, 1650, 1.48, "rest", expr="worried", flip=True)]),
    dict(decor=RM(), actors=[A("boy", 520, 1650, 1.54, "down", expr="worried")]),
    dict(decor=RM(), actors=[A("boy", 520, 1650, 1.56, "hold", expr="surprise")]),
    # act 2 - reed bank
    dict(decor=RB(), actors=[A("boy", 520, 1650, 1.54, "point", expr="happy")]),
    dict(decor=RB(), actors=[A("boy", 520, 1650, 1.52, "carry", expr="worried")]),
    dict(decor=RB(), actors=[A("miller", 400, 1650, 1.6, "ask", expr="happy"),
         A("boy", 720, 1650, 1.48, "rest", expr="worried", flip=True)]),
    dict(decor=RB(), actors=[A("boy", 420, 1650, 1.52, "give", expr="happy"),
         A("miller", 720, 1650, 1.56, "take", expr="happy", flip=True)]),
    dict(decor=RB(), actors=[A("boy", 520, 1650, 1.56, "lift", expr="grin")]),
    dict(decor=RB(), actors=[A("miller", 400, 1650, 1.6, "point", expr="happy"),
         A("boy", 720, 1650, 1.48, "rest", expr="surprise", flip=True)]),
    dict(decor=RB(), actors=[A("boy", 520, 1650, 1.56, "talk", expr="happy")]),
    dict(decor=RB(), actors=[A("miller", 520, 1650, 1.6, "open", expr="happy")]),
    dict(decor=RB(), actors=[A("boy", 400, 1650, 1.52, "walk", expr="happy"),
         A("miller", 720, 1650, 1.56, "walk", expr="happy", flip=True)]),
    # act 3 - hill road
    dict(decor=HR(), actors=[A("boy", 520, 1650, 1.56, "point", expr="grin")]),
    dict(decor=HR(), actors=[A("miller", 520, 1650, 1.6, "talk", expr="happy")]),
    dict(decor=HR(), actors=[A("neighbour", 400, 1650, 1.58, "open", expr="surprise"),
         A("boy", 720, 1650, 1.48, "rest", expr="happy", flip=True)]),
    dict(decor=HR(), actors=[A("neighbour", 520, 1650, 1.58, "joy", expr="grin")]),
    dict(decor=HR(), actors=[A("boy", 400, 1650, 1.52, "talk", expr="happy"),
         A("neighbour", 720, 1650, 1.56, "rest", expr="happy", flip=True)]),
    dict(decor=HR(), actors=[A("neighbour", 520, 1650, 1.58, "open", expr="grin")]),
    dict(decor=RM(), actors=[A("boy", 400, 1650, 1.52, "walk", expr="happy"),
         A("miller", 720, 1650, 1.58, "rest", expr="happy", flip=True)]),
    dict(decor=RM(), actors=[A("miller", 400, 1650, 1.58, "hold", expr="happy"),
         A("boy", 720, 1650, 1.48, "rest", expr="happy", flip=True)]),
    dict(decor=RM(), actors=[A("boy", 520, 1650, 1.56, "joy", expr="grin")]),
]


def title_bg(cv):
    rivermill(cv)
    F.boy(cv, 440, 1650, s=1.54, expr="happy", **EK.pose("point"))


def moral_bg(cv):
    cv.fill_grad([(0.0, hx("#D6E1E4")), (0.5, hx("#C3D3D6")), (1.0, hx("#AEC0C2"))])
    lay = cv.layer((0, 0, 1080, 1920))
    for (x0, y0, x1, y1, r) in [(46, 46, 1034, 1874, 34), (62, 62, 1018, 1858, 26)]:
        lay.d.rounded_rectangle(lay._b((x0, y0, x1, y1)), radius=r * lay.R,
                                outline=hx("#5E7476") + (170,), width=max(2, int(4 * lay.R)))
    for (cx_, cy_) in [(90, 90), (990, 90), (90, 1830), (990, 1830)]:
        lay.ell((cx_ - 11, cy_ - 11, cx_ + 11, cy_ + 11), hx("#5E7476"))
    lay.wobble(amp=1.0, seed=81)
    cv.paste(lay)
    # small water ripple motif
    lay = cv.layer((120, 1780, 960, 1900))
    for k in range(4):
        lay.capsule((160 + k * 40, 1830 + k * 14), (760 + k * 40, 1824 + k * 14), 6, hx("#7FA9AE") + (190,))
    lay.wobble(amp=1.4, seed=83)
    cv.paste(lay)


PLATES = {"title": title_bg, "moral": moral_bg}
for _i in range(1, 28):
    PLATES[f"s{_i:02d}"] = (lambda i: (lambda cv: EK.draw_scene(cv, PLAN[i - 1])))(_i)
ORDER = ["title"] + [f"s{i:02d}" for i in range(1, 28)] + ["moral"]
LOOK_FOR = {"title": "cool", "moral": None}
for _i in range(1, 28):
    LOOK_FOR[f"s{_i:02d}"] = "cool" if _i <= 9 else ("amber" if _i <= 18 else "dusk")


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/downloads/kids-pipeline/episodes/ep20/images")
    ap.add_argument("--R", type=float, default=1.0)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    names = a.only.split(",") if a.only else ORDER
    for i, n in enumerate(names):
        cv = Canvas(R=a.R, seed=i + 201)
        PLATES[n](cv)
        EK.save_plate(cv, f"{a.out}/{n}.png", look=LOOK_FOR.get(n), vig=0.32, scrim=0.36)
        print("wrote", n, flush=True)


if __name__ == "__main__":
    main()
