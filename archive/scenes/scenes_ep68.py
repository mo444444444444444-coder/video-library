#!/usr/bin/env python3
"""scenes_ep68.py - «لا نُضيِعُ الكَهرباء» - the lamp nobody switched off.

The same room Adil had in ep67 (scenes_ep25.room palette), rebuilt here with the
hanging lantern switchable, a wireless set on the dakka, and a night palette for the
power cut. Outside: the dusk yard for the grandfather's talk, the bright morning home
at the end.
"""
import rig
from paperart import Canvas, hx

from scenes_ep24 import GROUND, BAND_Y, _actor
from scenes_ep27 import yard_dusk
from scenes_ep32 import _glow, _candle, home_morning

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
UMM = dict(kind="granny", s=1.34, fig=dict(dress=hx("#B9C6BE")))
ABU = dict(kind="man", s=1.44, fig=dict(robe=hx("#5A6472"), vest=hx("#4A3A2A")))
JADD = dict(kind="man", s=1.44, fig=dict(age="elder", robe=hx("#6A5A46"), vest=hx("#4A3A2A")))

FLOOR_Y = 1248
DAKKA_TOP = 1430


def _radio(cv, x, base, on=True, s=1.0):
    """A wooden wireless set: speaker grille, dial, two knobs, antenna, and the
    sound waves only while it plays."""
    lay = cv.layer((x - 90 * s, base - 150 * s, x + 90 * s, base + 12 * s))
    lay.ell((x - 70 * s, base - 4 * s, x + 70 * s, base + 12 * s), (120, 90, 62))
    lay.rr((x - 66 * s, base - 100 * s, x + 66 * s, base - 2 * s), 12 * s, (100, 72, 50))
    lay.rr((x - 58 * s, base - 92 * s, x + 58 * s, base - 10 * s), 9 * s, (168, 126, 84))
    lay.ell((x - 46 * s, base - 82 * s, x + 4 * s, base - 24 * s), (214, 186, 142))
    lay.ell((x - 40 * s, base - 76 * s, x - 2 * s, base - 30 * s), (176, 146, 108))
    lay.rr((x + 16 * s, base - 80 * s, x + 50 * s, base - 46 * s), 4 * s,
           (250, 236, 196) if on else (198, 190, 172))
    lay.rr((x + 18 * s, base - 38 * s, x + 30 * s, base - 18 * s), 3 * s, (86, 64, 46))
    lay.rr((x + 38 * s, base - 38 * s, x + 50 * s, base - 18 * s), 3 * s, (86, 64, 46))
    lay.line([(x + 50 * s, base - 96 * s), (x + 74 * s, base - 142 * s)], 4 * s, (110, 84, 60))
    cv.paste(lay)
    if on:
        for rr in (28, 44, 60):
            lay2 = cv.layer((x + 76 * s - rr, base - 74 * s - rr,
                             x + 76 * s + rr, base - 74 * s + rr))
            lay2.arc((x + 76 * s - rr, base - 74 * s - rr,
                      x + 76 * s + rr, base - 74 * s + rr),
                     -42, 42, max(3, int(4 * s)), (250, 214, 148))
            cv.paste(lay2)


