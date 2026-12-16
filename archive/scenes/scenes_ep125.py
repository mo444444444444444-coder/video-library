#!/usr/bin/env python3
"""scenes_ep125.py - «لا أَسبَحُ وَحدي» - the canal on a hot day.

SAFETY RULE FROM MAIN (16 Dec, before the build): Salim stays ABOVE the water the
whole time - no drowning frame, no face under water, no hand disappearing. The
tension lives in Adel's SHOUT, not in the picture of Salim. And the rule is said
out loud: Adel does not go in, he says why, and the elder says that a drowning
person is pulled with a rope or a stick FROM THE BANK, never by another child.

Plates: canal_bank (near bank + water + far bank) and canal_water (the water line
across the frame, for the shots where Salim is in the canal with his head above).
"""
import rig
from PIL import Image, ImageDraw
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor
from scenes_ep122 import yard_friends, room_evening, SC, Q, SKY, SKY2
from scenes_ep123 import OWNER, UMM, wall_card

ADIL = dict(kind="boy", s=1.38, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
SALIM = dict(kind="boy", s=1.34, fig=dict(dress=hx("#E8DCC0"), vest=hx("#8A5E4A")))
ELDER = dict(OWNER, s=1.46)

WATER_Y = 1150                  # the water line, in design px
WATER = (108, 150, 158)
WATER_L = (140, 180, 186)
WATER_D = (86, 124, 134)
MUD = (176, 150, 112)
MUD_D = (150, 124, 90)
GREEN = (126, 156, 96)
GREEN_D = (100, 128, 76)
ROPE = (196, 164, 106)
ROPE_D = (166, 134, 82)


def _ripples(d, y0, y1, seed=1):
    import random
    rnd = random.Random(seed)
    for k in range(26):
        y = y0 + (y1 - y0) * (k + 0.5) / 26
        x = rnd.uniform(-40, 1080)
        w = rnd.uniform(70, 200)
        d.line(Q((x, y), (x + w, y - 6)), fill=WATER_L, width=int(4 * SC / 2))


def canal_bank():
    """The canal from the near bank: far bank with palms, the water, the mud bank
    where the boys stand (the actor line is GROUND)."""
    im = Image.new("RGB", (2160, 3840), SKY)
    d = ImageDraw.Draw(im)
    d.rectangle(Q((0, 0), (1080, 900)), fill=SKY2)
    # far bank
    d.rectangle(Q((0, 900), (1080, 1010)), fill=GREEN)
    d.rectangle(Q((0, 1000), (1080, 1014)), fill=GREEN_D)
    for x, h in ((120, 150), (330, 118), (760, 165), (960, 130)):
        d.rectangle(Q((x - 9, 900 - h), (x + 9, 930)), fill=(150, 122, 86))
        for a in (-1, 1):
            d.ellipse(Q((x + a * 54 - 46, 900 - h - 34), (x + a * 54 + 46, 900 - h + 46)),
                      fill=GREEN_D if a < 0 else GREEN)
    # water
    d.rectangle(Q((0, 1010), (1080, GROUND)), fill=WATER)
    _ripples(d, 1030, GROUND - 20, seed=3)
    # near bank
    d.rectangle(Q((0, GROUND), (1080, 1920)), fill=MUD)
    for y in range(GROUND + 60, 1920, 110):
        d.rectangle(Q((0, y), (1080, y + 6)), fill=MUD_D)
    # reeds on the near edge
    for x in (60, 130, 900, 980, 1030):
        d.line(Q((x, GROUND + 6), (x + 10, GROUND - 90)), fill=GREEN_D, width=int(5 * SC / 2))
        d.line(Q((x + 12, GROUND + 6), (x + 34, GROUND - 60)), fill=GREEN, width=int(4 * SC / 2))
    return im


def canal_water():
    """The water line across the frame - the shot where Salim is IN the canal with
    his head and shoulders above the water (never below it)."""
    im = Image.new("RGB", (2160, 3840), SKY2)
    d = ImageDraw.Draw(im)
    d.rectangle(Q((0, 0), (1080, 900)), fill=SKY2)
    d.rectangle(Q((0, 900), (1080, 1010)), fill=GREEN)
    d.rectangle(Q((0, 1000), (1080, 1014)), fill=GREEN_D)
    d.rectangle(Q((0, 1014), (1080, 1920)), fill=WATER)
    return im


def _fg():
    return Image.new("RGBA", (2160, 3840), (0, 0, 0, 0))


def water_front():
    """Water drawn OVER the figure from the water line down: only the head and the
    shoulders stay out. The top edge is a soft band of lighter water, so it reads
    as a surface and not as a wall."""
    im = _fg(); d = ImageDraw.Draw(im)
    d.rectangle(Q((0, WATER_Y), (1080, 1920)), fill=WATER + (255,))
    d.rectangle(Q((0, WATER_Y), (1080, WATER_Y + 26)), fill=WATER_L + (255,))
    _ripples(d, WATER_Y + 30, 1900, seed=7)
    for k in range(3):
        d.ellipse(Q((300 + k * 240, WATER_Y + 40), (460 + k * 240, WATER_Y + 92)),
                  outline=WATER_L + (255,), width=int(6 * SC / 2))
    return im


def water_rope():
    """The same water, with the rope coming down from the bank and Salim's two
    hands gripping it AT the surface. His arms are under the water (hidden), so the
    hands are drawn here. Two earlier cuts failed the frame check: loose bars under
    the surface, then a vertical column of bars that read as a ladder (own frame
    check, 16 Dec) - so the fists now sit side by side ALONG the rope."""
    im = water_front(); d = ImageDraw.Draw(im)
    d.line(Q((980, 860), (512, 1150)), fill=ROPE_D + (255,), width=int(20 * SC / 2))
    d.line(Q((980, 860), (512, 1150)), fill=ROPE + (255,), width=int(11 * SC / 2))
    SKIN, SKIN_D = (198, 141, 98, 255), (176, 122, 84, 255)
    for hx, hy in ((492, 1206), (566, 1182)):
        d.rounded_rectangle(Q((hx - 50, hy - 26), (hx + 50, hy + 26)), radius=int(20 * SC),
                            fill=SKIN)
        for f in range(3):
            fx = hx - 32 + f * 26
            d.line(Q((fx, hy - 6), (fx, hy + 24)), fill=SKIN_D, width=int(7 * SC / 2))
        d.rounded_rectangle(Q((hx - 54, hy - 30), (hx - 20, hy - 4)), radius=int(12 * SC),
                            fill=SKIN_D)
    return im


def rope_throw():
    """The elder on the bank, the rope leaving his hand toward the water."""
    im = _fg(); d = ImageDraw.Draw(im)
    d.line(Q((560, GROUND - 210), (1000, GROUND + 130)), fill=ROPE_D + (255,),
           width=int(16 * SC / 2))
    d.line(Q((560, GROUND - 210), (1000, GROUND + 130)), fill=ROPE + (255,),
           width=int(9 * SC / 2))
    for k in range(2):
        d.ellipse(Q((520 + k * 18, GROUND - 250 + k * 30), (610 + k * 18, GROUND - 170 + k * 30)),
                  outline=ROPE + (255,), width=int(10 * SC / 2))
    return im


DECOR = dict(canal_bank=canal_bank, canal_water=canal_water, yard_friends=yard_friends,
             room_evening=room_evening, wall_card=wall_card,
             water_front=water_front, water_rope=water_rope, rope_throw=rope_throw)

AD = dict(z=(1.02, 1.08), pan=(0.03, -0.02), y=0.05)
AE = dict(z=(1.16, 1.26), pan=(-0.05, 0.03), y=0.11)
AF = dict(z=(1.46, 1.34), pan=(0.03, -0.03), y=0.22)

IN_WATER = GROUND + 5          # his feet under the surface; the head stays above it
SIT = dict(SALIM, fig=dict(SALIM["fig"], sit=0.9))

# FACE RULE (main, 16 Dec): closed eyes + smile is JOY ONLY - here s16-s18.
# Every other scene: open eyes, neutral or worried, pupils on the person spoken to.
SCENES = {
    1: dict(decor="canal_bank", cam=AE,
            actors=[_actor(dict(ADIL, expr="neutral", look=2.0), 320, seed=1.2, arm_l=30, arm_r=26),
                    _actor(dict(SALIM, expr="neutral", look=-2.0), 700, seed=2.4, arm_l=32, arm_r=28)]),
    2: dict(decor="canal_bank", cam=AE,
            actors=[_actor(dict(ADIL, expr="neutral", look=2.0), 320, seed=1.4, arm_l=30, arm_r=26),
                    _actor(dict(SALIM, expr="neutral", look=-2.0), 700, seed=2.6, arm_l=36, arm_r=30)]),
    3: dict(decor="canal_bank", cam=AE,
            actors=[_actor(dict(ADIL, expr="neutral", look=2.0), 320, seed=1.6, arm_l=32, arm_r=28),
                    _actor(dict(SALIM, expr="neutral", look=-2.0), 700, seed=2.8, arm_l=30, arm_r=26)]),
    4: dict(decor="canal_bank", cam=AF,
            actors=[_actor(dict(SALIM, expr="neutral", look=-1.2), 520, seed=2.8, arm_l=30, arm_r=26)]),
    5: dict(decor="canal_bank", cam=AE,
            actors=[_actor(dict(SALIM, expr="neutral", look=-1.0), 520, seed=3.0, arm_l=26, arm_r=22)]),
    # s6 in the water: head and shoulders ABOVE the surface, never under it
    6: dict(decor="canal_water", cam=AF,
            actors=[_actor(dict(SALIM, expr="worried", look=-0.8), 520, y=IN_WATER,
                           seed=3.0, arm_l=28, arm_r=24)],
            fg="water_front"),
    # s7 the rule, said out loud: he does NOT go in
    7: dict(decor="canal_bank", cam=AF,
            actors=[_actor(dict(ADIL, expr="call", look=1.6), 470, seed=1.8, arm_l=52, arm_r=20)]),
    8: dict(decor="canal_bank", cam=AF,
            actors=[_actor(dict(ADIL, expr="call", look=1.8), 470, seed=1.8, arm_l=64, arm_r=18)]),
    9: dict(decor="canal_bank", cam=AE,
            actors=[_actor(dict(ELDER, expr="worried", look=-1.4), 520, seed=4.1, arm_l=38, arm_r=34)]),
    10: dict(decor="canal_bank", cam=AE,
             actors=[_actor(dict(ELDER, expr="worried", look=-1.6), 430, seed=4.3, arm_l=54, arm_r=24)],
             fg="rope_throw"),
    11: dict(decor="canal_water", cam=AF,
             actors=[_actor(dict(SALIM, expr="worried", look=1.2), 520, y=IN_WATER,
                            seed=3.2, arm_l=48, arm_r=44)],
             fg="water_rope"),
    12: dict(decor="canal_bank", cam=AE,
             actors=[_actor(dict(SIT, expr="worried", look=-0.8), 430, y=GROUND + 140,
                            seed=3.2, arm_l=26, arm_r=22)]),
    13: dict(decor="canal_bank", cam=AF,
             actors=[_actor(dict(ELDER, expr="neutral", look=-1.4), 470, seed=4.4, arm_l=30, arm_r=26)]),
    14: dict(decor="room_evening", cam=AE,
             actors=[_actor(dict(UMM, expr="neutral", look=2.0), 300, seed=3.1, arm_l=28, arm_r=24),
                     _actor(dict(ADIL, expr="neutral", look=-2.0), 720, seed=1.2, arm_l=30, arm_r=26)]),
    15: dict(decor="room_evening", cam=AF,
             actors=[_actor(dict(UMM, expr="neutral", look=1.2), 420, seed=3.3, arm_l=26, arm_r=22)]),
    16: dict(decor="canal_bank", cam=AD,
             actors=[_actor(dict(ADIL, expr="joy"), 280, seed=1.9, arm_l=34, arm_r=30),
                     _actor(dict(SALIM, expr="joy"), 560, seed=3.1, arm_l=34, arm_r=30),
                     _actor(dict(ELDER, expr="neutral", look=-1.6), 860, seed=4.5,
                            arm_l=-8, arm_r=-8, amp=4)]),
    17: dict(decor="canal_bank", cam=AF,
             actors=[_actor(dict(SALIM, expr="joy"), 520, seed=3.1, arm_l=32, arm_r=28)]),
    18: dict(decor="yard_friends", cam=AE,
             actors=[_actor(dict(ADIL, expr="joy", fig=dict(ADIL["fig"], sit=0.9)), 300, y=GROUND + 150,
                            seed=1.8, arm_l=34, arm_r=30),
                     _actor(dict(SALIM, expr="joy", fig=dict(SALIM["fig"], sit=0.9)), 640, y=GROUND + 150,
                            seed=3.0, arm_l=32, arm_r=28)]),
}


def title_card():
    return wall_card()


def moral_card():
    return wall_card()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep125/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
