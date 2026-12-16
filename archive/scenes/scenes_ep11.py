#!/usr/bin/env python3
"""scenes_ep11.py - «الوَلَدُ الَّذي قالَ الحَقيقَة» (حكايات القرية ١١) - 29 plates.

Act 1 (1-9)   ساحة الكُتّاب نهارًا       schoolyard (new)   grade cool
Act 2 (10-18) الكُتّاب من جوه            decor_lib.kuttab   grade amber
Act 3 (19-27) مطبخ الجدة ليلًا           scene_kit.kitchen  grade moon
"""
import math

import decor_lib as D
import episode_kit as EK
import figures as F
import props as P
import scene_kit as K
import scenes_ep03 as E3
from paperart import Canvas, hx, mix, shade

SKY = [(0.0, hx("#9EC0CE")), (0.45, hx("#CFDCC6")), (0.75, hx("#EFDFB8")), (1.0, hx("#F1DCB0"))]
SAND = hx("#D9B98A")
SAND_D = hx("#C7A372")


def schoolyard(cv, sun_x=280, sun_y=410, sun_r=88, window_broken=False, seed=5):
    cv.fill_grad(SKY)
    P.sun(cv, sun_x, sun_y, sun_r, (250, 208, 134), glow=0.9)
    P.birds(cv, [(640, 320), (720, 282), (794, 334)], 0.8)
    P.hills(cv, (-30, 1000, 1110, 1150), hx("#B0BE92"), amp=20, seed=4)
    # the kuttab building with a big window
    P.house(cv, 700, 1270, 460, 380, hx("#E0BC92"), hx("#B07C50"), seed=2)
    lay = cv.layer((560, 960, 900, 1230))
    lay.rr((546, 946, 914, 1244), 10, hx("#8A6242"))
    lay.rr((560, 960, 900, 1230), 4, hx("#AFCBC8") if not window_broken else hx("#6E7A72"))
    lay.rr((726, 960, 736, 1230), 4, hx("#8A6242"))
    lay.rr((560, 1088, 900, 1098), 4, hx("#8A6242"))
    if window_broken:
        lay.poly([(600, 1120), (660, 1060), (700, 1180), (640, 1210)], hx("#2A2A30"))
        lay.poly([(800, 1000), (860, 1040), (820, 1090)], hx("#2A2A30"))
    lay.wobble(amp=1.1, seed=67)
    cv.paste(lay, shadow=dict(dx=6, dy=10, blur=14, alpha=60))
    # gate + wall on the left
    lay = cv.layer((-20, 1080, 420, 1290))
    lay.rr((-20, 1100, 420, 1290), 8, hx("#DCC29A"))
    for i in range(5):
        lay.rr((-10 + i * 90, 1110, 50 + i * 90, 1284), 6, hx("#EBD5B0"))
    lay.wobble(amp=1.0, seed=31)
    cv.paste(lay, shadow=dict(dx=5, dy=8, blur=12, alpha=55))
    P.ground(cv, 1280, SAND, amp=12, seed=11)
    P.ground(cv, 1430, SAND_D, amp=10, seed=13)
    P.palm(cv, 120, 1340, 460, hx("#6E5136"), hx("#4E7C58"), seed=1)
    P.bench(cv, 940, 1500, 260, 80, hx("#9A6B44"))
    P.basket(cv, 300, 1660, 120, 86, hx("#B8844E"), hx("#E2B46C"))
    for (gx, gs) in [(520, 0.9), (620, 0.7), (880, 0.8)]:
        E3.grass(cv, gx, 1660, gs, seed=int(gx) % 97)
    return dict(ground=1660)


EK.DECOR.update({"yard": schoolyard})
Y = lambda **kw: ("yard", dict(kw))
KT = lambda **kw: ("kuttab", dict(kw))
KC = lambda **kw: ("kitchen", dict(kw))


def A(kind, x, y, s, preset="stand", **kw):
    d = EK.pose(preset)
    d.update(kw)
    return (kind, x, y, s, d)


def teacher(cv, x, y, s=1.6, **kw):
    EK.elder(cv, x, y, s=s, dress="#EDE6D2", hair=(52, 48, 44), skin=(176, 122, 84), **kw)


