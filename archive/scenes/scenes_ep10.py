#!/usr/bin/env python3
"""scenes_ep10.py - «الكُرَةُ وَالعَمُّ حَسَن» (حكايات القرية ١٠) - 29 plates.

Act 1 (1-9)   شارع القرية نهارًا        street      grade cool
Act 2 (10-18) بيت العمّ حسن من جوه      elder_room  grade amber
Act 3 (19-27) البئر وقت الغروب          well_yard   grade dusk
"""
import math

import episode_kit as EK
import figures as F
import props as P
import scenes_ep03 as E3
from paperart import Canvas, hx, mix, shade

SKY = [(0.0, hx("#8CB8C4")), (0.45, hx("#D6DCC0")), (0.75, hx("#F0DDB4")), (1.0, hx("#F2D9AE"))]
SKY_DUSK = [(0.0, hx("#54608E")), (0.34, hx("#8A6E96")), (0.64, hx("#D08C72")), (1.0, hx("#EFBE86"))]
SAND = hx("#D6B183")
SAND_D = hx("#C49B6C")


def street(cv, sun_x=280, sun_y=420, sun_r=88, ball_x=0, seed=5):
    cv.fill_grad(SKY)
    P.sun(cv, sun_x, sun_y, sun_r, (250, 208, 132), glow=0.9)
    P.birds(cv, [(620, 330), (700, 292), (774, 344)], 0.8)
    P.hills(cv, (-30, 990, 1110, 1150), hx("#AEBE8C"), amp=20, seed=4)
    # two houses facing each other, a wall between them
    P.house(cv, 250, 1250, 330, 320, hx("#E3BE92"), hx("#B57C50"), seed=2)
    P.window(cv, (180, 1010, 300, 1130), night=False)
    P.house(cv, 830, 1260, 300, 300, hx("#DCB489"), hx("#AD7448"), seed=6)
    P.window(cv, (770, 1030, 880, 1140), night=False)
    lay = cv.layer((420, 1120, 660, 1260))
    lay.rr((420, 1140, 660, 1260), 8, hx("#D2B78E"))
    for i in range(4):
        lay.rr((428 + i * 60, 1150, 470 + i * 60, 1256), 6, hx("#E3CBA6"))
    lay.wobble(amp=1.0, seed=31)
    cv.paste(lay, shadow=dict(dx=5, dy=8, blur=12, alpha=55))
    P.ground(cv, 1260, SAND, amp=12, seed=11)
    P.ground(cv, 1420, SAND_D, amp=10, seed=13)
    P.palm(cv, 60, 1320, 460, hx("#6E5136"), hx("#4E7C58"), seed=1)
    P.palm(cv, 1020, 1330, 400, hx("#6E5136"), hx("#56875F"), seed=3)
    P.basket(cv, 560, 1640, 120, 86, hx("#B8844E"), hx("#E2B46C"))
    if ball_x:
        P.ball(cv, ball_x, 1520, 34)
    return dict(ground=1640)


def elder_room(cv, lamp=True, seed=5):
    cv.fill_grad([(0.0, hx("#EFD6AE")), (0.55, hx("#E5C08E")), (1.0, hx("#D3A874"))])
    P.window(cv, (660, 320, 900, 600), night=False)
    P.beam(cv, [(660, 340), (900, 340), (760, 1420), (380, 1420)], (255, 232, 170), 32)
    lay = cv.layer((-20, 960, 1100, 1010))
    lay.rr((-20, 966, 1100, 1004), 6, hx("#C79A6A"))
    lay.wobble(amp=1.0, seed=83)
    cv.paste(lay, shadow=dict(dx=0, dy=6, blur=10, alpha=50))
    lay = cv.layer((700, 680, 900, 880))
    lay.rr((700, 680, 900, 880), 8, hx("#B98A56"))
    lay.rr((716, 696, 884, 864), 4, hx("#E8DCC0"))
    lay.poly([(740, 850), (860, 850), (820, 750), (786, 750)], hx("#7C9A5E"))
    lay.wobble(amp=1.0, seed=89)
    cv.paste(lay, shadow=dict(dx=5, dy=8, blur=12, alpha=55))
    P.shelf(cv, 140, 420, 700, hx("#8E5F3C"))
    for i in range(3):
        P.jar(cv, 190 + i * 92, 700, 96, 70, hx("#BE7A50"))
    fy = 1420
    P.ground(cv, fy, hx("#A97A52"), amp=8, seed=21)
    P.bench(cv, 300, 1560, 300, 90, hx("#9A6B44"))
    P.stool(cv, 800, 1560, 120, 70, hx("#8A6242"))
    P.table(cv, 620, 1300, 220, 170, hx("#9A6B44"))
    P.jar(cv, 620, 1300, 96, 74, hx("#BE7A50"))
    P.basket(cv, 180, 1600, 120, 86, hx("#B8844E"), hx("#E2B46C"))
    if lamp:
        P.lantern(cv, 950, 190, 160, glow=0.5)
    return dict(ground=fy)


