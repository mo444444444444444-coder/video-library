#!/usr/bin/env python3
"""scenes_ep120.py - «أَستَأذِنُ قَبلَ أَن أُصَوِّر» - the photo Adil deleted.

New plates for this episode (none of them exists in an earlier episode):
  yard()        - the school yard in the afternoon: the school wall with its door
                  on the left, a tree on the right, the low stone BENCH under it,
                  a mud puddle in the middle of the dusty ground.
  yard_mud()    - closer on the puddle and the trampled mud.
  yard_bench()  - the bench under the tree, the wall behind it.
  phone_screen()- the phone screen filling the frame, the photo of Salim caught
                  mid-fall on it (s12-s16), and the same screen empty (s16).
  wall_card()   - the bare apricot wall both cards sit on (a tone no earlier
                  episode used: 111 brick, 112 boards, 113 plaster, 114 sand,
                  115 mint, 116 lavender, 118 pale blue, 119 sage olive).
Foreground plates (drawn OVER the figures):
  fg_phone()      - the phone held up in Adil's hand (s03, s05)
  fg_phone_empty()- the same phone with an empty screen (s16)

Rules: every base on GROUND; both cards on a bare wall; hard cuts only; every
caption's named thing visible in its own frame.
"""
import rig
from PIL import Image, ImageDraw
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor

ADIL = dict(kind="boy", s=1.40, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
SALIM = dict(kind="boy", s=1.40, fig=dict(dress=hx("#E8E2D0"), vest=hx("#96624C")))
KID = dict(kind="boy", s=1.32, fig=dict(dress=hx("#EDE4CE"), vest=hx("#5E7A8C")))

SC = 2.0
SKY = (238, 222, 190)
SKY2 = (250, 236, 204)
GROUND_C = (208, 184, 148)
GROUND_D = (184, 158, 122)
WALL_S = (214, 196, 166)
WALL_SD = (188, 168, 136)
DOOR = (150, 112, 78)
DOOR_D = (122, 88, 60)
MUD = (126, 104, 78)
MUD_L = (150, 126, 96)
MUD_D = (100, 82, 60)
BENCH = (156, 118, 80)
BENCH_D = (124, 90, 58)
BENCH_L = (176, 138, 96)
TRUNK = (124, 92, 62)
LEAF = (94, 124, 76)
LEAF_D = (72, 100, 60)
SCREEN = (238, 240, 244)
SCREEN_D = (206, 210, 216)
CARD_WALL = (232, 206, 182)
CARD_WALL_D = (208, 180, 156)


def Q(*xy):
    return [(a * SC, b * SC) for a, b in xy]


def _sky(d):
    d.rectangle(Q((0, 0), (1080, 760)), fill=SKY2)
    d.rectangle(Q((0, 760), (1080, GROUND - 200)), fill=SKY)
    d.ellipse(Q((740, 240), (940, 440)), fill=(252, 238, 196))


def _school(d):
    d.rectangle(Q((0, 620), (420, GROUND)), fill=WALL_S)
    d.rectangle(Q((0, 620), (420, 646)), fill=WALL_SD)
    for y in range(700, GROUND, 92):
        d.rectangle(Q((0, y), (420, y + 5)), fill=WALL_SD)
    d.rectangle(Q((110, GROUND - 320), (290, GROUND)), fill=DOOR_D)
    d.rectangle(Q((124, GROUND - 306), (276, GROUND)), fill=DOOR)
    d.rectangle(Q((40, 700), (150, 880)), fill=WALL_SD)
    d.rectangle(Q((50, 710), (140, 870)), fill=(240, 222, 186))


def _tree(d):
    d.rectangle(Q((880, GROUND - 700), (940, GROUND)), fill=TRUNK)
    for y in range(GROUND - 680, GROUND, 74):
        d.rectangle(Q((880, y), (940, y + 6)), fill=(104, 76, 50))
    for a, b, c, e in ((790, 300, 980, 400), (870, 240, 1050, 380), (700, 380, 900, 470),
                       (860, 380, 1060, 470), (740, 250, 900, 330), (950, 320, 1070, 430)):
        d.ellipse(Q((a, b), (c, e)), fill=LEAF)
    d.ellipse(Q((850, 250), (990, 350)), fill=LEAF_D)


def _bench(d, x0, x1, y):
    d.rectangle(Q((x0, y), (x1, y + 26)), fill=BENCH_L)
    d.rectangle(Q((x0, y + 26), (x1, y + 54)), fill=BENCH)
    d.rectangle(Q((x0 + 22, y + 54), (x0 + 46, y + 150)), fill=BENCH_D)
    d.rectangle(Q((x1 - 46, y + 54), (x1 - 22, y + 150)), fill=BENCH_D)


def _puddle(d, cx, cy, rx, ry):
    d.ellipse(Q((cx - rx, cy - ry), (cx + rx, cy + ry)), fill=MUD_D)
    d.ellipse(Q((cx - rx + 16, cy - ry + 10), (cx + rx - 16, cy + ry - 10)), fill=MUD)
    for k in range(3):
        d.ellipse(Q((cx - rx + 40 + k * 60, cy - ry + 20 + k * 12),
                    (cx - rx + 150 + k * 60, cy - ry + 60 + k * 12)), fill=MUD_L)


def yard():
    """The school yard: wall and door on the left, tree and bench on the right,
    the mud puddle in the middle of the ground."""
    im = Image.new("RGB", (2160, 3840), SKY)
    d = ImageDraw.Draw(im)
    _sky(d)
    _school(d)
    _tree(d)
    d.rectangle(Q((0, GROUND), (1080, 1920)), fill=GROUND_C)
    for y in range(GROUND + 50, 1920, 104):
        d.rectangle(Q((0, y), (1080, y + 6)), fill=GROUND_D)
    _bench(d, 620, 1000, GROUND + 40)
    _puddle(d, 520, GROUND + 330, 230, 90)
    return im


def yard_mud():
    """Closer on the trampled mud where Salim slipped."""
    im = Image.new("RGB", (2160, 3840), SKY)
    d = ImageDraw.Draw(im)
    _sky(d)
    _school(d)
    d.rectangle(Q((0, GROUND - 60), (1080, 1920)), fill=GROUND_C)
    for y in range(GROUND, 1920, 104):
        d.rectangle(Q((0, y), (1080, y + 6)), fill=GROUND_D)
    _puddle(d, 540, GROUND + 240, 300, 120)
    for x, w in ((300, 80), (700, 60), (880, 90)):
        d.ellipse(Q((x, GROUND + 420), (x + w, GROUND + 470)), fill=(166, 142, 108))
    return im


def yard_bench():
    """The bench under the tree, the wall behind it."""
    im = Image.new("RGB", (2160, 3840), SKY)
    d = ImageDraw.Draw(im)
    _sky(d)
    _school(d)
    _tree(d)
    d.rectangle(Q((0, GROUND), (1080, 1920)), fill=GROUND_C)
    for y in range(GROUND + 50, 1920, 104):
        d.rectangle(Q((0, y), (1080, y + 6)), fill=GROUND_D)
    _bench(d, 260, 860, GROUND + 120)
    return im


def wall_card():
    """The bare apricot wall both cards sit on."""
    im = Image.new("RGB", (2160, 3840), CARD_WALL)
    d = ImageDraw.Draw(im)
    d.rectangle(Q((0, 0), (1080, 250)), fill=CARD_WALL_D)
    for y in range(290, 1920, 140):
        d.rectangle(Q((0, y), (1080, y + 4)), fill=(220, 194, 170))
    d.rectangle(Q((0, 1760), (1080, 1920)), fill=CARD_WALL_D)
    return im


def _photo(d, x0, y0, x1, y1):
    """The photo on the screen: Salim caught mid-fall, one hand over his face,
    his clothes muddy, the yard behind him."""
    w = x1 - x0
    h = y1 - y0
    d.rectangle(Q((x0, y0), (x1, y1)), fill=(228, 214, 190))
    d.rectangle(Q((x0, y0 + h * 0.66), (x1, y1)), fill=(198, 170, 134))
    d.rectangle(Q((x0, y0 + h * 0.60), (x1, y0 + h * 0.66)), fill=(182, 152, 118))
    cx = x0 + w * 0.46
    # the boy, tilted back, sitting in the mud
    d.polygon(Q((cx - w * 0.20, y0 + h * 0.44), (cx + w * 0.22, y0 + h * 0.40),
                (cx + w * 0.28, y0 + h * 0.76), (cx - w * 0.26, y0 + h * 0.78)),
              fill=(236, 230, 214))
    d.polygon(Q((cx - w * 0.16, y0 + h * 0.52), (cx + w * 0.06, y0 + h * 0.50),
                (cx + w * 0.08, y0 + h * 0.72), (cx - w * 0.18, y0 + h * 0.74)),
              fill=(150, 126, 92))
    d.ellipse(Q((cx - w * 0.13, y0 + h * 0.22), (cx + w * 0.13, y0 + h * 0.46)),
              fill=(214, 168, 128))
    d.ellipse(Q((cx - w * 0.15, y0 + h * 0.16), (cx + w * 0.15, y0 + h * 0.30)),
              fill=(58, 44, 36))
    # the hand over the face
    d.ellipse(Q((cx - w * 0.17, y0 + h * 0.26), (cx + w * 0.05, y0 + h * 0.42)),
              fill=(214, 168, 128))
    # the other arm out, mud on the sleeve
    d.polygon(Q((cx + w * 0.18, y0 + h * 0.46), (cx + w * 0.34, y0 + h * 0.54),
                (cx + w * 0.32, y0 + h * 0.60), (cx + w * 0.16, y0 + h * 0.54)),
              fill=(236, 230, 214))
    for k in range(4):
        d.ellipse(Q((cx - w * 0.30 + k * w * 0.11, y0 + h * (0.72 + (k % 2) * 0.04)),
                    (cx - w * 0.16 + k * w * 0.11, y0 + h * (0.80 + (k % 2) * 0.04))),
                  fill=(120, 98, 74))


def phone_screen(empty=False):
    """The phone screen filling the frame: the photo of Salim mid-fall, or the
    same screen empty after the delete."""
    im = Image.new("RGB", (2160, 3840), (58, 60, 66))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle(Q((90, 300), (990, 1500)), radius=40 * SC, fill=(30, 32, 36))
    d.rounded_rectangle(Q((110, 320), (970, 1480)), radius=30 * SC, fill=SCREEN)
    if empty:
        # nothing left on it: a bare pale surface and the home button
        d.rounded_rectangle(Q((150, 380), (930, 1420)), radius=18 * SC, fill=(234, 236, 240))
        d.rounded_rectangle(Q((150, 380), (930, 1420)), radius=18 * SC, outline=(214, 218, 224),
                            width=int(4 * SC))
    else:
        _photo(d, 150, 380, 930, 1420)
        d.rounded_rectangle(Q((150, 1300), (930, 1420)), radius=10 * SC, fill=(60, 62, 68))
        d.ellipse(Q((690, 1330), (760, 1400)), fill=(230, 232, 236))
        d.rectangle(Q((712, 1348), (738, 1382)), fill=(60, 62, 68))
    return im


def fg_phone():
    """The phone held up in Adil's hand: a small bright screen in front of him."""
    im = Image.new("RGBA", (2160, 3840), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle(Q((470, GROUND - 470), (610, GROUND - 250)), radius=12 * SC,
                        fill=(38, 40, 44, 255))
    d.rounded_rectangle(Q((482, GROUND - 458), (598, GROUND - 262)), radius=8 * SC,
                        fill=(236, 238, 242, 255))
    _photo(d, 486, GROUND - 454, 594, GROUND - 266)
    return im


def fg_phone_empty():
    im = Image.new("RGBA", (2160, 3840), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle(Q((470, GROUND - 470), (610, GROUND - 250)), radius=12 * SC,
                        fill=(38, 40, 44, 255))
    d.rounded_rectangle(Q((482, GROUND - 458), (598, GROUND - 262)), radius=8 * SC,
                        fill=(222, 226, 232, 255))
    return im


def phone_empty():
    """The same screen after the delete: nothing on it."""
    return phone_screen(empty=True)


DECOR = dict(yard=yard, yard_mud=yard_mud, yard_bench=yard_bench,
             phone_screen=phone_screen, phone_empty=phone_empty,
             wall_card=wall_card, fg_phone=fg_phone, fg_phone_empty=fg_phone_empty)

# cameras new for this episode (used so far: B/C/D, E/F/J, G/H, K/L/M, N/Q/R,
# V/W/X, S/T/U, A/I/O) - P wide, Y mid, Z close-up
P = dict(z=(1.02, 1.08), pan=(0.03, -0.02), y=0.05)
Y = dict(z=(1.16, 1.26), pan=(-0.05, 0.03), y=0.11)
Z = dict(z=(1.42, 1.30), pan=(0.04, -0.04), y=0.20)

SCENES = {
    1: dict(decor="yard", cam=P, actors=[_actor(dict(ADIL, expr="happy"), 300, seed=1.1, arm_l=40, arm_r=32),
                                         _actor(dict(SALIM, expr="happy"), 800, seed=1.6, arm_l=36, arm_r=30)]),
    2: dict(decor="yard_mud", cam=Y, actors=[_actor(dict(SALIM, expr="shock"), 520, y=GROUND + 60,
                                                    seed=1.2, arm_l=70, arm_r=64)]),
    3: dict(decor="yard", cam=Y, fg="fg_phone",
            actors=[_actor(dict(ADIL, expr="happy"), 420, seed=1.7, arm_l=96, arm_r=30)]),
    4: dict(decor="yard", cam=Z, actors=[_actor(dict(SALIM, expr="worried"), 520, seed=1.1,
                                                arm_l=24, arm_r=20)]),
    5: dict(decor="yard", cam=Y, fg="fg_phone",
            actors=[_actor(dict(ADIL, expr="happy"), 430, seed=1.6, arm_l=92, arm_r=28)]),
    6: dict(decor="yard", cam=P, fg="fg_phone",
            actors=[_actor(dict(ADIL, expr="happy"), 300, seed=1.2, arm_l=70, arm_r=30),
                    _actor(dict(KID, expr="happy"), 700, seed=1.7, arm_l=40, arm_r=34)]),
    7: dict(decor="yard", cam=Y, actors=[_actor(dict(SALIM, expr="worried"), 520, seed=1.1,
                                                arm_l=20, arm_r=18)]),
    8: dict(decor="yard", cam=P, actors=[_actor(dict(SALIM, expr="happy"), 760, seed=1.6, arm_l=28, arm_r=24)]),
    9: dict(decor="yard", cam=Y, actors=[_actor(dict(ADIL, expr="happy"), 320, seed=1.2, arm_l=88, arm_r=26)]),
    10: dict(decor="yard_bench", cam=P, actors=[_actor(dict(ADIL, expr="worried", s=1.28),
                                                        480, y=GROUND + 60, seed=1.7,
                                                        arm_l=24, arm_r=20)]),
    11: dict(decor="yard_bench", cam=Y, actors=[_actor(dict(ADIL, expr="worried", s=1.28),
                                                        480, y=GROUND + 60, seed=1.1,
                                                        arm_l=22, arm_r=18)]),
    12: dict(decor="phone_screen", cam=P, actors=[]),
    13: dict(decor="phone_screen", cam=Y, actors=[]),
    14: dict(decor="yard_bench", cam=Z, actors=[_actor(dict(ADIL, expr="worried"), 500,
                                                       y=GROUND + 40, seed=1.6, arm_l=22, arm_r=18)]),
    15: dict(decor="phone_screen", cam=Z, actors=[]),
    16: dict(decor="phone_empty", cam=Y, actors=[]),
    17: dict(decor="yard_bench", cam=P, actors=[_actor(dict(SALIM, expr="worried", s=1.28),
                                                        780, y=GROUND + 60, seed=1.2,
                                                        arm_l=20, arm_r=18)]),
    18: dict(decor="yard_bench", cam=Y, actors=[_actor(dict(ADIL, s=1.28, expr="happy"), 320, y=GROUND + 60,
                                                        seed=1.7, arm_l=28, arm_r=24),
                                               _actor(dict(SALIM, expr="worried", s=1.28), 800,
                                                      y=GROUND + 60, seed=1.1, arm_l=20, arm_r=18)]),
    19: dict(decor="yard_bench", cam=Z, actors=[_actor(dict(ADIL, expr="worried"), 500,
                                                      y=GROUND + 40, seed=1.6, arm_l=26, arm_r=22)]),
    20: dict(decor="yard_bench", cam=Y, actors=[_actor(dict(SALIM, s=1.28, expr="happy"), 560, y=GROUND + 60,
                                                       seed=1.2, arm_l=54, arm_r=26)]),
    21: dict(decor="yard", cam=Y, fg="fg_phone",
             actors=[_actor(dict(ADIL, expr="happy"), 380, seed=1.7, arm_l=60, arm_r=30),
                     _actor(dict(SALIM, expr="happy"), 780, seed=1.1, arm_l=40, arm_r=32)]),
    22: dict(decor="yard", cam=P, actors=[_actor(dict(ADIL, expr="happy"), 360, seed=1.6,
                                                 arm_l=44, arm_r=36),
                                          _actor(dict(SALIM, expr="happy"), 760, seed=1.2,
                                                 arm_l=42, arm_r=34)]),
    23: dict(decor="yard", cam=P, actors=[_actor(dict(ADIL, expr="happy"), 380, seed=1.1,
                                                 arm_l=40, arm_r=32),
                                          _actor(dict(SALIM, expr="happy"), 740, seed=1.6,
                                                 arm_l=38, arm_r=30)]),
}


def title_card():
    return wall_card()


def moral_card():
    return wall_card()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep120/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
