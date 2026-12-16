#!/usr/bin/env python3
"""scenes_ep110.py - «أَزورُ جاري المَريض» - the day Adil visited his sick neighbour.

New plates for this episode: sick_room() with its FOREGROUND bed sick_bed(), and
house_door() for the neighbour's door. The yard and the mother's room are reused.
"""
import rig
from PIL import Image, ImageDraw
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep25 import room

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
UMM = dict(kind="granny", s=1.34, fig=dict(dress=hx("#B9C6BE")))
ZAWJA = dict(kind="granny", s=1.28, fig=dict(dress=hx("#C8B4A6")))
GIDD = dict(kind="man", s=1.30, fig=dict(robe=hx("#E4DECA"), vest=hx("#7A6A52"),
                                        head="turban", beard_len="long"))

S = 2.0
WALL = (226, 204, 168)
WALL_DARK = (208, 184, 148)
FLOOR = (170, 134, 98)
FLOOR_LINE = (152, 118, 84)
RUG = (176, 96, 88)
WOOD = (168, 128, 88)
WOOD_D = (142, 106, 72)
LINEN = (238, 232, 214)
BLANKET = (150, 168, 190)
FRUIT = [(196, 92, 72), (226, 168, 96), (120, 150, 96)]


def P(*xy):
    return [(a * S, b * S) for a, b in xy]


def sick_room():
    """The neighbour's sick room: a warm wall, one window with daylight on the
    left, a wooden floor and a rug. The bed is the foreground plate sick_bed()."""
    im = Image.new("RGB", (2160, 3840), WALL)
    d = ImageDraw.Draw(im)
    d.rectangle(P((0, GROUND - 620), (1080, GROUND)), fill=WALL)
    d.rectangle(P((0, GROUND), (1080, 1920)), fill=FLOOR)
    for y in range(GROUND + 40, 1920, 90):
        d.rectangle(P((0, y), (1080, y + 6)), fill=FLOOR_LINE)
    d.rectangle(P((0, GROUND - 14), (1080, GROUND + 4)), fill=WALL_DARK)
    # the window, daylight on the left
    d.rectangle(P((86, GROUND - 980), (438, GROUND - 520)), fill=(252, 246, 218))
    d.rectangle(P((70, GROUND - 1010), (454, GROUND - 968)), fill=WOOD_D)
    d.rectangle(P((70, GROUND - 532), (454, GROUND - 490)), fill=WOOD_D)
    d.rectangle(P((70, GROUND - 1010), (86, GROUND - 490)), fill=WOOD_D)
    d.rectangle(P((438, GROUND - 1010), (454, GROUND - 490)), fill=WOOD_D)
    d.rectangle(P((250, GROUND - 1010), (268, GROUND - 490)), fill=WOOD_D)
    d.rectangle(P((70, GROUND - 762), (454, GROUND - 744)), fill=WOOD_D)
    # the bed head, behind the sleeper: headboard and pillow
    d.rectangle(P((620, GROUND - 500), (900, GROUND - 150)), fill=WOOD_D)
    d.rectangle(P((638, GROUND - 484), (884, GROUND - 160)), fill=WOOD)
    d.rounded_rectangle(P((650, GROUND - 400), (906, GROUND - 290)), radius=10 * S, fill=(250, 246, 234))
    d.rounded_rectangle(P((666, GROUND - 388), (890, GROUND - 302)), radius=8 * S, fill=(238, 232, 214))
    # rug
    d.ellipse(P((150, GROUND + 90), (980, GROUND + 400)), fill=RUG)
    d.ellipse(P((190, GROUND + 120), (940, GROUND + 366)), fill=(196, 124, 110))
    return im


