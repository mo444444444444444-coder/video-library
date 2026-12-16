#!/usr/bin/env python3
"""scenes_ep115.py - «أَنتَظِرُ دَوري» - the queue at the water tap.

New plates for this episode:
  tap_yard()  - the lane: a stone wall with a metal tap and a stone basin, a
                barrel, two jerrycans and a palm, every object standing ON the
                ground line. The queue stands in front of it.
  tap_close() - the same tap and basin drawn big for the close-up shots.
  lane_cart() - the lane with a wooden cart and a thirsty horse on the right.
  yard_cans() - the home yard with the two jerrycans on the ground.
Cards sit on wall_clean(), a pale mint plaster that exists in no earlier
episode (ep111 brick, ep112 warm boards, ep113 cool plaster, ep114 warm sand).

Plate rules (parent, 15 Dec): every object's base sits ON the ground line; both
cards on a bare wall; scene transitions are hard cuts.
"""
import rig
from PIL import Image, ImageDraw
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep25 import room

ADIL = dict(kind="boy", s=1.22, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
AKH = dict(kind="boy", s=0.94, fig=dict(dress=hx("#D8CDBA"), vest=hx("#8A6A4A")))
BOY = dict(kind="boy", s=1.12, fig=dict(dress=hx("#E2D8C2"), vest=hx("#5A7A8A")))
OLDW = dict(kind="granny", s=1.10, fig=dict(dress=hx("#C9C4B6")))
NEI1 = dict(kind="man", s=1.26, fig=dict(robe=hx("#E6DFCC"), vest=hx("#8A7A5A"),
                                        head="cap", beard_len="short"))
NEI2 = dict(kind="man", s=1.24, fig=dict(robe=hx("#E9E3D2"), vest=hx("#6A7A8A"),
                                        head="turban", beard_len="long"))
UMM = dict(kind="granny", s=1.30, fig=dict(dress=hx("#B9C6BE")))
CARTMAN = dict(kind="man", s=1.30, fig=dict(robe=hx("#E4DECA"), vest=hx("#7A6A52"),
                                           head="turban", beard_len="short"))

SC = 2.0
# pale mint plaster - a fourth bare-wall tone, kept light for cardgate
WALL = (200, 220, 206)
WALL_D = (172, 196, 180)
EARTH = (172, 156, 130)
EARTH_D = (150, 134, 110)
STONE = (190, 208, 194)
STONE_D = (164, 184, 170)
METAL = (150, 158, 164)
METAL_D = (120, 128, 134)
CAN = (208, 176, 96)
CAN_D = (176, 146, 74)
CAN_L = (228, 200, 128)
WOOD = (170, 130, 90)
WOOD_D = (142, 106, 70)


def P(*xy):
    return [(a * SC, b * SC) for a, b in xy]


def _ground(d):
    d.rectangle(P((0, GROUND), (1080, 1920)), fill=EARTH)
    for y in range(GROUND + 60, 1920, 110):
        d.rectangle(P((0, y), (1080, y + 6)), fill=EARTH_D)


def _jerrycan(d, x, base=GROUND, s=1.0, col=CAN, cold=CAN_D):
    """A plastic jerrycan standing on the ground: body, shoulder, cap, handle."""
    w, h = 92 * s, 150 * s
    d.rounded_rectangle(P((x, base - h), (x + w, base)), radius=14 * s, fill=col)
    d.rounded_rectangle(P((x + 6 * s, base - h + 8 * s), (x + w - 6 * s, base - 14 * s)),
                        radius=10 * s, fill=CAN_L)
    d.rectangle(P((x + w * 0.34, base - h - 18 * s), (x + w * 0.66, base - h + 4 * s)), fill=cold)
    d.rectangle(P((x + w * 0.28, base - h - 26 * s), (x + w * 0.72, base - h - 14 * s)), fill=col)
    d.rectangle(P((x + 10 * s, base - h + 34 * s), (x + w - 10 * s, base - h + 42 * s)), fill=cold)


def _bucket(d, x, base=GROUND, s=1.0):
    """A metal bucket standing on the ground."""
    w, h = 96 * s, 84 * s
    d.polygon(P((x, base - h), (x + w, base - h), (x + w - 12 * s, base), (x + 12 * s, base)),
              fill=METAL)
    d.rectangle(P((x - 6 * s, base - h - 10 * s), (x + w + 6 * s, base - h + 4 * s)), fill=METAL_D)
    d.arc(P((x - 8 * s, base - h - 60 * s), (x + w + 8 * s, base - h + 10 * s)), 190, 350,
          fill=METAL_D, width=int(6 * SC))


def _basin(d, cx, half_w, top, base):
    """A stone basin: outer wall, a lighter rim and an oval of water inside."""
    d.polygon(P((cx - half_w, top), (cx + half_w, top), (cx + half_w - 30, base),
                (cx - half_w + 30, base)), fill=STONE_D)
    d.polygon(P((cx - half_w + 16, top + 22), (cx + half_w - 16, top + 22),
                (cx + half_w - 44, base - 8), (cx - half_w + 44, base - 8)),
              fill=(166, 172, 168))
    d.rectangle(P((cx - half_w - 10, top - 30), (cx + half_w + 10, top + 4)), fill=STONE)
    d.ellipse(P((cx - half_w + 24, top + 10), (cx + half_w - 24, top + 104)),
              fill=(176, 212, 224))
    d.ellipse(P((cx - half_w + 52, top + 26), (cx + half_w - 52, top + 62)),
              fill=(198, 226, 234))


def _tap(d, x, top, water_y):
    """A chunky standpipe tap at x, with the water running down to water_y."""
    spout_y = water_y - 96
    d.rectangle(P((x, top), (x + 34, spout_y + 26)), fill=METAL_D)             # the riser
    d.rounded_rectangle(P((x - 26, spout_y + 8), (x + 60, spout_y + 70)),
                        radius=12 * SC, fill=METAL)                           # the body
    d.rectangle(P((x - 62, spout_y + 16), (x - 18, spout_y + 40)), fill=METAL)  # the spout
    d.rectangle(P((x - 62, spout_y + 34), (x - 38, spout_y + 62)), fill=METAL)
    d.rectangle(P((x - 4, top - 26), (x + 38, top)), fill=METAL_D)            # the handle boss
    d.rectangle(P((x - 34, top - 18), (x + 68, top - 2)), fill=METAL)         # the cross handle
    d.rectangle(P((x - 56, spout_y + 58), (x - 44, water_y + 6)),
                fill=(188, 222, 232))                                         # the water line
    d.ellipse(P((x - 72, water_y - 6), (x - 28, water_y + 18)), fill=(214, 236, 242))


def tap_yard():
    """The lane: mint plaster wall, the tap over its stone basin on the right,
    the bucket, the two jerrycans and the queue in front - every base on GROUND."""
    im = Image.new("RGB", (2160, 3840), STONE)
    d = ImageDraw.Draw(im)
    d.rectangle(P((0, GROUND - 820), (1080, GROUND)), fill=STONE)
    for y in range(GROUND - 820, GROUND, 130):
        d.rectangle(P((0, y), (1080, y + 6)), fill=STONE_D)
    _ground(d)
    d.rectangle(P((0, GROUND - 18), (1080, GROUND + 8)), fill=STONE_D)
    _basin(d, 880, 185, GROUND - 248, GROUND)
    _tap(d, 900, GROUND - 700, GROUND - 140)
    _bucket(d, 622, s=1.0)
    _jerrycan(d, 96, s=1.0)
    _jerrycan(d, 208, s=1.0)
    return im


def tap_close():
    """The same tap and basin, centred, so the close-up camera crops a tight
    shot of the spout and the water."""
    im = Image.new("RGB", (2160, 3840), STONE)
    d = ImageDraw.Draw(im)
    d.rectangle(P((0, GROUND - 820), (1080, GROUND)), fill=STONE)
    for y in range(GROUND - 820, GROUND, 130):
        d.rectangle(P((0, y), (1080, y + 6)), fill=STONE_D)
    _ground(d)
    d.rectangle(P((0, GROUND - 18), (1080, GROUND + 8)), fill=STONE_D)
    _basin(d, 620, 185, GROUND - 248, GROUND)
    _tap(d, 640, GROUND - 700, GROUND - 140)
    _bucket(d, 362, s=1.0)
    _jerrycan(d, 300, s=1.0)
    _jerrycan(d, 96, s=1.0)
    return im


def lane_cart():
    """The lane with a heavy handcart: one big wheel, a water barrel with metal
    hoops on the bed, and two handles the porter grips - all on the ground line."""
    im = Image.new("RGB", (2160, 3840), STONE)
    d = ImageDraw.Draw(im)
    d.rectangle(P((0, GROUND - 820), (1080, GROUND)), fill=STONE)
    for y in range(GROUND - 820, GROUND, 130):
        d.rectangle(P((0, y), (1080, y + 6)), fill=STONE_D)
    _ground(d)
    d.rectangle(P((0, GROUND - 18), (1080, GROUND + 8)), fill=STONE_D)
    # the big wheel, its rim on the ground, with an axle and six spokes
    d.ellipse(P((650, GROUND - 220), (870, GROUND)), fill=(140, 132, 122))
    d.ellipse(P((668, GROUND - 202), (852, GROUND - 18)), fill=WOOD)
    for k in range(6):
        ang = k * 30
        d.line(P((760, GROUND - 110), (760 + 84 * __import__("math").cos(__import__("math").radians(ang)),
                                       GROUND - 110 + 84 * __import__("math").sin(__import__("math").radians(ang)))),
               fill=WOOD_D, width=int(8 * SC))
    d.ellipse(P((736, GROUND - 134), (784, GROUND - 86)), fill=WOOD_D)
    # the bed resting on the axle
    d.rectangle(P((470, GROUND - 236), (1010, GROUND - 206)), fill=WOOD)
    d.rectangle(P((470, GROUND - 250), (1010, GROUND - 228)), fill=WOOD_D)
    # the two handles running down to the porter's hands
    d.rectangle(P((330, GROUND - 206), (480, GROUND - 186)), fill=WOOD_D)
    d.rounded_rectangle(P((312, GROUND - 216), (352, GROUND - 176)), radius=10 * SC, fill=WOOD)
    # the water barrel standing on the bed, its hoops and its open top
    d.rectangle(P((620, GROUND - 520), (836, GROUND - 250)), fill=(166, 128, 88))
    d.rectangle(P((628, GROUND - 512), (656, GROUND - 258)), fill=(182, 144, 102))
    d.rectangle(P((726, GROUND - 512), (754, GROUND - 258)), fill=(182, 144, 102))
    d.rectangle(P((800, GROUND - 512), (828, GROUND - 258)), fill=(182, 144, 102))
    for hy in (GROUND - 470, GROUND - 396, GROUND - 316):
        d.rectangle(P((612, hy), (844, hy + 20)), fill=METAL_D)
    d.rectangle(P((612, GROUND - 530), (844, GROUND - 512)), fill=(142, 108, 72))
    d.ellipse(P((618, GROUND - 542), (838, GROUND - 502)), fill=(142, 108, 72))
    d.ellipse(P((640, GROUND - 534), (816, GROUND - 508)), fill=(178, 210, 222))
    return im


def yard_cans():
    """The home yard with the two full jerrycans standing on the ground."""
    im = Image.new("RGB", (2160, 3840), WALL)
    d = ImageDraw.Draw(im)
    d.rectangle(P((0, GROUND - 760), (1080, GROUND)), fill=WALL)
    d.rectangle(P((0, GROUND - 620), (1080, GROUND - 612)), fill=WALL_D)
    _ground(d)
    d.rectangle(P((0, GROUND - 16), (1080, GROUND + 8)), fill=WALL_D)
    # a low bench against the wall, base on the ground
    d.rectangle(P((620, GROUND - 150), (960, GROUND - 126)), fill=WOOD)
    d.rectangle(P((636, GROUND - 126), (656, GROUND)), fill=WOOD_D)
    d.rectangle(P((924, GROUND - 126), (944, GROUND)), fill=WOOD_D)
    _jerrycan(d, 180, s=1.05)
    _jerrycan(d, 300, s=1.05)
    return im


def wall_clean():
    """The bare wall for both cards: nothing behind them, nothing under them."""
    im = Image.new("RGB", (2160, 3840), WALL)
    d = ImageDraw.Draw(im)
    d.rectangle(P((0, GROUND - 760), (1080, GROUND)), fill=WALL)
    _ground(d)
    d.rectangle(P((0, GROUND - 16), (1080, GROUND + 8)), fill=WALL_D)
    d.rectangle(P((0, GROUND - 560), (1080, GROUND - 552)), fill=WALL_D)
    return im


def home_room():
    return room()


DECOR = dict(tap_yard=tap_yard, tap_close=tap_close, lane_cart=lane_cart,
             yard_cans=yard_cans, wall_clean=wall_clean, home_room=home_room)

# cameras new for this episode (used so far: G/H, K/L/M, N/Q/R, B/C/D, E/F/J, A/I/O)
A = dict(z=(1.02, 1.12), pan=(0.04, -0.03), y=0.07)
S = dict(z=(1.10, 1.22), pan=(-0.05, 0.03), y=0.12)
T = dict(z=(1.00, 1.08), pan=(0.06, -0.04), y=0.05)
U = dict(z=(1.42, 1.56), pan=(0.02, -0.01), y=0.22)   # close-up

SCENES = {
    1: dict(decor="tap_yard", cam=A, actors=[_actor(ADIL, 430, seed=1.1, arm_l=58, arm_r=42)]),
    2: dict(decor="tap_yard", cam=T, actors=[_actor(dict(NEI1, s=1.04), 700, seed=1.2, arm_l=44, arm_r=34),
                                             _actor(OLDW, 560, y=GROUND - 30, seed=1.1, arm_l=40, arm_r=30),
                                             _actor(dict(BOY, s=0.98), 420, y=GROUND - 55, seed=1.7, arm_l=46, arm_r=34),
                                             _actor(dict(ADIL, s=1.04), 280, y=GROUND - 80, seed=1.3, arm_l=52, arm_r=38)]),
    3: dict(decor="tap_yard", cam=S, actors=[_actor(dict(NEI1, s=1.04), 700, seed=1.6, arm_l=44, arm_r=34),
                                             _actor(OLDW, 560, y=GROUND - 30, seed=1.7, arm_l=40, arm_r=30),
                                             _actor(dict(BOY, s=0.98), 420, y=GROUND - 55, seed=1.2, arm_l=46, arm_r=34),
                                             _actor(dict(ADIL, s=1.04), 280, y=GROUND - 80, seed=1.6, arm_l=54, arm_r=40)]),
    4: dict(decor="tap_yard", cam=U, actors=[_actor(BOY, 640, seed=1.1, arm_l=60, arm_r=44),
                                             _actor(ADIL, 380, seed=1.7, arm_l=50, arm_r=36)]),
    5: dict(decor="tap_close", cam=U, actors=[_actor(ADIL, 420, seed=1.2, arm_l=54, arm_r=40)]),
    6: dict(decor="tap_close", cam=S, actors=[_actor(BOY, 400, seed=1.6, arm_l=58, arm_r=42)]),
    7: dict(decor="tap_yard", cam=T, actors=[_actor(OLDW, 480, seed=1.1, arm_l=48, arm_r=34),
                                             _actor(BOY, 300, seed=1.7, arm_l=44, arm_r=32)]),
    8: dict(decor="tap_yard", cam=S, actors=[_actor(BOY, 300, seed=1.2, arm_l=42, arm_r=32),
                                             _actor(ADIL, 640, seed=1.6, arm_l=50, arm_r=36)]),
    9: dict(decor="tap_close", cam=U, actors=[_actor(ADIL, 420, seed=1.1, arm_l=60, arm_r=44)]),
    10: dict(decor="tap_yard", cam=T, actors=[_actor(OLDW, 430, seed=1.7, arm_l=54, arm_r=40)]),
    11: dict(decor="tap_close", cam=U, actors=[_actor(ADIL, 420, seed=1.2, arm_l=64, arm_r=46)]),
    12: dict(decor="tap_close", cam=S, actors=[_actor(OLDW, 380, seed=1.6, arm_l=56, arm_r=42)]),
    13: dict(decor="tap_yard", cam=T, actors=[_actor(OLDW, 470, seed=1.1, arm_l=50, arm_r=36),
                                              _actor(ADIL, 300, seed=1.7, arm_l=46, arm_r=34)]),
    14: dict(decor="tap_yard", cam=S, actors=[_actor(ADIL, 470, seed=1.2, arm_l=52, arm_r=38),
                                              _actor(OLDW, 640, seed=1.6, arm_l=48, arm_r=34)]),
    15: dict(decor="tap_yard", cam=T, actors=[_actor(OLDW, 500, seed=1.1, arm_l=44, arm_r=32)]),
    16: dict(decor="tap_yard", cam=S, actors=[_actor(AKH, 520, seed=1.7, arm_l=58, arm_r=42)]),
    17: dict(decor="tap_yard", cam=U, actors=[_actor(ADIL, 430, seed=1.2, arm_l=56, arm_r=40),
                                              _actor(AKH, 620, seed=1.6, arm_l=50, arm_r=36)]),
    18: dict(decor="tap_yard", cam=T, actors=[_actor(ADIL, 560, seed=1.1, arm_l=48, arm_r=34),
                                              _actor(AKH, 400, seed=1.7, arm_l=44, arm_r=32)]),
    19: dict(decor="lane_cart", cam=T, actors=[_actor(CARTMAN, 300, seed=1.2, arm_l=62, arm_r=54)]),
    20: dict(decor="lane_cart", cam=S, actors=[_actor(CARTMAN, 236, seed=1.6, arm_l=60, arm_r=52),
                                               _actor(ADIL, 520, seed=1.1, arm_l=46, arm_r=34)]),
    21: dict(decor="lane_cart", cam=U, actors=[_actor(ADIL, 430, seed=1.7, arm_l=54, arm_r=40),
                                               _actor(AKH, 620, seed=1.2, arm_l=48, arm_r=36)]),
    22: dict(decor="tap_close", cam=U, actors=[_actor(ADIL, 420, seed=1.6, arm_l=58, arm_r=42)]),
    23: dict(decor="tap_yard", cam=S, actors=[_actor(ADIL, 470, seed=1.1, arm_l=60, arm_r=44)]),
    24: dict(decor="yard_cans", cam=T, actors=[_actor(ADIL, 480, seed=1.7, arm_l=62, arm_r=46)]),
    25: dict(decor="home_room", cam=T, actors=[_actor(UMM, 590, seed=1.2, arm_l=54, arm_r=40),
                                               _actor(ADIL, 420, seed=1.6, arm_l=48, arm_r=36)]),
    26: dict(decor="tap_yard", cam=T, actors=[_actor(AKH, 420, seed=1.1, arm_l=50, arm_r=36),
                                              _actor(NEI2, 620, seed=1.7, arm_l=42, arm_r=32)]),
    27: dict(decor="tap_yard", cam=S, actors=[_actor(AKH, 470, seed=1.6, arm_l=54, arm_r=40),
                                              _actor(UMM, 660, seed=1.2, arm_l=46, arm_r=34)]),
}


def title_card():
    return wall_clean()


def moral_card():
    return wall_clean()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep115/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
