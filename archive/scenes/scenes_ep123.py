#!/usr/bin/env python3
"""scenes_ep123.py - «الأَمانَةُ كَنز» - the wallet in the market.

The spine is NOT "a boy is tempted and returns the money" - ep04, ep14 and ep84
already did that three times. Here the pressure comes from the FRIEND: Salim says
"nobody saw us, take it", and Adel has to stand against his friend, not against
his own wish. The market and the room plates are ep122's (same village, same look).

Rules: Fusha only; hard cuts; every caption's named thing visible in its own
frame; the wallet scene is a moment of PRESSURE (open eyes, neutral face, the
camera on the wallet in his hands), never joy - joy is s15-s16 only.
"""
import rig
from PIL import Image, ImageDraw
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor
from scenes_ep122 import (souq_veg, room_evening, yard_friends, SC, SKY, Q,
                          WALL, WALL_D, WALL_L, DOOR_D, WOOD)

ADIL = dict(kind="boy", s=1.38, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
SALIM = dict(kind="boy", s=1.34, fig=dict(dress=hx("#E8DCC0"), vest=hx("#8A5E4A")))
# the wallet's owner: an elder in a light-blue robe - a colour no earlier episode
# gave an old man, so he is told apart by robe + cap, not by the palette alone
OWNER = dict(kind="man", s=1.46, fig=dict(robe=hx("#AFC3CE"), age="elder", head="cap"))
UMM = dict(kind="granny", s=1.30, fig=dict(dress=hx("#B06A72")))

CARD_WALL = (240, 226, 198)
CARD_WALL_D = (214, 198, 168)
SKIN_HAND = (198, 141, 98)
LEATHER = (128, 84, 52)
LEATHER_D = (100, 64, 38)
LEATHER_L = (152, 104, 66)
# money has to read as MONEY: warm gold, never the greenish tone that made the
# first cut of the wallet look like an open book (main, 16 Dec frame check)
NOTE = (226, 202, 132)
NOTE_D = (198, 174, 104)


def _wallet_on_ground(d, cx, base):
    """The wallet lying on the sand by the vegetable crate (s2)."""
    d.polygon(Q((cx - 52, base - 34), (cx + 52, base - 44),
                (cx + 56, base - 6), (cx - 48, base + 4)), fill=LEATHER_D)
    d.polygon(Q((cx - 46, base - 30), (cx + 46, base - 39),
                (cx + 49, base - 12), (cx - 43, base - 3)), fill=LEATHER)
    d.rectangle(Q((cx - 40, base - 26), (cx + 40, base - 18)), fill=LEATHER_L)


def souq_wallet():
    """souq_veg plus the wallet on the ground at the crate's near corner."""
    im = souq_veg()
    d = ImageDraw.Draw(im)
    _wallet_on_ground(d, 300, GROUND + 34)
    return im


def wall_card():
    im = Image.new("RGB", (2160, 3840), CARD_WALL)
    d = ImageDraw.Draw(im)
    d.rectangle(Q((0, 0), (1080, 240)), fill=CARD_WALL_D)
    for y in range(280, 1920, 140):
        d.rectangle(Q((0, y), (1080, y + 4)), fill=(226, 212, 182))
    d.rectangle(Q((0, 1770), (1080, 1920)), fill=CARD_WALL_D)
    return im


# ------------------------------------------------------------------ foreground
def _fg():
    return Image.new("RGBA", (2160, 3840), (0, 0, 0, 0))


def _hand(d, cx, cy, r=26):
    d.ellipse(Q((cx - r, cy - r * 0.8), (cx + r, cy + r * 0.8)), fill=SKIN_HAND)


def _notes(d, cx, top, w=96, n=3):
    for k in range(n):
        y = top + k * 9
        d.polygon(Q((cx - w / 2 + k * 3, y), (cx + w / 2 - k * 2, y - 4),
                    (cx + w / 2 - k * 2, y + 26), (cx - w / 2 + k * 3, y + 30)),
                  fill=NOTE if k % 2 == 0 else NOTE_D)


def _wallet(d, cx, cy, w=150, h=92, notes=3):
    """One leather wallet, held landscape: a body, a flap across the top, and the
    notes fanning OUT of the top edge. Two symmetric halves with pale pages read as
    an open book (main, 16 Dec) - so: one body, warm gold notes, no pages."""
    for k in range(notes):
        nx = cx - w * 0.26 + k * w * 0.24
        d.polygon(Q((nx - 18, cy - h * 0.20), (nx + 18, cy - h * 0.26),
                    (nx + 26, cy - h * 1.10), (nx - 14, cy - h * 1.02)),
                  fill=NOTE if k % 2 == 0 else NOTE_D)
    d.polygon(Q((cx - w / 2 - 4, cy - h / 2), (cx + w / 2 + 4, cy - h / 2 - 6),
                (cx + w / 2 + 6, cy + h / 2), (cx - w / 2 - 2, cy + h / 2 + 6)), fill=LEATHER_D)
    d.polygon(Q((cx - w / 2, cy - h / 2 + 4), (cx + w / 2, cy - h / 2 - 2),
                (cx + w / 2, cy + h / 2 - 6), (cx - w / 2, cy + h / 2)), fill=LEATHER)
    d.polygon(Q((cx - w / 2, cy - h / 2 + 4), (cx + w / 2, cy - h / 2 - 2),
                (cx + w / 2, cy - h * 0.06), (cx - w / 2, cy)), fill=LEATHER_L)
    d.line([(cx - w / 2 + 10, cy + h * 0.14), (cx + w / 2 - 10, cy + h * 0.08)], fill=LEATHER_D, width=3)


def wallet_open():
    """s3: the wallet open in Adel's two hands, the money showing - chest height, his
    hands drawn OVER the leather so it reads as held."""
    im = _fg(); d = ImageDraw.Draw(im)
    cx, cy = 420, GROUND - 178
    _wallet(d, cx, cy)
    _hand(d, cx - 66, cy + 40)
    _hand(d, cx + 66, cy + 40)
    return im


def wallet_shut():
    """s7: the wallet CLOSED, in his hand down at his side - he is hiding it."""
    im = _fg(); d = ImageDraw.Draw(im)
    cx, cy = 520, GROUND - 196
    _wallet(d, cx, cy, w=124, h=76, notes=0)
    _hand(d, cx + 8, cy + 6, r=30)
    return im


def wallet_out():
    """s12: the hand-over. The sleeve and the hand are DRAWN in this plate, from
    Adel's shoulder to the wallet, so the arm really reads as reaching out toward
    the owner instead of hanging at his side."""
    im = _fg(); d = ImageDraw.Draw(im)
    cx, cy = 520, GROUND - 250
    d.line([Q((330, GROUND - 258))[0], Q((cx - 46, cy + 6))[0]], fill=hx("#EFE8D4"),
           width=int(30 * SC))
    d.ellipse(Q((330 - 20, GROUND - 258 - 20), (330 + 20, GROUND - 258 + 20)), fill=hx("#EFE8D4"))
    _wallet(d, cx, cy, w=150, h=92, notes=3)
    _hand(d, cx - 52, cy + 14)
    return im


def wallet_owner():
    """s13: the owner opening it in his own two hands."""
    im = _fg(); d = ImageDraw.Draw(im)
    cx, cy = 470, GROUND - 240
    _wallet(d, cx, cy, w=140, h=86, notes=2)
    _hand(d, cx - 58, cy + 34)
    _hand(d, cx + 58, cy + 34)
    return im


DECOR = dict(souq_veg=souq_veg, souq_wallet=souq_wallet, room_evening=room_evening,
             yard_friends=yard_friends, wall_card=wall_card,
             wallet_open=wallet_open, wallet_shut=wallet_shut,
             wallet_out=wallet_out, wallet_owner=wallet_owner)

AD = dict(z=(1.02, 1.08), pan=(0.03, -0.02), y=0.05)
AE = dict(z=(1.16, 1.26), pan=(-0.05, 0.03), y=0.11)
AF = dict(z=(1.46, 1.34), pan=(0.03, -0.03), y=0.22)

# FACE RULE (main, 16 Dec 2026): closed eyes + smile is JOY ONLY - here s15-s16.
# Every other scene: open eyes, neutral or worried, pupils on the person spoken to.
SCENES = {
    1: dict(decor="souq_veg", cam=AE,
            actors=[_actor(dict(ADIL, expr="neutral", look=2.0), 320, seed=1.2, arm_l=30, arm_r=26),
                    _actor(dict(SALIM, expr="neutral", look=-2.0), 700, seed=2.4, arm_l=32, arm_r=28)]),
    2: dict(decor="souq_wallet", cam=AE,
            actors=[_actor(dict(ADIL, expr="neutral", look=-1.4), 430, seed=1.5, arm_l=28, arm_r=24)]),
    # s3 the wallet moment: open eyes, neutral face, camera on the wallet in his hands
    3: dict(decor="souq_veg", cam=AF,
            actors=[_actor(dict(ADIL, expr="neutral", look=-0.8), 420, seed=1.5, arm_l=40, arm_r=40)],
            fg="wallet_open"),
    4: dict(decor="souq_veg", cam=AE,
            actors=[_actor(dict(ADIL, expr="neutral", look=2.0), 320, seed=1.5, arm_l=30, arm_r=26),
                    _actor(dict(SALIM, expr="neutral", look=-2.0), 700, seed=2.6, arm_l=34, arm_r=30)]),
    5: dict(decor="souq_veg", cam=AE,
            actors=[_actor(dict(ADIL, expr="neutral", look=2.0), 320, seed=1.7, arm_l=32, arm_r=28),
                    _actor(dict(SALIM, expr="neutral", look=-2.0), 700, seed=2.8, arm_l=30, arm_r=26)]),
    6: dict(decor="souq_veg", cam=AF,
            actors=[_actor(dict(SALIM, expr="worried", look=-1.6), 520, seed=2.6, arm_l=28, arm_r=24)]),
    7: dict(decor="souq_veg", cam=AE,
            actors=[_actor(dict(ADIL, expr="worried", look=-1.0), 420, seed=1.9, arm_l=26, arm_r=24)],
            fg="wallet_shut"),
    8: dict(decor="room_evening", cam=AE,
            actors=[_actor(dict(UMM, expr="worried", look=2.0), 300, seed=3.1, arm_l=28, arm_r=24),
                    _actor(dict(ADIL, expr="worried", look=-2.0), 720, seed=1.2, arm_l=30, arm_r=26)]),
    9: dict(decor="room_evening", cam=AF,
            actors=[_actor(dict(UMM, expr="worried", look=2.0), 360, seed=3.3, arm_l=26, arm_r=22),
                    _actor(dict(ADIL, expr="worried", look=-2.0, fig=dict(ADIL["fig"], bob=-0.10)),
                           690, seed=1.4, arm_l=24, arm_r=20)]),
    10: dict(decor="souq_veg", cam=AE,
             actors=[_actor(dict(OWNER, expr="worried", look=1.0), 520, seed=4.1, arm_l=44, arm_r=40)]),
    11: dict(decor="souq_veg", cam=AF,
             actors=[_actor(dict(OWNER, expr="worried", look=-1.4), 480, seed=4.3, arm_l=30, arm_r=26)]),
    # s12 the hand-over
    12: dict(decor="souq_veg", cam=AE,
             actors=[_actor(dict(ADIL, expr="neutral", look=2.0), 300, seed=1.6, arm_l=30, arm_r=52),
                     _actor(dict(OWNER, expr="worried", look=-2.0), 760, seed=4.1,
                            arm_l=-10, arm_r=-10, amp=4)],
             fg="wallet_out"),
    13: dict(decor="souq_veg", cam=AF,
             actors=[_actor(dict(OWNER, expr="neutral", look=-1.0), 470, seed=4.4, arm_l=34, arm_r=34)],
             fg="wallet_owner"),
    14: dict(decor="souq_veg", cam=AE,
             actors=[_actor(dict(SALIM, expr="worried", look=2.0, fig=dict(SALIM["fig"], bob=-0.10)),
                            300, seed=2.9, arm_l=22, arm_r=18),
                     _actor(dict(ADIL, expr="neutral", look=-2.0), 700, seed=1.8, arm_l=28, arm_r=24)]),
    15: dict(decor="souq_veg", cam=AE,
             actors=[_actor(dict(ADIL, expr="happy"), 320, seed=1.8, arm_l=32, arm_r=28),
                     _actor(dict(SALIM, expr="happy"), 700, seed=2.9, arm_l=34, arm_r=30)]),
    16: dict(decor="yard_friends", cam=AE,
             actors=[_actor(dict(ADIL, expr="happy", fig=dict(ADIL["fig"], sit=0.9)), 300, y=GROUND + 150,
                            seed=1.8, arm_l=34, arm_r=30),
                     _actor(dict(SALIM, expr="happy", fig=dict(SALIM["fig"], sit=0.9)), 640, y=GROUND + 150,
                            seed=3.0, arm_l=32, arm_r=28)]),
}


def title_card():
    return wall_card()


def moral_card():
    return wall_card()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep123/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