def sick_bed():
    """The bed drawn OVER the figures, kept LOW: the blanket covers the sleeper
    from the chest down and the front rail sits at the foot of the mattress, so
    nobody looks as if they stand behind a board (parent, 2026-12-15). The pillow
    and headboard live in the background, so the head is drawn on the pillow.
    """
    lay = Image.new("RGBA", (2160, 3840), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    TOP = GROUND - 282          # the blanket line, at the sleeper's chest
    d.polygon(P((500, TOP), (1010, TOP - 30), (1010, GROUND - 40), (500, GROUND - 10)),
              fill=(246, 242, 230, 255))
    d.polygon(P((500, TOP + 10), (1010, TOP - 20), (1010, GROUND - 40), (500, GROUND - 10)),
              fill=BLANKET + (255,))
    d.polygon(P((500, TOP + 10), (1010, TOP - 20), (1010, TOP + 16), (500, TOP + 46)),
              fill=(172, 188, 208, 255))
    # one fold across the blanket so it does not read as a flat blue rectangle
    d.polygon(P((500, TOP + 120), (1010, TOP + 96), (1010, TOP + 128), (500, TOP + 154)),
              fill=(128, 148, 176, 255))
    d.polygon(P((500, TOP + 128), (1010, TOP + 104), (1010, TOP + 136), (500, TOP + 162)),
              fill=(186, 202, 222, 255))
    d.rectangle(P((486, GROUND - 46), (1016, GROUND - 6)), fill=WOOD)
    d.rectangle(P((486, GROUND - 14), (1016, GROUND)), fill=WOOD_D)
    d.rectangle(P((300, TOP + 90), (500, TOP + 116)), fill=(206, 170, 120))
    d.rectangle(P((330, TOP + 116), (352, TOP + 280)), fill=WOOD_D)
    d.rectangle(P((452, TOP + 116), (474, TOP + 280)), fill=WOOD_D)
    d.rectangle(P((336, TOP + 30), (382, TOP + 92)), fill=(224, 236, 238))
    d.rectangle(P((336, TOP + 70), (382, TOP + 92)), fill=(176, 206, 216))
    d.ellipse(P((400, TOP + 60), (486, TOP + 96)), fill=(232, 226, 206))
    for i, col in enumerate(FRUIT):
        d.ellipse(P((408 + i * 24, TOP + 56), (436 + i * 24, TOP + 84)), fill=col)
    d.rectangle(P((150, TOP + 200), (300, TOP + 226)), fill=(198, 160, 112))
    d.rectangle(P((150, TOP + 30), (176, TOP + 240)), fill=(198, 160, 112))
    d.rectangle(P((274, TOP + 226), (300, TOP + 360)), fill=WOOD_D)
    d.rectangle(P((150, TOP + 226), (176, TOP + 360)), fill=WOOD_D)
    return lay


def house_door():
    """The neighbour's door: a mud-brick wall, a wooden door and a stone step."""
    im = Image.new("RGB", (2160, 3840), (214, 190, 156))
    d = ImageDraw.Draw(im)
    d.rectangle(P((0, GROUND - 700), (1080, GROUND)), fill=(214, 190, 156))
    d.rectangle(P((0, GROUND), (1080, 1920)), fill=(178, 146, 110))
    for y in range(GROUND + 40, 1920, 90):
        d.rectangle(P((0, y), (1080, y + 6)), fill=(160, 130, 96))
    d.rectangle(P((0, GROUND - 14), (1080, GROUND + 4)), fill=(196, 172, 140))
    # the door
    d.rectangle(P((380, GROUND - 640), (700, GROUND)), fill=(140, 100, 68))
    d.rectangle(P((398, GROUND - 620), (682, GROUND)), fill=(168, 124, 84))
    d.rectangle(P((398, GROUND - 620), (682, GROUND - 600)), fill=(120, 86, 58))
    d.ellipse(P((640, GROUND - 340), (672, GROUND - 308)), fill=(226, 196, 120))
    d.rectangle(P((360, GROUND - 664), (720, GROUND - 630)), fill=(120, 86, 58))
    # stone step
    d.rectangle(P((360, GROUND), (720, GROUND + 40)), fill=(198, 190, 176))
    # a small lamp on the wall
    d.rectangle(P((820, GROUND - 560), (880, GROUND - 480)), fill=(232, 196, 128))
    d.rectangle(P((826, GROUND - 590), (874, GROUND - 556)), fill=WOOD_D)
    return im


def yard():
    return courtyard()


def home_room():
    return room()


DECOR = dict(sick_room=sick_room, sick_bed=sick_bed, house_door=house_door,
             yard=yard, home_room=home_room)

# camera moves new for this episode (ep109 used z 1.26-1.08 / 1.00-1.19)
K = dict(z=(1.10, 1.24), pan=(-0.05, 0.04), y=0.12)
L = dict(z=(1.20, 1.04), pan=(0.09, -0.04), y=0.15)
M = dict(z=(1.02, 1.15), pan=(0.03, -0.07), y=0.08)

SCENES = {
    1: dict(decor="yard", cam=K, actors=[_actor(ADIL, 620, seed=1.1, arm_l=64, arm_r=46)]),
    2: dict(decor="yard", cam=L, actors=[_actor(UMM, 700, seed=1.6, arm_l=58, arm_r=42)]),
    3: dict(decor="yard", cam=M, actors=[_actor(ADIL, 640, seed=1.2, arm_l=56, arm_r=40)]),
    4: dict(decor="yard", cam=K, actors=[_actor(UMM, 660, seed=1.7, arm_l=62, arm_r=44)]),
    5: dict(decor="home_room", cam=L, actors=[_actor(UMM, 640, seed=1.1, arm_l=60, arm_r=44)]),
    6: dict(decor="yard", cam=M, actors=[_actor(ADIL, 680, seed=1.8, arm_l=52, arm_r=40)]),
    7: dict(decor="house_door", cam=K, actors=[_actor(ADIL, 600, seed=1.2, arm_l=66, arm_r=42)]),
    8: dict(decor="house_door", cam=L, actors=[_actor(ZAWJA, 620, seed=1.6, arm_l=54, arm_r=44)]),
    9: dict(decor="sick_room", cam=M, actors=[_actor(ADIL, 300, seed=1.1, arm_l=48, arm_r=38), _actor(GIDD, 770, seed=1.9, arm_l=30, arm_r=34)],
            fg="sick_bed"),
    10: dict(decor="sick_room", cam=K, actors=[_actor(GIDD, 760, seed=1.7, arm_l=30, arm_r=34)],
             fg="sick_bed"),
    11: dict(decor="sick_room", cam=L, actors=[_actor(ADIL, 260, seed=1.2, arm_l=44, arm_r=38), _actor(GIDD, 770, seed=1.9, arm_l=30, arm_r=34)],
             fg="sick_bed"),
    12: dict(decor="sick_room", cam=M, actors=[_actor(GIDD, 760, seed=1.8, arm_l=32, arm_r=36)],
             fg="sick_bed"),
    13: dict(decor="sick_room", cam=K, actors=[_actor(ADIL, 265, seed=1.1, arm_l=46, arm_r=38), _actor(GIDD, 770, seed=1.9, arm_l=30, arm_r=34)],
             fg="sick_bed"),
    14: dict(decor="sick_room", cam=L, actors=[_actor(GIDD, 770, seed=1.6, arm_l=34, arm_r=38)],
             fg="sick_bed"),
    15: dict(decor="sick_room", cam=M, actors=[_actor(ADIL, 258, seed=1.2, arm_l=40, arm_r=34), _actor(GIDD, 770, seed=1.9, arm_l=30, arm_r=34)],
             fg="sick_bed"),
    16: dict(decor="sick_room", cam=K, actors=[_actor(ADIL, 250, seed=1.7, arm_l=56, arm_r=40), _actor(GIDD, 770, seed=1.9, arm_l=30, arm_r=34)],
             fg="sick_bed"),
    17: dict(decor="sick_room", cam=L, actors=[_actor(GIDD, 780, seed=1.1, arm_l=36, arm_r=40)],
             fg="sick_bed"),
    18: dict(decor="sick_room", cam=M, actors=[_actor(UMM, 560, seed=1.8, arm_l=58, arm_r=44), _actor(GIDD, 770, seed=1.9, arm_l=30, arm_r=34)],
             fg="sick_bed"),
    19: dict(decor="sick_room", cam=K, actors=[_actor(UMM, 300, seed=1.2, arm_l=60, arm_r=46), _actor(GIDD, 770, seed=1.9, arm_l=30, arm_r=34)],
             fg="sick_bed"),
    20: dict(decor="sick_room", cam=L, actors=[_actor(ADIL, 262, seed=1.6, arm_l=50, arm_r=40), _actor(GIDD, 770, seed=1.9, arm_l=30, arm_r=34)],
             fg="sick_bed"),
    21: dict(decor="yard", cam=M, actors=[_actor(ADIL, 620, seed=1.1, arm_l=62, arm_r=44)]),
    22: dict(decor="yard", cam=K, actors=[_actor(UMM, 680, seed=1.7, arm_l=56, arm_r=44)]),
    23: dict(decor="yard", cam=L, actors=[_actor(ADIL, 640, seed=1.2, arm_l=58, arm_r=42)]),
    24: dict(decor="home_room", cam=M, actors=[_actor(UMM, 660, seed=1.8, arm_l=60, arm_r=44)]),
    25: dict(decor="home_room", cam=K, actors=[_actor(ADIL, 620, seed=1.1, arm_l=64, arm_r=44)]),
    26: dict(decor="yard", cam=L, actors=[_actor(ADIL, 660, seed=1.6, arm_l=60, arm_r=42)]),
    27: dict(decor="sick_room", cam=M, actors=[_actor(ADIL, 256, seed=1.2, arm_l=48, arm_r=40), _actor(GIDD, 770, seed=1.9, arm_l=30, arm_r=34)],
             fg="sick_bed"),
}


def title_card():
    return house_door()


def moral_card():
    return sick_room()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep110/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
