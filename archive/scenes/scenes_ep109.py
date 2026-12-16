#!/usr/bin/env python3
"""scenes_ep109.py - «أُساعِدُ في المَطبَخ» - the day he helped his mother cook.

The kitchen, the room, the pantry from ep108, and the yard with its plant.
"""
import rig
from PIL import Image, ImageDraw, ImageOps
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep25 import room
from scenes_ep63 import courtyard_plant
from scenes_ep77 import kitchen
from scenes_ep108 import pantry_shelf

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
AKH = dict(kind="boy", s=1.06, fig=dict(dress=hx("#D8CDBA"), vest=hx("#8A6A4A")))
UKHT = dict(kind="granny", s=1.12, fig=dict(age="girl", dress=hx("#D8C6C0")))
UMM = dict(kind="granny", s=1.34, fig=dict(dress=hx("#B9C6BE")))
DAYF = dict(kind="man", s=1.32, fig=dict(robe=hx("#D8D2BE"), vest=hx("#5A6470"), head="cap", beard_len="short"))
GIDD = dict(kind="man", s=1.34, fig=dict(robe=hx("#E4DECA"), vest=hx("#7A6A52"), head="turban", beard_len="long"))


def cook_table():
    """The kitchen mirrored (window right, lamp left). The work table is the
    FOREGROUND plate cook_table_fg(), drawn over the figures so they stand
    behind it (parent, 2026-12-15: their feet must not sit on the table top).
    """
    # room() not kitchen(): kitchen() carries a tray on the floor, and a stray
    # plate under the table read as a mistake (parent, 2026-12-15).
    return ImageOps.mirror(room().convert("RGB"))