EK.FIG["teacher"] = teacher
EK.DECOR["kuttab"] = lambda cv, **kw: D.kuttab(cv, **kw)
EK.DECOR["kitchen"] = lambda cv, **kw: K.kitchen(cv, **kw)

PLAN = [
    dict(decor=Y(sun_x=280, sun_y=410), actors=[A("boy", 400, 1640, 1.52, "joy", expr="grin"),
         A("kid", 660, 1640, 1.44, "walk", expr="happy", dress="#C97A4E", flip=True)],
         props=[("ball", (540, 1560, 30))]),
    dict(decor=Y(sun_x=300, sun_y=420), actors=[A("boy", 420, 1640, 1.54, "lift", expr="grin")],
         props=[("speedlines", (600, 1520, 5, 130))]),
    dict(decor=Y(sun_x=320, sun_y=420, window_broken=True), actors=[A("boy", 420, 1640, 1.52, "rest", expr="shock")],
         props=[("shards", (700, 1600, 5, 26))]),
    dict(decor=Y(sun_x=340, sun_y=430, window_broken=True), actors=[A("boy", 420, 1640, 1.50, "rest", expr="scared", crouch=0.8)]),
    dict(decor=Y(sun_x=360, sun_y=430, window_broken=True), actors=[A("teacher", 700, 1630, 1.60, "open", expr="worried"),
         A("boy", 380, 1640, 1.48, "sad", expr="scared", flip=True)]),
    dict(decor=Y(sun_x=380, sun_y=440, window_broken=True), actors=[A("teacher", 540, 1630, 1.60, "ask", expr="worried"),
         A("kid", 240, 1640, 1.40, "rest", expr="sad", dress="#C97A4E", flip=True)]),
    dict(decor=Y(sun_x=400, sun_y=440, window_broken=True), actors=[A("boy", 480, 1640, 1.56, "rest", expr="sorry"),
         A("teacher", 800, 1630, 1.58, "rest", expr="worried", flip=True)]),
    dict(decor=Y(sun_x=420, sun_y=450, window_broken=True), actors=[A("teacher", 400, 1630, 1.58, "point", expr="worried"),
         A("kid", 700, 1640, 1.42, "sad", expr="sorry", dress="#C97A4E", flip=True)]),
    dict(decor=Y(sun_x=440, sun_y=450, window_broken=True), actors=[A("kid", 520, 1640, 1.46, "hold", expr="sad", dress="#C97A4E")]),
    # act 2 - kuttab at night
    dict(decor=KT(night=True), actors=[A("boy", 520, 1520, 1.54, "rest", expr="sad", crouch=0.9)]),
    dict(decor=KT(night=True), actors=[A("granny", 420, 1520, 1.64, "open", expr="worried"),
         A("boy", 720, 1530, 1.46, "sad", expr="sad", flip=True)]),
    dict(decor=KT(night=True), actors=[A("boy", 540, 1520, 1.56, "hold", expr="sorry")]),
    dict(decor=KT(night=True), actors=[A("granny", 400, 1520, 1.66, "talk", expr="worried"),
         A("boy", 720, 1530, 1.46, "rest", expr="sad", flip=True)]),
    dict(decor=KT(night=True), actors=[A("boy", 520, 1520, 1.56, "think", expr="worried")]),
    dict(decor=KT(night=True), actors=[A("granny", 400, 1520, 1.66, "point", expr="happy"),
         A("boy", 720, 1530, 1.48, "rest", expr="worried", flip=True)]),
    dict(decor=KT(night=True), actors=[A("boy", 540, 1520, 1.56, "rest", expr="sorry")]),
    dict(decor=KT(night=True), actors=[A("boy", 460, 1520, 1.58, "hold", expr="sad"),
         A("teacher", 800, 1520, 1.56, "rest", expr="worried", flip=True)]),
    dict(decor=KT(night=True), actors=[A("boy", 500, 1520, 1.58, "ask", expr="sorry")]),
    # act 3 - granny kitchen at night
    dict(decor=KC(night=True), actors=[A("teacher", 420, 1560, 1.58, "open", expr="happy"),
         A("boy", 740, 1570, 1.46, "rest", expr="sad", flip=True)]),
    dict(decor=KC(night=True), actors=[A("teacher", 400, 1560, 1.58, "give", expr="happy"),
         A("boy", 720, 1570, 1.48, "take", expr="happy", flip=True)]),
    dict(decor=KC(night=True), actors=[A("kid", 420, 1570, 1.44, "lift", expr="grin", dress="#C97A4E"),
         A("boy", 720, 1570, 1.48, "joy", expr="grin", flip=True)]),
    dict(decor=KC(night=True), actors=[A("boy", 400, 1570, 1.52, "hold", expr="happy"),
         A("kid", 700, 1570, 1.44, "hold", expr="happy", dress="#C97A4E", flip=True)]),
    dict(decor=KC(night=True), actors=[A("teacher", 400, 1560, 1.60, "talk", expr="grin"),
         A("boy", 730, 1570, 1.46, "rest", expr="happy", flip=True)]),
    dict(decor=KC(night=True), actors=[A("boy", 420, 1570, 1.52, "walk", expr="happy"),
         A("granny", 720, 1560, 1.64, "open", expr="happy", flip=True)]),
    dict(decor=KC(night=True), actors=[A("granny", 400, 1560, 1.66, "talk", expr="happy"),
         A("boy", 720, 1570, 1.48, "rest", expr="grin", flip=True)]),
    dict(decor=KC(night=True), actors=[A("boy", 520, 1570, 1.58, "joy", expr="grin")]),
    dict(decor=KC(night=True), actors=[A("boy", 540, 1570, 1.56, "rest", expr="happy", crouch=1.1)]),
]