def well_yard(cv, sun_x=820, sun_y=470, sun_r=92, seed=5):
    cv.fill_grad(SKY_DUSK)
    P.sun(cv, sun_x, sun_y, sun_r, (246, 176, 116), glow=0.9)
    P.hills(cv, (-30, 1000, 1110, 1150), hx("#9A9E80"), amp=20, seed=4)
    P.house(cv, 200, 1230, 300, 280, hx("#D8B088"), hx("#A97350"), seed=2)
    P.palm(cv, 1000, 1280, 420, hx("#6E5136"), hx("#56875F"), seed=2)
    P.ground(cv, 1230, SAND, amp=12, seed=11)
    P.ground(cv, 1400, SAND_D, amp=10, seed=13)
    # the well
    lay = cv.layer((700, 1300, 960, 1600))
    lay.ell((706, 1420, 954, 1580), hx("#B9B2A4"))
    lay.rr((720, 1440, 940, 1560), 10, hx("#9A938A"))
    lay.ell((734, 1430, 926, 1500), hx("#6E6A62"))
    lay.rr((742, 1330, 762, 1450), 8, hx("#8A6242"))
    lay.rr((898, 1330, 918, 1450), 8, hx("#8A6242"))
    lay.rr((730, 1300, 930, 1330), 10, hx("#A87B4E"))
    lay.wobble(amp=1.2, seed=41)
    cv.paste(lay, shadow=dict(dx=8, dy=12, blur=16, alpha=70))
    P.basket(cv, 200, 1660, 130, 92, hx("#B8844E"), hx("#E2B46C"))
    E3.jug(cv, 420, 1660, 0.95, pour=False)
    for (gx, gs) in [(560, 0.9), (650, 0.7), (960, 0.8)]:
        E3.grass(cv, gx, 1660, gs, seed=int(gx) % 97)
    return dict(ground=1660)


EK.DECOR.update({"street": street, "room2": elder_room, "well": well_yard})
S = lambda **kw: ("street", dict(kw))
R2 = lambda **kw: ("room2", dict(kw))
W = lambda **kw: ("well", dict(kw))


def A(kind, x, y, s, preset="stand", **kw):
    d = EK.pose(preset)
    d.update(kw)
    return (kind, x, y, s, d)