def cook_table_fg():
    """The work table drawn OVER the figures, with a shallow top surface.

    The top is a flat trapezoid (wider at the front) in a lighter wood, so the
    bowl and the cutting board sit ON it with their own small shadows instead of
    floating (parent, 2026-12-15). The back edge crosses the figures' waist and
    the front face hides their legs, so nobody stands on the table.
    """
    base = cook_table()
    lay = Image.new("RGBA", base.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    S = 2.0

    def P(*xy):
        return [(a * S, b * S) for a, b in xy]

    TOP = GROUND - 150          # back edge, at the figures' waist
    BOT = GROUND + 40           # front edge
    FACE = BOT + 78             # bottom of the front face
    for lx in (200, 800):
        d.rectangle(P((lx, FACE - 30), (lx + 38, FACE + 120)), fill=(146, 110, 76, 255))
    d.polygon(P((200, TOP), (880, TOP), (990, BOT), (90, BOT)), fill=(212, 174, 130, 255))
    d.rectangle(P((90, BOT), (990, FACE)), fill=(166, 128, 90, 255))
    d.rectangle(P((90, FACE - 16), (990, FACE)), fill=(146, 110, 78, 255))
    d.ellipse(P((186, TOP + 66), (426, TOP + 118)), fill=(120, 96, 70, 90))
    d.ellipse(P((176, TOP - 40), (416, TOP + 104)), fill=(230, 224, 204, 255))
    d.ellipse(P((198, TOP - 26), (394, TOP + 78)), fill=(150, 176, 110, 255))
    for i, col in enumerate([(196, 92, 72), (226, 168, 96), (120, 150, 96)]):
        d.ellipse(P((214 + i * 62, TOP - 30), (268 + i * 62, TOP + 18)), fill=col + (255,))
    d.ellipse(P((640, TOP + 92), (930, TOP + 138)), fill=(120, 96, 70, 90))
    d.rounded_rectangle(P((626, TOP + 34), (944, TOP + 122)), radius=9 * S, fill=(206, 170, 120, 255))
    d.polygon(P((678, TOP + 90), (818, TOP + 90), (818, TOP + 96), (678, TOP + 98)),
              fill=(150, 122, 92, 90))
    d.polygon(P((676, TOP + 74), (816, TOP + 74), (816, TOP + 84), (676, TOP + 86)),
              fill=(178, 182, 186, 255))
    d.rectangle(P((816, TOP + 72), (864, TOP + 86)), fill=(96, 70, 48, 255))
    return lay


def cook_room():
    """The kitchen as the title plate."""
    return ImageOps.mirror(kitchen().convert("RGB"))


def home_room():
    """The room the guests sit in (the ep25 room, unmirrored)."""
    return room()


def pantry():
    """The pantry shelf from ep108."""
    return pantry_shelf()


def yard_plant():
    """The courtyard with the plant: the closing frame."""
    return courtyard_plant()


DECOR = dict(cook_table=cook_table, cook_table_fg=cook_table_fg, cook_room=cook_room,
             home_room=home_room, pantry=pantry, yard_plant=yard_plant)

# camera moves: G is the wider angle, H the tighter one, alternating scene by scene
G = dict(z=(1.26, 1.08), pan=(-0.11, 0.06), y=0.16)
H = dict(z=(1.00, 1.19), pan=(0.10, -0.05), y=0.04)

SCENES = {
    1: dict(decor="cook_table", cam=G, actors=[_actor(UMM, 660, seed=1.1, arm_l=62, arm_r=44)]),
    2: dict(decor="cook_table", cam=H, actors=[_actor(ADIL, 660, seed=1.6, arm_l=58, arm_r=42)]),
    3: dict(decor="cook_table", cam=G, actors=[_actor(UMM, 660, seed=1.2, arm_l=66, arm_r=44)]),
    4: dict(decor="cook_table", cam=H, actors=[_actor(ADIL, 660, seed=1.7, arm_l=60, arm_r=44)]),
    5: dict(decor="cook_table", cam=G, actors=[_actor(ADIL, 660, seed=1.1, arm_l=50, arm_r=40)]),
    6: dict(decor="cook_table", cam=H, actors=[_actor(UMM, 660, seed=1.8, arm_l=64, arm_r=46)]),
    7: dict(decor="cook_table", cam=G, actors=[_actor(UMM, 660, seed=1.2, arm_l=68, arm_r=46)]),
    8: dict(decor="cook_table", cam=H, actors=[_actor(ADIL, 660, seed=1.6, arm_l=56, arm_r=42)]),
    9: dict(decor="cook_table", cam=G, actors=[_actor(ADIL, 660, seed=1.1, arm_l=48, arm_r=38)]),
    10: dict(decor="cook_table", cam=H, actors=[_actor(UMM, 660, seed=1.7, arm_l=62, arm_r=44)]),
    11: dict(decor="home_room", cam=G, actors=[_actor(ADIL, 660, seed=1.2, arm_l=66, arm_r=44)]),
    12: dict(decor="home_room", cam=H, actors=[_actor(UKHT, 660, seed=1.8, arm_l=60, arm_r=44)]),
    13: dict(decor="home_room", cam=G, actors=[_actor(DAYF, 660, seed=1.1, arm_l=58, arm_r=42)]),
    14: dict(decor="cook_table", cam=H, actors=[_actor(ADIL, 660, seed=1.6, arm_l=64, arm_r=44)]),
    15: dict(decor="home_room", cam=G, actors=[_actor(ADIL, 660, seed=1.2, arm_l=62, arm_r=44)]),
    16: dict(decor="home_room", cam=H, actors=[_actor(DAYF, 660, seed=1.7, arm_l=60, arm_r=44)]),
    17: dict(decor="home_room", cam=G, actors=[_actor(UMM, 660, seed=1.1, arm_l=64, arm_r=46)]),
    18: dict(decor="home_room", cam=H, actors=[_actor(DAYF, 660, seed=1.8, arm_l=62, arm_r=44)]),
    19: dict(decor="home_room", cam=G, actors=[_actor(ADIL, 660, seed=1.2, arm_l=58, arm_r=42)]),
    20: dict(decor="cook_table", cam=H, actors=[_actor(ADIL, 660, seed=1.6, arm_l=60, arm_r=44)]),
    21: dict(decor="home_room", cam=G, actors=[_actor(ADIL, 660, seed=1.1, arm_l=66, arm_r=44)]),
    22: dict(decor="home_room", cam=H, actors=[_actor(UMM, 660, seed=1.7, arm_l=62, arm_r=44)]),
    23: dict(decor="home_room", cam=G, actors=[_actor(UMM, 660, seed=1.2, arm_l=64, arm_r=46)]),
    24: dict(decor="home_room", cam=H, actors=[_actor(ADIL, 660, seed=1.8, arm_l=58, arm_r=42)]),
    25: dict(decor="pantry", cam=G, actors=[_actor(ADIL, 660, seed=1.1, arm_l=56, arm_r=42)]),
    26: dict(decor="cook_table", cam=H, actors=[_actor(ADIL, 660, seed=1.6, arm_l=62, arm_r=44)]),
    27: dict(decor="cook_table", cam=G, actors=[_actor(UMM, 660, seed=1.2, arm_l=60, arm_r=44)]),
}


for _sc in SCENES.values():
    if _sc["decor"] == "cook_table":
        _sc["fg"] = "cook_table_fg"


def title_card():
    return cook_room()


def moral_card():
    return yard_plant()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep109/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