def title_bg(cv):
    schoolyard(cv, sun_x=300, sun_y=420)
    F.boy(cv, 400, 1640, s=1.56, expr="grin", **EK.pose("joy"))
    teacher(cv, 720, 1630, s=1.60, expr="happy", flip=True, **EK.pose("open"))


def moral_bg(cv):
    cv.fill_grad([(0.0, hx("#D9CFC0")), (0.55, hx("#CFC2B0")), (1.0, hx("#BFAF9A"))])
    lay = cv.layer((0, 0, 1080, 1920))
    for (x0, y0, x1, y1, r) in [(46, 46, 1034, 1874, 34), (62, 62, 1018, 1858, 26)]:
        lay.d.rounded_rectangle(lay._b((x0, y0, x1, y1)), radius=r * lay.R,
                                outline=hx("#8A7052") + (160,), width=max(2, int(4 * lay.R)))
    for (cx_, cy_) in [(90, 90), (990, 90), (90, 1830), (990, 1830)]:
        lay.ell((cx_ - 11, cy_ - 11, cx_ + 11, cy_ + 11), hx("#8A7052"))
    lay.wobble(amp=1.0, seed=57)
    cv.paste(lay)
    P.bench(cv, 240, 1880, 240, 76, hx("#9A6B44"))
    P.basket(cv, 820, 1880, 120, 86, hx("#B8844E"), hx("#E2B46C"))


PLATES = {"title": title_bg, "moral": moral_bg}
for _i in range(1, 28):
    PLATES[f"s{_i:02d}"] = (lambda i: (lambda cv: EK.draw_scene(cv, PLAN[i - 1])))(_i)
ORDER = ["title"] + [f"s{i:02d}" for i in range(1, 28)] + ["moral"]
LOOK_FOR = {"title": "cool", "moral": None}
for _i in range(1, 28):
    LOOK_FOR[f"s{_i:02d}"] = "cool" if _i <= 9 else ("amber" if _i <= 18 else "moon")


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/downloads/kids-pipeline/episodes/ep11/images")
    ap.add_argument("--R", type=float, default=1.0)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    names = a.only.split(",") if a.only else ORDER
    for i, n in enumerate(names):
        cv = Canvas(R=a.R, seed=i + 81)
        PLATES[n](cv)
        EK.save_plate(cv, f"{a.out}/{n}.png", look=LOOK_FOR.get(n), vig=0.30, scrim=0.34)
        print("wrote", n, flush=True)


if __name__ == "__main__":
    main()