def _room(seed, day=True, lamp=True, radio=None, candle=False, moon=False):
    """One interior: plaster wall, boards on the floor, window, hanging lantern,
    dakka and carpet. day=False gives the same room after dark."""
    cv = Canvas(R=2.0, seed=seed)
    if day:
        stops = [(0.0, hx("#DCC49E")), (0.28, hx("#E6D2AE")), (0.60, hx("#DCC09A")),
                 (0.648, hx("#D8BC96")), (0.66, hx("#7A5734")), (1.0, hx("#5E4126"))]
        skirt, sline = (140, 98, 60), (150, 108, 68)
        boards = ((110, 78, 46), (96, 68, 40))
        frame, glass = (116, 80, 52), (252, 246, 218)
        wall_c = (231, 212, 177)
    else:
        stops = [(0.0, hx("#34303E")), (0.28, hx("#3E3A4A")), (0.60, hx("#3A3646")),
                 (0.648, hx("#363242")), (0.66, hx("#5E4830")), (1.0, hx("#4C3826"))]
        skirt, sline = (108, 88, 64), (116, 96, 70)
        boards = ((100, 80, 56), (88, 70, 48))
        frame, glass = (58, 48, 44), (34, 44, 66)
        wall_c = (58, 54, 66)
    cv.fill_grad(stops)
    lay = cv.layer((-40, FLOOR_Y - 6, 1140, FLOOR_Y + 60))
    lay.rr((-40, FLOOR_Y - 6, 1140, FLOOR_Y + 24), 0, skirt)
    lay.rr((-40, FLOOR_Y + 24, 1140, FLOOR_Y + 31), 0, sline)
    cv.paste(lay)
    lay = cv.layer((-40, FLOOR_Y + 54, 1140, 1920))
    for i, y in enumerate(range(FLOOR_Y + 96, 1920, 92)):
        lay.rr((-40, y, 1140, y + 5), 0, boards[i % 2])
    cv.paste(lay)
    lay = cv.layer((120, 470, 620, 1100))
    lay.rr((150, 500, 590, 1080), 8, frame)
    lay.rr((178, 528, 562, 1052), 4, glass)
    if moon:
        lay.ell((240, 596, 356, 712), (238, 236, 214))
    lay.rr((356, 528, 384, 1052), 0, frame)
    lay.rr((178, 776, 562, 804), 0, frame)
    lay.rr((132, 480, 608, 508), 6, (148, 108, 70) if day else (78, 64, 58))
    lay.rr((132, 1072, 608, 1100), 6, (148, 108, 70) if day else (78, 64, 58))
    cv.paste(lay)
    lay = cv.layer((600, 340, 1040, 940))
    cx, cy = 820, 620
    if lamp:
        for k in range(16):
            rr = 230 - k * 12
            f = (k / 15.0) ** 1.6
            c = tuple(int(wall_c[i] * (1 - f) + (252, 226, 164)[i] * f) for i in range(3))
            lay.ell((cx - rr, cy - rr, cx + rr, cy + rr), c)
    lay.rr((814, 340, 826, 540), 4, (92, 68, 44) if day else (62, 50, 44))
    lay.rr((760, 536, 880, 704), 14, (252, 216, 140) if lamp else (156, 148, 132))
    lay.rr((744, 522, 896, 546), 6, (116, 84, 54) if day else (78, 60, 48))
    lay.rr((744, 696, 896, 720), 6, (116, 84, 54) if day else (78, 60, 48))
    lay.rr((814, 470, 826, 536), 3, (150, 110, 72) if day else (86, 68, 54))
    cv.paste(lay)
    lay = cv.layer((690, 1300, 1140, 1640))
    lay.rr((720, DAKKA_TOP, 1120, 1490), 8, (176, 132, 90) if day else (108, 84, 62))
    lay.rr((720, DAKKA_TOP - 10, 1120, DAKKA_TOP + 10), 6, (196, 152, 106) if day else (124, 96, 70))
    for x in (742, 1058):
        lay.rr((x, 1486, x + 34, 1606), 4, (146, 106, 70) if day else (92, 72, 54))
    lay.rr((720, 1484, 1120, 1502), 4, (162, 120, 80) if day else (100, 78, 58))
    cv.paste(lay)
    lay = cv.layer((60, 1480, 1040, 1830))
    lay.poly([(200, 1500), (880, 1500), (1010, 1810), (60, 1810)], (128, 66, 58))
    lay.poly([(238, 1522), (842, 1522), (958, 1786), (110, 1786)], (166, 92, 78))
    for i in range(6):
        x0 = 300 + i * 96
        lay.poly([(x0, 1534), (x0 + 44, 1534), (x0 + 56, 1774), (x0 + 8, 1774)],
                 (204, 138, 106) if i % 2 else (124, 66, 58))
    cv.paste(lay)
    lay = cv.layer((880, 1640, 1140, 1920))
    lay.rr((908, 1688, 1120, 1744), 12, (150, 108, 72) if day else (96, 74, 56))
    lay.rr((908, 1680, 1120, 1696), 8, (172, 126, 84) if day else (108, 84, 62))
    for x in (926, 1074):
        lay.rr((x, 1740, x + 22, 1920), 4, (122, 88, 58) if day else (80, 62, 46))
    cv.paste(lay)
    if radio is not None:
        _radio(cv, 930, DAKKA_TOP, on=radio, s=1.0)
    if candle:
        _glow(cv, 930, DAKKA_TOP - 34, r=56, strength=1.5)
        _candle(cv, 930, DAKKA_TOP, s=1.05, lit=True)
    return cv.img


def room_day():
    """Adil's room in the evening, the lantern burning and the book open."""
    return _room(7001, day=True, lamp=True)


def room_day_off():
    """The same room with the lantern dark and the window still bright."""
    return _room(7001, day=True, lamp=False)


def room_radio_on():
    """The room with nobody in it and the wireless still playing."""
    return _room(7011, day=True, lamp=False, radio=True)


def room_radio_off():
    """The same room, the wireless silent."""
    return _room(7011, day=True, lamp=False, radio=False)


