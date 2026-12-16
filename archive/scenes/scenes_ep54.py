#!/usr/bin/env python3
"""scenes_ep54.py - «نُحافِظُ عَلى مَكانِنا» - the lane that got its colour back."""
import rig
from PIL import ImageDraw
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep36 import street_morning

ADIL = dict(kind="boy", s=1.27, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
HUMMAM = dict(kind="boy", s=1.26, fig=dict(dress=hx("#DCD6C0"), vest=hx("#8A5A4A")))
SALIM = dict(kind="man", s=1.40, fig=dict(age="elder", robe=hx("#54606E"), vest=hx("#3E3226")))
MAN = dict(kind="man", s=1.36, fig=dict(robe=hx("#5A4A3E"), vest=hx("#6E5A3A")))

S = 2.0
SACK = (216, 208, 186)
SACK_D = (186, 176, 152)
PAPER = (238, 232, 214)
PEEL = (216, 196, 92)
BIN = (150, 112, 74)
BIN_D = (116, 84, 54)


def _litter(d, spots):
    for i, (x, y, kind) in enumerate(spots):
        d.ellipse([(x - 40) * S, (y - 6) * S, (x + 40) * S, (y + 10) * S], fill=(168, 146, 116))
        if kind == "sack":
            d.ellipse([(x - 34) * S, (y - 46) * S, (x + 34) * S, (y + 2) * S], fill=SACK)
            d.ellipse([(x - 24) * S, (y - 38) * S, (x + 16) * S, (y - 10) * S], fill=SACK_D)
        elif kind == "paper":
            d.polygon([(x - 26, y) * 0 + ((x - 26) * S, y * S), ((x + 18) * S, (y - 12) * S),
                       ((x + 30) * S, (y + 2) * S), ((x - 12) * S, (y + 8) * S)], fill=PAPER)
        else:
            d.ellipse([(x - 12) * S, (y - 10) * S, (x + 12) * S, (y + 4) * S], fill=PEEL)


def street_litter():
    """The lane before: sacks, paper and peels along the side."""
    im = street_morning().copy()
    d = ImageDraw.Draw(im)
    _litter(d, [(300, GROUND - 6, "sack"), (470, GROUND + 6, "paper"),
                (760, GROUND - 4, "peel"), (880, GROUND + 4, "paper"),
                (560, GROUND + 2, "sack")])
    return im


def street_bin():
    """The lane after: clean ground with the wooden bin by the wall."""
    im = street_morning().copy()
    d = ImageDraw.Draw(im)

    def P(*xy):
        return [(a * S, b * S) for a, b in xy]

    x = 880
    d.ellipse(P((x - 80, GROUND - 8), (x + 80, GROUND + 14)), fill=(160, 140, 112))
    d.rectangle(P((x - 62, GROUND - 150), (x + 62, GROUND)), fill=BIN)
    d.rectangle(P((x - 68, GROUND - 168), (x + 68, GROUND - 148)), fill=BIN_D)
    d.rectangle(P((x - 40, GROUND - 120), (x + 40, GROUND - 46)), fill=(232, 226, 208))
    d.line(P((x - 30, GROUND - 100), (x + 30, GROUND - 100)), fill=BIN_D, width=int(4 * S))
    d.line(P((x - 30, GROUND - 84), (x + 30, GROUND - 84)), fill=BIN_D, width=int(4 * S))
    return im


DECOR = dict(street_litter=street_litter, street_bin=street_bin,
             street_morning=street_morning, courtyard=courtyard)

A = dict(z=(1.0, 1.14), pan=(0.05, -0.02), y=0.10)
B = dict(z=(1.08, 1.22), pan=(-0.06, 0.02), y=0.10)
C = dict(z=(1.16, 1.02), pan=(0.03, 0.0), y=0.12)
D = dict(z=(1.02, 1.16), pan=(-0.02, -0.05), y=0.06)
E = dict(z=(1.20, 1.06), pan=(0.07, 0.01), y=0.14)
F = dict(z=(1.04, 1.20), pan=(-0.08, 0.03), y=0.08)

SCENES = {
    1: dict(decor="street_litter", cam=A, actors=[_actor(ADIL, 620, seed=1.1, arm_l=40, arm_r=44)]),
    2: dict(decor="street_litter", cam=B, actors=[]),
    3: dict(decor="street_litter", cam=C, actors=[_actor(ADIL, 620, seed=1.6, arm_l=36, arm_r=40)]),
    4: dict(decor="street_litter", cam=D, actors=[_actor(HUMMAM, 620, seed=1.2, arm_l=74, arm_r=44)]),
    5: dict(decor="street_litter", cam=E, actors=[_actor(ADIL, 520, seed=1.8, arm_l=58, arm_r=54),
                                                 _actor(HUMMAM, 800, flip=True, seed=1.1, arm_l=56, arm_r=58)]),
    6: dict(decor="street_litter", cam=F, actors=[_actor(HUMMAM, 620, seed=1.4, arm_l=62, arm_r=48)]),
    7: dict(decor="street_litter", cam=A, actors=[_actor(ADIL, 620, seed=1.9, arm_l=64, arm_r=48)]),
    8: dict(decor="street_litter", cam=B, actors=[_actor(HUMMAM, 620, seed=1.2, arm_l=36, arm_r=40)]),
    9: dict(decor="street_litter", cam=C, actors=[_actor(SALIM, 620, seed=1.7, arm_l=70, arm_r=46)]),
    10: dict(decor="street_litter", cam=D, actors=[_actor(SALIM, 620, seed=1.1, arm_l=66, arm_r=48)]),
    11: dict(decor="street_litter", cam=E, actors=[_actor(ADIL, 620, seed=1.8, arm_l=84, arm_r=44)]),
    12: dict(decor="street_litter", cam=F, actors=[_actor(HUMMAM, 620, seed=1.3, arm_l=76, arm_r=44)]),
    13: dict(decor="street_morning", cam=A, actors=[_actor(ADIL, 520, seed=1.5, arm_l=74, arm_r=46),
                                                    _actor(HUMMAM, 800, flip=True, seed=1.1, arm_l=72, arm_r=48)]),
    14: dict(decor="street_morning", cam=B, actors=[_actor(ADIL, 620, seed=1.9, arm_l=70, arm_r=46)]),
    15: dict(decor="street_morning", cam=C, actors=[_actor(SALIM, 620, seed=1.2, arm_l=64, arm_r=48)]),
    16: dict(decor="street_morning", cam=D, actors=[_actor(ADIL, 620, seed=1.6, arm_l=76, arm_r=44)]),
    17: dict(decor="street_bin", cam=E, actors=[_actor(ADIL, 560, seed=1.1, arm_l=78, arm_r=44)]),
    18: dict(decor="street_bin", cam=F, actors=[_actor(SALIM, 620, seed=1.7, arm_l=70, arm_r=46)]),
    19: dict(decor="street_bin", cam=A, actors=[_actor(MAN, 620, seed=1.3, arm_l=64, arm_r=48)]),
    20: dict(decor="street_bin", cam=B, actors=[_actor(MAN, 620, seed=1.8, arm_l=62, arm_r=48)]),
    21: dict(decor="street_bin", cam=C, actors=[_actor(ADIL, 560, seed=1.1, arm_l=80, arm_r=44)]),
    22: dict(decor="street_bin", cam=D, actors=[_actor(MAN, 620, seed=1.5, arm_l=72, arm_r=46)]),
    23: dict(decor="street_bin", cam=E, actors=[_actor(HUMMAM, 620, seed=1.9, arm_l=60, arm_r=50)]),
    24: dict(decor="street_bin", cam=F, actors=[_actor(ADIL, 620, seed=1.2, arm_l=64, arm_r=48)]),
    25: dict(decor="street_bin", cam=A, actors=[_actor(ADIL, 520, seed=1.6, arm_l=56, arm_r=58),
                                                _actor(HUMMAM, 800, flip=True, seed=1.1, arm_l=58, arm_r=54)]),
    26: dict(decor="street_bin", cam=B, actors=[_actor(ADIL, 620, seed=1.4, arm_l=58, arm_r=54)]),
    27: dict(decor="courtyard", cam=C, actors=[]),
}


def title_card():
    return street_bin()


def moral_card():
    return courtyard()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep54/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
