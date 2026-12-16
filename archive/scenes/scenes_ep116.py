#!/usr/bin/env python3
"""scenes_ep116.py - «أُشارِكُ لُعَبي» - the ball Adil would not share.

New plates for this episode:
  yard_ball() - the walled yard: a plaster wall with a wooden gate, a bench, a
                ball on the ground and a hoop leaning on the wall, every object
                standing ON the ground line.
  yard_two()  - the same yard with the second (old) ball on the ground.
  yard_dusk() - the same yard at dusk for the evening scenes.
Cards sit on wall_clean(), a pale lavender plaster that exists in no earlier
episode (ep111 brick, ep112 warm boards, ep113 cool plaster, ep114 warm sand,
ep115 mint).

Rules: bases on GROUND; both cards on a bare wall; hard cuts; every caption's
named thing visible in its own frame.
"""
import math

import rig
from PIL import Image, ImageDraw
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep25 import room

ADIL = dict(kind="boy", s=1.22, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
AKH = dict(kind="boy", s=0.94, fig=dict(dress=hx("#E6DCC6"), vest=hx("#3F6A96")))
BOY = dict(kind="boy", s=1.10, fig=dict(dress=hx("#E2D8C2"), vest=hx("#5A7A8A")))
NEI2 = dict(kind="boy", s=1.06, fig=dict(dress=hx("#E8DED0"), vest=hx("#8A6A5A")))
UMM = dict(kind="granny", s=1.30, fig=dict(dress=hx("#B9C6BE")))
AB = dict(kind="man", s=1.32, fig=dict(robe=hx("#E4DECA"), vest=hx("#6A7A8A"),
                                      head="turban", beard_len="short"))

SC = 2.0
# pale lavender plaster - a fifth bare-wall tone, kept light for cardgate
WALL = (216, 208, 228)
WALL_D = (190, 182, 204)
YARD = (196, 204, 212)
YARD_D = (170, 178, 188)
EARTH = (172, 156, 130)
EARTH_D = (150, 134, 110)
WOOD = (170, 130, 90)
WOOD_D = (142, 106, 70)
BALL_R = (206, 92, 84)
BALL_W = (240, 234, 220)
HOOP = (120, 168, 176)


def P(*xy):
    return [(a * SC, b * SC) for a, b in xy]


def _ground(d, dusk=False):
    d.rectangle(P((0, GROUND), (1080, 1920)), fill=(150, 132, 110) if dusk else EARTH)
    for y in range(GROUND + 60, 1920, 110):
        d.rectangle(P((0, y), (1080, y + 6)), fill=(128, 112, 92) if dusk else EARTH_D)


def _pent(cx, cy, r, rot=-90):
    return [(cx + r * math.cos(math.radians(rot + 72 * k)),
             cy + r * math.sin(math.radians(rot + 72 * k))) for k in range(5)]


def _ball(d, x, y=None, r=44, kind="new"):
    """A football: the new one white with dark pentagons, the old one blue with
    a pale band. y=None puts it on the ground line, otherwise y is its centre."""
    cy = (GROUND - r) if y is None else y
    if kind == "new":
        d.ellipse(P((x - r, cy - r), (x + r, cy + r)), fill=(246, 246, 244))
        d.ellipse(P((x - r, cy - r), (x + r, cy + r)), outline=(64, 60, 58), width=int(5 * SC))
        d.polygon(P(*_pent(x, cy, r * 0.40)), fill=(56, 54, 52))
        for k in range(5):
            ang = math.radians(-90 + 72 * k)
            d.line(P((x + r * 0.40 * math.cos(ang), cy + r * 0.40 * math.sin(ang)),
                     (x + r * 0.92 * math.cos(ang), cy + r * 0.92 * math.sin(ang))),
                   fill=(70, 66, 64), width=int(5 * SC))
            d.polygon(P(*_pent(x + r * 0.78 * math.cos(ang), cy + r * 0.78 * math.sin(ang),
                               r * 0.26, rot=-90 + 72 * k)), fill=(56, 54, 52))
    else:
        d.ellipse(P((x - r, cy - r), (x + r, cy + r)), fill=(74, 116, 166))
        d.ellipse(P((x - r, cy - r), (x + r, cy + r)), outline=(44, 74, 112), width=int(5 * SC))
        d.arc(P((x - r * 0.95, cy - r * 0.55), (x + r * 0.95, cy + r * 1.45)), 200, 340,
              fill=(226, 232, 238), width=int(11 * SC))
        d.ellipse(P((x - r * 0.52, cy - r * 0.66), (x - r * 0.10, cy - r * 0.28)),
                  fill=(206, 222, 238))


def _bench(d):
    """A wooden bench with a backrest, its legs on the ground line."""
    seat = GROUND - 112
    d.rectangle(P((430, seat), (664, seat + 26)), fill=WOOD)
    d.rectangle(P((424, seat - 4), (670, seat + 6)), fill=WOOD_D)
    for lx in (446, 626):
        d.rectangle(P((lx, seat + 26), (lx + 24, GROUND)), fill=WOOD_D)
    # the backrest
    d.rectangle(P((430, seat - 190), (664, seat - 160)), fill=WOOD)
    d.rectangle(P((430, seat - 120), (664, seat - 96)), fill=WOOD)
    for lx in (446, 626):
        d.rectangle(P((lx, seat - 190), (lx + 24, seat + 4)), fill=WOOD_D)


def _hoop(d, x=986):
    """A hoop leaning against the wall, its rim on the ground."""
    d.ellipse(P((x - 58, GROUND - 150), (x + 46, GROUND)), outline=HOOP, width=int(14 * SC))


def _yard_base(dusk=False, behind=None):
    """Sky above, a low plaster wall in front, the gate, the bench and the hoop.
    `behind` is drawn after the sky and before the wall, so it appears behind it."""
    sky = (232, 198, 168) if dusk else (198, 216, 228)
    wall = (176, 158, 176) if dusk else YARD
    walld = (150, 134, 152) if dusk else YARD_D
    im = Image.new("RGB", (2160, 3840), sky)
    d = ImageDraw.Draw(im)
    if behind is not None:
        behind(d)
    d.rectangle(P((0, GROUND - 680), (1080, GROUND)), fill=wall)
    for y in range(GROUND - 680, GROUND, 140):
        d.rectangle(P((0, y), (1080, y + 6)), fill=walld)
    d.rectangle(P((0, GROUND - 700), (1080, GROUND - 680)), fill=walld)
    _ground(d, dusk)
    d.rectangle(P((0, GROUND - 18), (1080, GROUND + 8)), fill=walld)
    # the gate in the wall on the left
    d.rectangle(P((110, GROUND - 500), (330, GROUND)), fill=WOOD_D)
    d.rectangle(P((126, GROUND - 482), (314, GROUND)), fill=WOOD)
    d.rectangle(P((126, GROUND - 330), (314, GROUND - 316)), fill=WOOD_D)
    d.rectangle(P((126, GROUND - 180), (314, GROUND - 166)), fill=WOOD_D)
    d.ellipse(P((286, GROUND - 268), (306, GROUND - 248)), fill=(196, 170, 96))
    _bench(d)
    _hoop(d)
    return im, d


def yard_ball():
    """The yard with the new ball on the ground."""
    im, d = _yard_base()
    _ball(d, 800)
    return im


def yard_noball():
    """The yard with no ball: it is over the wall."""
    im, d = _yard_base()
    return im


def yard_air():
    """The yard with the new ball in the air above the wall."""
    im, d = _yard_base()
    for ax, ay, ar in ((880, GROUND - 740, 14), (846, GROUND - 706, 10), (818, GROUND - 686, 7)):
        d.ellipse(P((ax - ar, ay - ar), (ax + ar, ay + ar)), fill=(238, 230, 220))
    _ball(d, 930, y=GROUND - 830, r=52)
    return im


def _neighbour(d):
    """The neighbour behind the wall: head, shoulders and the arm that throws."""
    top = GROUND - 680
    # her dress and shoulders, drawn first and then covered by the wall
    d.rounded_rectangle(P((596, top - 150), (792, top + 240)), radius=40 * SC, fill=(198, 170, 198))
    d.ellipse(P((644, top - 232), (744, top - 132)), fill=(216, 184, 172))
    d.polygon(P((634, top - 190), (754, top - 190), (744, top - 236), (644, top - 236)),
              fill=(120, 96, 92))
    d.ellipse(P((668, top - 190), (680, top - 178)), fill=(70, 56, 52))
    d.ellipse(P((708, top - 190), (720, top - 178)), fill=(70, 56, 52))
    d.arc(P((676, top - 176), (712, top - 152)), 20, 160, fill=(150, 96, 92), width=int(5 * SC))
    # the sleeve and the forearm reaching over the wall, the open hand
    d.rounded_rectangle(P((740, top - 150), (866, top - 96)), radius=26 * SC, fill=(198, 170, 198))
    d.rounded_rectangle(P((840, top - 138), (944, top - 92)), radius=24 * SC, fill=(216, 184, 172))
    d.ellipse(P((916, top - 150), (1000, top - 66)), fill=(216, 184, 172))


def yard_throw():
    """The neighbour behind the wall, her arm over it, the new ball just thrown."""
    im, d = _yard_base(behind=_neighbour)
    _ball(d, 1000, y=GROUND - 800, r=48)
    return im


def yard_two():
    """The yard with the new ball and the old ball on the ground."""
    im, d = _yard_base()
    _ball(d, 720)
    _ball(d, 880, r=40, kind="old")
    return im


def yard_dusk():
    """The same yard at dusk, the new ball on the ground."""
    im, d = _yard_base(dusk=True)
    _ball(d, 800)
    return im


def home_room_ball_hand():
    """The home room with the new ball held out at chest height by the door."""
    im = room()
    d = ImageDraw.Draw(im)
    _ball(d, 772, y=GROUND - 292, r=64)
    return im


def home_room_ball():
    """The home room with the new ball resting on the floor by the wall."""
    im = room()
    d = ImageDraw.Draw(im)
    _ball(d, 924, r=44)
    return im


def fg_ball_adil():
    """The new ball held against Adil's chest, drawn as a foreground plate so it
    sits over the figure (scene 6)."""
    im = Image.new("RGBA", (2160, 3840), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    _ball(d, 580, y=1221, r=58)
    return im


def fg_ball_akh():
    """The old faded ball in the little brother's hands (scene 10)."""
    im = Image.new("RGBA", (2160, 3840), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    _ball(d, 560, y=1258, r=46, kind="old")
    return im


def fg_ball_brother():
    """The old blue ball in the little brother's outstretched hands (scene 10),
    drawn over the figures so it sits in front of him."""
    im = Image.new("RGBA", (2160, 3840), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    _ball(d, 756, y=1236, r=42, kind="old")
    return im


def wall_clean():
    """The bare lavender wall for both cards: nothing behind, nothing under."""
    im = Image.new("RGB", (2160, 3840), WALL)
    d = ImageDraw.Draw(im)
    d.rectangle(P((0, GROUND - 780), (1080, GROUND)), fill=WALL)
    _ground(d)
    d.rectangle(P((0, GROUND - 18), (1080, GROUND + 8)), fill=WALL_D)
    d.rectangle(P((0, GROUND - 560), (1080, GROUND - 552)), fill=WALL_D)
    return im


def home_room():
    return room()


DECOR = dict(yard_ball=yard_ball, yard_noball=yard_noball, yard_air=yard_air,
             yard_throw=yard_throw, yard_two=yard_two, yard_dusk=yard_dusk,
             wall_clean=wall_clean, home_room=home_room, home_room_ball=home_room_ball,
             home_room_ball_hand=home_room_ball_hand,
             fg_ball_adil=fg_ball_adil, fg_ball_akh=fg_ball_akh)

# cameras new for this episode (used so far: G/H, K/L/M, N/Q/R, B/C/D, E/F/J,
# A/I/O, A/S/T/U) - V wide, W mid, X close-up
V = dict(z=(1.02, 1.10), pan=(0.05, -0.03), y=0.06)
W = dict(z=(1.14, 1.24), pan=(-0.04, 0.02), y=0.12)
X = dict(z=(1.40, 1.52), pan=(0.02, -0.02), y=0.22)

SCENES = {
    1: dict(decor="home_room_ball_hand", cam=V, actors=[_actor(AB, 620, seed=1.2, arm_l=46, arm_r=88),
                                             _actor(ADIL, 400, seed=1.6, arm_l=72, arm_r=54)]),
    2: dict(decor="yard_ball", cam=V, actors=[_actor(ADIL, 620, seed=1.1, arm_l=58, arm_r=42)]),
    3: dict(decor="yard_ball", cam=W, actors=[_actor(ADIL, 600, seed=1.6, arm_l=54, arm_r=40),
                                             _actor(AKH, 400, seed=1.2, arm_l=52, arm_r=38)]),
    4: dict(decor="yard_ball", cam=X, actors=[_actor(ADIL, 520, seed=1.1, arm_l=50, arm_r=36)]),
    5: dict(decor="yard_ball", cam=V, actors=[_actor(ADIL, 620, seed=1.7, arm_l=54, arm_r=40),
                                             _actor(BOY, 430, seed=1.2, arm_l=48, arm_r=36),
                                             _actor(NEI2, 250, seed=1.6, arm_l=46, arm_r=34)]),
    6: dict(decor="yard_noball", cam=W, fg="fg_ball_adil", actors=[_actor(dict(ADIL, expr="sad"),
                                                     580, seed=1.1, arm_l=-30, arm_r=-30),
                                             _actor(dict(BOY, expr="worried"), 380, seed=1.7, arm_l=44, arm_r=34)]),
    7: dict(decor="yard_air", cam=V, actors=[_actor(ADIL, 640, seed=1.6, arm_l=64, arm_r=46)]),
    8: dict(decor="yard_noball", cam=X, actors=[_actor(ADIL, 520, seed=1.2, arm_l=56, arm_r=42)]),
    9: dict(decor="yard_noball", cam=W, actors=[_actor(dict(ADIL, expr="sad", fig=dict(ADIL["fig"], sit=0.85)),
                                                     545, y=GROUND - 201, seed=1.1, arm_l=34, arm_r=14)]),
    10: dict(decor="yard_noball", cam=V, fg="fg_ball_brother",
             actors=[_actor(dict(ADIL, expr="sad", fig=dict(ADIL["fig"], sit=0.85)),
                            545, y=GROUND - 201, seed=1.1, arm_l=34, arm_r=14),
                     _actor(dict(AKH, expr="happy"), 782, seed=1.7, flip=True,
                            arm_l=90, arm_r=96)]),
    11: dict(decor="yard_ball", cam=X, actors=[_actor(AKH, 500, seed=1.2, arm_l=58, arm_r=44)]),
    12: dict(decor="yard_ball", cam=W, actors=[_actor(ADIL, 600, seed=1.6, arm_l=46, arm_r=34),
                                              _actor(AKH, 420, seed=1.1, arm_l=52, arm_r=38)]),
    13: dict(decor="yard_ball", cam=V, actors=[_actor(ADIL, 590, seed=1.2, arm_l=58, arm_r=44),
                                              _actor(AKH, 400, seed=1.7, arm_l=54, arm_r=40)]),
    14: dict(decor="yard_ball", cam=W, actors=[_actor(ADIL, 560, seed=1.1, arm_l=54, arm_r=40),
                                              _actor(AKH, 400, seed=1.6, arm_l=50, arm_r=36),
                                              _actor(BOY, 250, seed=1.2, arm_l=48, arm_r=34)]),
    15: dict(decor="yard_ball", cam=V, actors=[_actor(ADIL, 600, seed=1.7, arm_l=58, arm_r=44),
                                              _actor(AKH, 460, seed=1.1, arm_l=52, arm_r=38),
                                              _actor(BOY, 330, seed=1.6, arm_l=48, arm_r=36),
                                              _actor(NEI2, 190, seed=1.2, arm_l=46, arm_r=34)]),
    16: dict(decor="yard_throw", cam=V, actors=[_actor(ADIL, 600, seed=1.1, arm_l=58, arm_r=44),
                                             _actor(AKH, 450, seed=1.6, arm_l=52, arm_r=38),
                                             _actor(BOY, 300, seed=1.2, arm_l=48, arm_r=36)]),
    17: dict(decor="yard_two", cam=X, actors=[_actor(ADIL, 520, seed=1.7, arm_l=60, arm_r=46)]),
    18: dict(decor="yard_two", cam=W, actors=[_actor(ADIL, 580, seed=1.1, arm_l=54, arm_r=40),
                                             _actor(AKH, 400, seed=1.6, arm_l=50, arm_r=36)]),
    19: dict(decor="yard_two", cam=V, actors=[_actor(ADIL, 600, seed=1.2, arm_l=58, arm_r=44),
                                             _actor(AKH, 450, seed=1.7, arm_l=52, arm_r=38),
                                             _actor(BOY, 300, seed=1.1, arm_l=48, arm_r=36)]),
    20: dict(decor="yard_two", cam=W, actors=[_actor(ADIL, 580, seed=1.6, arm_l=56, arm_r=42),
                                             _actor(BOY, 400, seed=1.2, arm_l=50, arm_r=38),
                                             _actor(NEI2, 240, seed=1.7, arm_l=46, arm_r=34)]),
    21: dict(decor="yard_ball", cam=W, actors=[_actor(AKH, 560, seed=1.1, arm_l=60, arm_r=46),
                                              _actor(ADIL, 380, seed=1.6, arm_l=52, arm_r=38)]),
    22: dict(decor="yard_ball", cam=V, actors=[_actor(AKH, 560, seed=1.2, arm_l=58, arm_r=44),
                                              _actor(ADIL, 430, seed=1.7, arm_l=54, arm_r=40),
                                              _actor(BOY, 280, seed=1.1, arm_l=50, arm_r=36)]),
    23: dict(decor="yard_dusk", cam=V, actors=[_actor(ADIL, 560, seed=1.6, arm_l=52, arm_r=38),
                                              _actor(AB, 220, seed=1.2, arm_l=58, arm_r=44)]),
    24: dict(decor="yard_dusk", cam=W, actors=[_actor(ADIL, 580, seed=1.1, arm_l=58, arm_r=44),
                                              _actor(AKH, 420, seed=1.7, arm_l=52, arm_r=38)]),
    25: dict(decor="home_room_ball", cam=W, actors=[_actor(UMM, 600, seed=1.2, arm_l=54, arm_r=40),
                                              _actor(ADIL, 430, seed=1.6, arm_l=48, arm_r=36)]),
    26: dict(decor="yard_ball", cam=V, actors=[_actor(BOY, 260, seed=1.1, arm_l=52, arm_r=38),
                                              _actor(NEI2, 130, seed=1.6, arm_l=46, arm_r=34)]),
    27: dict(decor="yard_ball", cam=W, actors=[_actor(ADIL, 600, seed=1.7, arm_l=60, arm_r=46),
                                              _actor(AKH, 440, seed=1.2, arm_l=52, arm_r=38),
                                              _actor(BOY, 290, seed=1.6, arm_l=48, arm_r=36)]),
}


def title_card():
    return wall_clean()


def moral_card():
    return wall_clean()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep116/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