PLAN = [
    dict(decor=S(sun_x=280, sun_y=420), actors=[A("boy", 420, 1600, 1.52, "joy", expr="grin"),
         A("kid", 700, 1600, 1.44, "joy", expr="grin", dress="#C97A4E", flip=True)],
         props=[("ball", (560, 1520, 32))]),
    dict(decor=S(sun_x=300, sun_y=430), actors=[A("boy", 380, 1600, 1.52, "lift", expr="shock")],
         props=[("speedlines", (560, 1500, 5, 120))]),
    dict(decor=S(sun_x=320, sun_y=430), actors=[A("elder", 780, 1600, 1.56, "hold", expr="worried"),
         A("boy", 380, 1600, 1.50, "rest", expr="shock")],
         props=[("ball", (800, 1576, 30))]),
    dict(decor=S(sun_x=340, sun_y=440), actors=[A("boy", 420, 1600, 1.50, "walk", expr="scared", crouch=0.9)]),
    dict(decor=S(sun_x=360, sun_y=440), actors=[A("kid", 460, 1600, 1.46, "talk", expr="worried", dress="#C97A4E"),
         A("boy", 760, 1600, 1.48, "rest", expr="sad", flip=True)]),
    dict(decor=S(sun_x=380, sun_y=450), actors=[A("boy", 540, 1600, 1.56, "think", expr="sad")]),
    dict(decor=S(sun_x=400, sun_y=450), actors=[A("granny", 400, 1590, 1.66, "open", expr="happy"),
         A("boy", 720, 1600, 1.48, "rest", expr="sorry", flip=True)]),
    dict(decor=S(sun_x=420, sun_y=460), actors=[A("boy", 520, 1600, 1.56, "hold", expr="sorry", crouch=0.6)]),
    dict(decor=S(sun_x=440, sun_y=460), actors=[A("granny", 420, 1590, 1.66, "give", expr="happy"),
         A("boy", 720, 1600, 1.50, "take", expr="worried", flip=True)],
         props=[("ball", (700, 1560, 30))]),
    # act 2 - elder room
    dict(decor=R2(), actors=[A("boy", 520, 1600, 1.54, "rest", expr="worried")]),
    dict(decor=R2(), actors=[A("boy", 500, 1600, 1.56, "ask", expr="sorry")]),
    dict(decor=R2(), actors=[A("elder", 720, 1600, 1.56, "lift", expr="grin"),
         A("boy", 400, 1600, 1.48, "rest", expr="sad", flip=True)]),
    dict(decor=R2(), actors=[A("elder", 400, 1600, 1.56, "open", expr="happy"),
         A("boy", 740, 1600, 1.46, "rest", expr="worried", flip=True)]),
    dict(decor=R2(), actors=[A("boy", 620, 1600, 1.52, "rest", expr="happy", crouch=1.0),
         A("elder", 840, 1600, 1.54, "talk", expr="happy", flip=True)]),
    dict(decor=R2(), actors=[A("elder", 400, 1600, 1.56, "talk", expr="happy"),
         A("boy", 720, 1600, 1.46, "rest", expr="grin", flip=True)]),
    dict(decor=R2(), actors=[A("elder", 420, 1600, 1.56, "point", expr="happy"),
         A("boy", 740, 1600, 1.48, "rest", expr="grin", flip=True)]),
    dict(decor=R2(), actors=[A("boy", 520, 1600, 1.58, "joy", expr="grin")]),
    dict(decor=R2(), actors=[A("elder", 420, 1600, 1.56, "rest", expr="happy"),
         A("boy", 740, 1600, 1.46, "joy", expr="grin", flip=True)]),
    # act 3 - well yard at dusk
    dict(decor=W(sun_x=820, sun_y=470), actors=[A("boy", 420, 1650, 1.52, "talk", expr="happy"),
         A("granny", 700, 1640, 1.64, "rest", expr="happy", flip=True)]),
    dict(decor=W(sun_x=830, sun_y=480), actors=[A("granny", 400, 1640, 1.66, "open", expr="happy"),
         A("boy", 720, 1650, 1.48, "rest", expr="grin", flip=True)]),
    dict(decor=W(sun_x=840, sun_y=480), actors=[A("boy", 420, 1650, 1.54, "walk", expr="happy"),
         A("kid", 720, 1650, 1.44, "joy", expr="grin", dress="#C97A4E", flip=True)],
         props=[("ball", (560, 1560, 30))]),
    dict(decor=W(sun_x=850, sun_y=490), actors=[A("elder", 700, 1650, 1.54, "hold", expr="worried"),
         A("boy", 380, 1650, 1.50, "walk", expr="shock", flip=True)]),
    dict(decor=W(sun_x=860, sun_y=490), actors=[A("boy", 420, 1650, 1.52, "lift", expr="happy"),
         A("elder", 720, 1650, 1.54, "rest", expr="happy", flip=True)]),
    dict(decor=W(sun_x=870, sun_y=500), actors=[A("boy", 400, 1650, 1.52, "hold", expr="happy"),
         A("elder", 700, 1650, 1.54, "walk", expr="happy", flip=True)]),
    dict(decor=W(sun_x=880, sun_y=500), actors=[A("elder", 400, 1650, 1.56, "lift", expr="grin"),
         A("boy", 720, 1650, 1.48, "joy", expr="grin", flip=True)]),
    dict(decor=W(sun_x=890, sun_y=510), actors=[A("granny", 400, 1640, 1.66, "talk", expr="happy"),
         A("boy", 720, 1650, 1.50, "rest", expr="happy", flip=True)]),
    dict(decor=W(sun_x=900, sun_y=510), actors=[A("boy", 440, 1650, 1.56, "joy", expr="grin"),
         A("granny", 760, 1640, 1.62, "joy", expr="grin", flip=True)]),
]


def title_bg(cv):
    street(cv, sun_x=280, sun_y=420, ball_x=0)
    F.boy(cv, 400, 1600, s=1.56, expr="grin", **EK.pose("joy"))
    F.granny(cv, 720, 1590, s=1.66, expr="happy", flip=True, **EK.pose("open"))
    # no loose ball on the title card: its shadow read as a stray blob (parent, 2026-12-13)


def moral_bg(cv):
    cv.fill_grad([(0.0, hx("#E3D3BE")), (0.55, hx("#D8C4AA")), (1.0, hx("#C9B295"))])
    lay = cv.layer((0, 0, 1080, 1920))
    for (x0, y0, x1, y1, r) in [(46, 46, 1034, 1874, 34), (62, 62, 1018, 1858, 26)]:
        lay.d.rounded_rectangle(lay._b((x0, y0, x1, y1)), radius=r * lay.R,
                                outline=hx("#9A7A56") + (160,), width=max(2, int(4 * lay.R)))
    for (cx_, cy_) in [(90, 90), (990, 90), (90, 1830), (990, 1830)]:
        lay.ell((cx_ - 11, cy_ - 11, cx_ + 11, cy_ + 11), hx("#9A7A56"))
    lay.wobble(amp=1.0, seed=57)
    cv.paste(lay)
    P.ball(cv, 180, 1830, 34)
    E3.grass(cv, 300, 1880, 1.0, seed=43)
    P.basket(cv, 900, 1880, 130, 92, hx("#B8844E"), hx("#E2B46C"))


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
    ap.add_argument("--out", default="/downloads/kids-pipeline/episodes/ep10/images")
    ap.add_argument("--R", type=float, default=1.0)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    names = a.only.split(",") if a.only else ORDER
    for i, n in enumerate(names):
        cv = Canvas(R=a.R, seed=i + 61)
        PLATES[n](cv)
        EK.save_plate(cv, f"{a.out}/{n}.png", look=LOOK_FOR.get(n), vig=0.30, scrim=0.34)
        print("wrote", n, flush=True)


if __name__ == "__main__":
    main()
