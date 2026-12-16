#!/usr/bin/env python3
"""scenes_ep122.py - «أَحفَظُ سِرَّ صَديقي» - the secret that stays in the yard.

New plates (none exists in an earlier episode):
  yard_friends()  - the courtyard at midday: mud-brick wall, a straw mat, a clay
                    jar, a low bench; the place where the secret is told.
  window_broken() - the broken window as Salim's ball left it: a shattered pane,
                    glass on the ground, the ball resting against the wall.
  souq_veg()      - the vegetable seller's stall: crates of tomatoes and greens,
                    a striped awning, the street behind.
  door_yard()     - the house door and its step, for the afternoon meeting.
  room_evening()  - the sitting room at dusk: a lamp, cushions, a low table.
  window_fixed()  - the same window with new glass and the carpenter's hand.
  wall_card()     - the bare card wall, a soft green tone no earlier episode used.

Rules: every base on GROUND; both cards on a bare wall; hard cuts only; every
caption's named thing visible in its own frame; the temptation (s8-s9) is carried
by the face only - mouth open, then eyes down and mouth shut.
"""
import rig
from PIL import Image, ImageDraw
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor

ADIL = dict(kind="boy", s=1.38, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
SALIM = dict(kind="boy", s=1.34, fig=dict(dress=hx("#E8DCC0"), vest=hx("#8A5E4A")))
ABU = dict(kind="man", s=1.52, fig=dict(robe=hx("#C8B48E")))
UMM = dict(kind="granny", s=1.30, fig=dict(dress=hx("#B9C6BE")))

SC = 2.0
SKY = (246, 228, 192)
SKY2 = (252, 240, 208)
GROUND_C = (208, 184, 148)
GROUND_D = (184, 158, 122)
WALL = (200, 174, 140)
WALL_D = (174, 148, 114)
WALL_L = (216, 192, 158)
DOOR = (146, 108, 74)
DOOR_D = (118, 84, 56)
MAT = (206, 168, 112)
MAT_D = (176, 138, 88)
JAR = (186, 122, 88)
JAR_D = (156, 96, 66)
GLASS = (206, 228, 236)
GLASS_D = (168, 196, 208)
CARD_WALL = (226, 234, 214)
CARD_WALL_D = (200, 210, 186)
WOOD = (170, 128, 88)


def Q(*xy):
    return [(a * SC, b * SC) for a, b in xy]


def _sky(d):
    d.rectangle(Q((0, 0), (1080, 700)), fill=SKY2)
    d.rectangle(Q((0, 700), (1080, GROUND - 260)), fill=SKY)


def _wall(d, x0, x1, top=560):
    d.rectangle(Q((x0, top), (x1, GROUND)), fill=WALL)
    d.rectangle(Q((x0, top), (x1, top + 26)), fill=WALL_D)
    for y in range(top + 90, GROUND, 92):
        d.rectangle(Q((x0, y), (x1, y + 5)), fill=WALL_D)


def _ground(d):
    d.rectangle(Q((0, GROUND), (1080, 1920)), fill=GROUND_C)
    for y in range(GROUND + 50, 1920, 104):
        d.rectangle(Q((0, y), (1080, y + 6)), fill=GROUND_D)


def _door(d, x0, x1):
    d.rectangle(Q((x0, GROUND - 340), (x1, GROUND)), fill=DOOR_D)
    d.rectangle(Q((x0 + 14, GROUND - 326), (x1 - 14, GROUND)), fill=DOOR)


def _mat(d, x0, x1, y, h=40):
    d.rectangle(Q((x0, y), (x1, y + h)), fill=MAT_D)
    d.rectangle(Q((x0, y), (x1, y + h - 10)), fill=MAT)
    for x in range(int(x0) + 20, int(x1) - 10, 34):
        d.rectangle(Q((x, y + 6), (x + 6, y + h - 12)), fill=MAT_D)


def _window(d, x0, x1, y0, y1):
    d.rectangle(Q((x0 - 10, y0 - 10), (x1 + 10, y1 + 10)), fill=DOOR_D)
    d.rectangle(Q((x0, y0), (x1, y1)), fill=(250, 236, 204))
    d.rectangle(Q((x0, (y0 + y1) / 2 - 6), (x1, (y0 + y1) / 2 + 6)), fill=DOOR_D)
    d.rectangle(Q(((x0 + x1) / 2 - 6, y0), ((x0 + x1) / 2 + 6, y1)), fill=DOOR_D)


def _jar(d, cx, cy, r):
    d.ellipse(Q((cx - r, cy - r * 1.2), (cx + r, cy + r * 1.2)), fill=JAR_D)
    d.ellipse(Q((cx - r + 8, cy - r * 1.1), (cx + r - 8, cy + r * 1.1)), fill=JAR)


def yard_friends():
    """The courtyard at midday - where Salim tells the secret. The mat is drawn WIDE
    and low so the two seated boys actually sit ON it (first preview: they sat on the
    ground with the mat behind them as a thin strip)."""
    im = Image.new("RGB", (2160, 3840), SKY)
    d = ImageDraw.Draw(im)
    _sky(d)
    _wall(d, 0, 1080, 330)
    _door(d, 60, 280)
    _window(d, 720, 940, 430, 640)
    _ground(d)
    _mat(d, 180, 960, GROUND + 70, h=90)
    _jar(d, 1010, GROUND + 40, 70)
    return im


def window_broken():
    """The broken pane and the ball that did it (s3, the flashback)."""
    im = Image.new("RGB", (2160, 3840), SKY)
    d = ImageDraw.Draw(im)
    d.rectangle(Q((0, 0), (1080, 1920)), fill=WALL_L)
    for y in range(160, 1920, 96):
        d.rectangle(Q((0, y), (1080, y + 6)), fill=WALL_D)
    # the frame, empty and jagged
    d.rectangle(Q((300, 520), (820, 1060)), fill=DOOR_D)
    d.rectangle(Q((322, 542), (798, 1038)), fill=(248, 236, 208))
    for pts in (((322, 542), (470, 700), (360, 820), (322, 800)),
                ((798, 542), (700, 690), (770, 800), (798, 760)),
                ((322, 1038), (470, 900), (560, 1038)),
                ((798, 1038), (660, 880), (798, 860))):
        d.polygon(Q(*pts), fill=GLASS_D)
    d.rectangle(Q((540, 520), (580, 1060)), fill=DOOR_D)
    _ground(d)
    for k, (x, y, w) in enumerate(((240, 1500, 60), (330, 1560, 44), (430, 1510, 36),
                                   (700, 1540, 52), (800, 1600, 40), (560, 1620, 30))):
        d.polygon(Q((x, y), (x + w, y + 10), (x + w - 8, y + 26), (x - 6, y + 18)), fill=GLASS)
    d.ellipse(Q((860, 1500), (990, 1630)), fill=(196, 96, 78))
    d.ellipse(Q((874, 1514), (976, 1616)), fill=(214, 116, 92))
    return im


def souq_veg():
    """The vegetable stall in the market."""
    im = Image.new("RGB", (2160, 3840), SKY)
    d = ImageDraw.Draw(im)
    _sky(d)
    d.rectangle(Q((0, 560), (1080, GROUND)), fill=(214, 196, 168))
    # awning
    for k in range(12):
        x0 = k * 90
        d.polygon(Q((x0, 300), (x0 + 90, 300), (x0 + 90, 400), (x0, 400)),
                  fill=(206, 96, 84) if k % 2 else (244, 236, 218))
    d.rectangle(Q((0, 400), (1080, 420)), fill=(160, 74, 64))
    _ground(d)
    # crates stand ON the ground line, not at chest height
    for x0, col in ((40, (206, 84, 68)), (400, (110, 156, 84)), (760, (222, 168, 62))):
        d.rectangle(Q((x0, GROUND - 210), (x0 + 280, GROUND - 10)), fill=WOOD)
        d.rectangle(Q((x0 + 10, GROUND - 200), (x0 + 270, GROUND - 20)), fill=(196, 154, 110))
        for k in range(4):
            for row in range(2):
                cx = x0 + 44 + k * 62
                cy = GROUND - 160 + row * 62
                d.ellipse(Q((cx, cy), (cx + 46, cy + 46)), fill=col)
    return im


def door_yard():
    """The house door and its step, late afternoon."""
    im = Image.new("RGB", (2160, 3840), SKY)
    d = ImageDraw.Draw(im)
    _sky(d)
    _wall(d, 0, 1080, 480)
    _door(d, 380, 700)
    d.rectangle(Q((360, GROUND - 40), (720, GROUND + 30)), fill=(188, 164, 128))
    _ground(d)
    return im


def room_evening():
    """The sitting room at dusk: lamp, cushions, low table."""
    im = Image.new("RGB", (2160, 3840), (222, 198, 164))
    d = ImageDraw.Draw(im)
    d.rectangle(Q((0, 0), (1080, GROUND)), fill=(226, 202, 168))
    for y in range(120, GROUND, 110):
        d.rectangle(Q((0, y), (1080, y + 6)), fill=(204, 180, 146))
    # window with dusk light
    d.rectangle(Q((760, 420), (1000, 760)), fill=DOOR_D)
    d.rectangle(Q((776, 436), (984, 744)), fill=(252, 214, 150))
    # lamp
    d.polygon(Q((140, 520), (240, 520), (260, 640), (120, 640)), fill=(248, 226, 160))
    d.rectangle(Q((176, 400), (204, 520)), fill=WOOD)
    # the floor FIRST, then what stands on it - the other way round the floor painted
    # over the cushions and the table and the plate came out empty
    _ground(d)
    # ONE continuous bench cushion: three separate blocks read as cushions dropped on
    # the floor, not as a place to sit (main, 05:50)
    d.rounded_rectangle(Q((190, GROUND + 92), (930, GROUND + 210)),
                        radius=int(28 * SC), fill=(176, 108, 92))
    d.rounded_rectangle(Q((210, GROUND + 92), (910, GROUND + 150)),
                        radius=int(22 * SC), fill=(196, 126, 106))
    return im


def window_fixed():
    """The same window with new glass, the carpenter's hand at the frame."""
    im = Image.new("RGB", (2160, 3840), SKY)
    d = ImageDraw.Draw(im)
    d.rectangle(Q((0, 0), (1080, 1920)), fill=WALL_L)
    for y in range(160, 1920, 96):
        d.rectangle(Q((0, y), (1080, y + 6)), fill=WALL_D)
    d.rectangle(Q((300, 520), (820, 1060)), fill=DOOR_D)
    d.rectangle(Q((322, 542), (798, 1038)), fill=GLASS)
    d.rectangle(Q((322, 700), (798, 716)), fill=GLASS_D)
    d.rectangle(Q((540, 542), (580, 1038)), fill=DOOR_D)
    d.rectangle(Q((322, 790), (798, 806)), fill=DOOR_D)
    _ground(d)
    return im


def wall_card():
    """The bare card wall, a soft green no earlier episode used."""
    im = Image.new("RGB", (2160, 3840), CARD_WALL)
    d = ImageDraw.Draw(im)
    d.rectangle(Q((0, 0), (1080, 240)), fill=CARD_WALL_D)
    for y in range(280, 1920, 140):
        d.rectangle(Q((0, y), (1080, y + 4)), fill=(212, 222, 198))
    d.rectangle(Q((0, 1770), (1080, 1920)), fill=CARD_WALL_D)
    return im


DECOR = dict(yard_friends=yard_friends, window_broken=window_broken,
             souq_veg=souq_veg, door_yard=door_yard, room_evening=room_evening,
             window_fixed=window_fixed, wall_card=wall_card)

# cameras: every single letter and AA/AB/AC are taken by earlier episodes, so this
# episode uses AD (wide) / AE (mid) / AF (close-up)
AD = dict(z=(1.02, 1.08), pan=(0.03, -0.02), y=0.05)
AE = dict(z=(1.16, 1.26), pan=(-0.05, 0.03), y=0.11)
AF = dict(z=(1.46, 1.34), pan=(0.03, -0.03), y=0.22)

SIT = dict(ADIL, fig=dict(ADIL["fig"], sit=0.9))
SITS = dict(SALIM, fig=dict(SALIM["fig"], sit=0.9))
SITA = dict(ABU, fig=dict(ABU["fig"], sit=0.9))
SEAT = GROUND + 150          # the line a seated figure sits on (mat / bench cushion)

# FACE RULE (main, 16 Dec 2026): closed eyes + a smile is JOY ONLY. Joy here is s1,
# s5, s19, s21, s22 - every other scene carries open eyes and a neutral or worried
# face, and in a two-hander the pupils face the person being spoken to.
#   expr="neutral" -> open eyes, straight mouth;  "worried" -> open eyes, drawn brows
#   look=+2.0 -> pupil to the RIGHT on screen, look=-2.0 -> to the LEFT.
SCENES = {
    1: dict(decor="yard_friends", cam=AE,
            actors=[_actor(dict(SIT, expr="happy"), 300, y=SEAT, seed=1.1, arm_l=34, arm_r=30),
                    _actor(dict(SITS, expr="happy"), 640, y=SEAT, seed=2.3, arm_l=36, arm_r=26)]),
    2: dict(decor="yard_friends", cam=AF,
            actors=[_actor(dict(SIT, expr="neutral", look=2.0), 300, y=SEAT,
                           seed=1.1, arm_l=34, arm_r=30),
                    _actor(dict(SITS, expr="worried", look=-2.0), 640, y=SEAT,
                           seed=2.3, arm_l=40, arm_r=30)]),
    3: dict(decor="window_broken", cam=AD, actors=[]),
    4: dict(decor="yard_friends", cam=AE,
            actors=[_actor(dict(SIT, expr="neutral", look=2.0), 300, y=SEAT,
                           seed=1.4, arm_l=44, arm_r=38),
                    _actor(dict(SITS, expr="neutral", look=-2.0), 640, y=SEAT,
                           seed=2.6, arm_l=30, arm_r=24)]),
    5: dict(decor="yard_friends", cam=AF,
            actors=[_actor(dict(SIT, expr="happy"), 300, y=SEAT, seed=1.4, arm_l=48, arm_r=42),
                    _actor(dict(SITS, expr="happy"), 640, y=SEAT, seed=2.6, arm_l=26, arm_r=20)]),
    6: dict(decor="souq_veg", cam=AD,
            actors=[_actor(dict(ADIL, expr="neutral", look=1.2), 320, seed=1.2,
                           arm_l=30, arm_r=26)]),
    7: dict(decor="souq_veg", cam=AE,
            actors=[_actor(dict(ADIL, expr="worried", look=2.0), 300, seed=1.2,
                           arm_l=30, arm_r=26),
                    _actor(dict(UMM, expr="worried", look=-2.0), 700, flip=True,
                           seed=3.1, arm_l=26, arm_r=22)]),
    # the temptation, carried by the FACE only: s8 mouth open with the words on his
    # tongue, s9 brows drawn in and mouth shut - nothing in the caption says "he decided"
    8: dict(decor="souq_veg", cam=AF,
            actors=[_actor(dict(ADIL, expr="shock", fig=dict(ADIL["fig"], talk=0.75)),
                           420, seed=1.5, arm_l=26, arm_r=22)]),
    9: dict(decor="souq_veg", cam=AF,
            actors=[_actor(dict(ADIL, expr="worried", look=-1.6),
                           420, seed=1.5, arm_l=20, arm_r=16)]),
    10: dict(decor="souq_veg", cam=AE,
             actors=[_actor(dict(ADIL, expr="neutral", look=2.0), 300, seed=1.2,
                            arm_l=28, arm_r=24),
                     _actor(dict(UMM, expr="worried", look=-2.0), 760, seed=3.1,
                            arm_l=30, arm_r=26)]),
    11: dict(decor="souq_veg", cam=AF,
             actors=[_actor(dict(ADIL, expr="neutral", look=-0.8), 420, seed=1.7,
                            arm_l=24, arm_r=20)]),
    12: dict(decor="door_yard", cam=AE,
             actors=[_actor(dict(ADIL, expr="neutral", look=2.0), 320, seed=1.2,
                            arm_l=28, arm_r=24),
                     _actor(dict(SALIM, expr="neutral", look=-2.0), 700, seed=2.4,
                            arm_l=30, arm_r=26)]),
    # s13: «سَأَلَهُ سَليمٌ بِعَينَيهِ» - both pairs of eyes OPEN and on each other
    13: dict(decor="door_yard", cam=AF,
             # «فَأَشارَ عادِلٌ بِيَدِهِ: لا شَيء» - ONE hand up, the other stays down
             actors=[_actor(dict(ADIL, expr="neutral", look=2.0), 320, seed=1.6,
                            arm_l=22, arm_r=95),
                     _actor(dict(SALIM, expr="neutral", look=-2.0), 700, seed=2.8,
                            arm_l=34, arm_r=28)]),
    # s14-s17: everyone in the sitting room is SEATED on the one wide cushion
    14: dict(decor="room_evening", cam=AD,
             actors=[_actor(dict(SITA, expr="neutral", look=2.0), 240, y=SEAT, seed=4.1,
                            arm_l=26, arm_r=22),
                     _actor(dict(SITS, expr="worried", look=-2.0), 520, y=SEAT, seed=2.5,
                            arm_l=30, arm_r=26),
                     _actor(dict(SIT, expr="neutral", look=-2.0), 820, y=SEAT, seed=1.2,
                            arm_l=34, arm_r=30)]),
    # s15: the confession - no smiles, no holding hands, eyes on each other
    15: dict(decor="room_evening", cam=AE,
             actors=[_actor(dict(SITS, expr="neutral", look=2.0), 380, y=SEAT, seed=2.5,
                            arm_l=16, arm_r=14),
                     _actor(dict(SITA, expr="neutral", look=-2.0,
                                 fig=dict(SITA["fig"], arm_l_bend=-60, arm_r_bend=-60)),
                            760, y=SEAT, seed=4.1, arm_l=16, arm_r=14)]),
    16: dict(decor="room_evening", cam=AF,
             actors=[_actor(dict(ABU, s=1.30, expr="worried", look=2.0, head_tilt=-0.10), 470,
                            flip=True, seed=4.4, arm_l=30, arm_r=24),
                     _actor(dict(ADIL, s=1.30, expr="worried", look=-2.0,
                                 fig=dict(ADIL["fig"], sit=0.9, bob=-0.10)), 680,
                            y=SEAT, seed=1.4, arm_l=26, arm_r=22)]),
    17: dict(decor="room_evening", cam=AE,
             actors=[_actor(dict(SITS, expr="neutral", look=2.0), 380, y=SEAT, seed=2.9,
                            arm_l=32, arm_r=28),
                     _actor(dict(SITA, expr="neutral", look=-2.0), 760, y=SEAT, seed=4.4,
                            arm_l=30, arm_r=26)]),
    18: dict(decor="room_evening", cam=AF,
             actors=[_actor(dict(SIT, expr="neutral", look=-0.6), 420, y=SEAT, seed=1.6,
                            arm_l=34, arm_r=30)]),
    19: dict(decor="door_yard", cam=AE,
             actors=[_actor(dict(ADIL, expr="happy"), 320, seed=1.6, arm_l=32, arm_r=28),
                     _actor(dict(SALIM, expr="happy"), 700, seed=2.9, arm_l=34, arm_r=30)]),
    20: dict(decor="window_fixed", cam=AD,
             actors=[_actor(dict(SALIM, expr="neutral", look=-1.2), 520, seed=2.6,
                            arm_l=40, arm_r=34)]),
    21: dict(decor="window_fixed", cam=AE,
             actors=[_actor(dict(SALIM, expr="happy"), 520, seed=2.6, arm_l=36, arm_r=30)]),
    22: dict(decor="yard_friends", cam=AE,
             actors=[_actor(dict(SIT, expr="happy"), 300, y=SEAT, seed=1.8, arm_l=34, arm_r=30),
                     _actor(dict(SITS, expr="happy"), 640, y=SEAT, seed=3.0, arm_l=32, arm_r=28)]),
    23: dict(decor="yard_friends", cam=AD,
             actors=[_actor(dict(SIT, expr="neutral", look=2.0), 300, y=SEAT, seed=1.8,
                            arm_l=36, arm_r=32),
                     _actor(dict(SITS, expr="neutral", look=-2.0), 640, y=SEAT, seed=3.0,
                            arm_l=34, arm_r=30)]),
}


def title_card():
    return wall_card()


def moral_card():
    return wall_card()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep122/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