def home_night():
    """After the power went: no light at all, only the moon in the window."""
    return _room(7021, day=False, lamp=False, moon=True)


def home_night_candle():
    """The same night room with the candle on the dakka."""
    return _room(7021, day=False, lamp=False, candle=True, moon=True)


def courtyard_dusk():
    """The yard at dusk, where the grandfather sits."""
    return yard_dusk()


DECOR = dict(room_day=room_day, room_day_off=room_day_off,
             room_radio_on=room_radio_on, room_radio_off=room_radio_off,
             home_night=home_night, home_night_candle=home_night_candle,
             courtyard_dusk=courtyard_dusk, home_morning=home_morning)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="room_day", cam=A, actors=[_actor(ADIL, 640, seed=1.1, arm_l=68, arm_r=44)]),
    2: dict(decor="room_day", cam=B, actors=[_actor(ADIL, 640, seed=1.6, arm_l=48, arm_r=42)]),
    3: dict(decor="room_day", cam=C, actors=[_actor(UMM, 660, seed=1.2, arm_l=58, arm_r=46)]),
    4: dict(decor="room_day", cam=D, actors=[_actor(UMM, 650, seed=1.7, arm_l=64, arm_r=48)]),
    5: dict(decor="room_day", cam=E, actors=[_actor(ADIL, 660, seed=1.3, arm_l=52, arm_r=44)]),
    6: dict(decor="room_radio_on", cam=F, actors=[]),
    7: dict(decor="room_radio_on", cam=A, actors=[_actor(UMM, 640, seed=1.1, arm_l=56, arm_r=46)]),
    8: dict(decor="courtyard_dusk", cam=B, actors=[_actor(ADIL, 640, seed=1.5, arm_l=50, arm_r=44)]),
    9: dict(decor="courtyard_dusk", cam=C, actors=[_actor(JADD, 660, seed=1.2, arm_l=58, arm_r=48)]),
    10: dict(decor="courtyard_dusk", cam=D, actors=[_actor(JADD, 650, seed=1.8, arm_l=62, arm_r=48)]),
    11: dict(decor="courtyard_dusk", cam=E, actors=[_actor(ADIL, 660, seed=1.1, arm_l=54, arm_r=44)]),
    12: dict(decor="courtyard_dusk", cam=F, actors=[_actor(JADD, 650, seed=1.6, arm_l=66, arm_r=50)]),
    13: dict(decor="courtyard_dusk", cam=A, actors=[_actor(JADD, 640, seed=1.3, arm_l=58, arm_r=48)]),
    14: dict(decor="courtyard_dusk", cam=B, actors=[_actor(ADIL, 650, seed=1.9, arm_l=56, arm_r=44)]),
    15: dict(decor="courtyard_dusk", cam=C, actors=[_actor(JADD, 640, seed=1.2, arm_l=70, arm_r=50)]),
    16: dict(decor="courtyard_dusk", cam=D, actors=[_actor(ADIL, 650, seed=1.7, arm_l=46, arm_r=42)]),
    17: dict(decor="home_night", cam=E, actors=[]),
    18: dict(decor="home_night", cam=F, actors=[_actor(UMM, 640, seed=1.1, arm_l=64, arm_r=48)]),
    19: dict(decor="home_night_candle", cam=A, actors=[_actor(ADIL, 640, seed=1.5, arm_l=72, arm_r=46)]),
    20: dict(decor="home_night_candle", cam=B, actors=[_actor(ABU, 630, seed=1.8, arm_l=58, arm_r=48)]),
    21: dict(decor="room_day_off", cam=C, actors=[_actor(ADIL, 640, seed=1.2, arm_l=52, arm_r=42)]),
    22: dict(decor="room_day_off", cam=D, actors=[_actor(ADIL, 650, seed=1.6, arm_l=64, arm_r=44)]),
    23: dict(decor="room_radio_off", cam=E, actors=[_actor(ADIL, 640, seed=1.1, arm_l=66, arm_r=44)]),
    24: dict(decor="room_day_off", cam=F, actors=[_actor(ADIL, 630, seed=1.7, arm_l=50, arm_r=42)]),
    25: dict(decor="home_morning", cam=A, actors=[_actor(UMM, 660, seed=1.3, arm_l=56, arm_r=46)]),
    26: dict(decor="home_morning", cam=B, actors=[_actor(JADD, 650, seed=1.8, arm_l=58, arm_r=48)]),
    27: dict(decor="home_morning", cam=C, actors=[_actor(ADIL, 660, seed=1.2, arm_l=62, arm_r=44)]),
}


def title_card():
    return room_day()


def moral_card():
    return home_morning()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep68/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
