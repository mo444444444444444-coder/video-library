#!/usr/bin/env python3
"""scenes_ep121.py - «أَقرَأُ الرِّسالَةَ لِمَن لا يَقرَأ» - the letter Umm Hasan waited for.

New plates for this episode (none of them exists in an earlier episode):
  yard_house()  - Umm Hasan's courtyard in the late afternoon: a mud-brick wall
                  with a wooden door and a small window, a straw mat on the swept
                  ground, a clay water jar, a low stool.
  mat_close()   - closer on the mat and the wall behind it (the reading scenes).
  letter_close()- a close-up of the letter itself: cream paper, ruled lines of
                  writing, a hand holding it.
  wall_card()   - the bare warm-cream wall both cards sit on (a tone no earlier
                  episode used).

Rules: every base on GROUND; both cards on a bare wall; hard cuts only; every
caption's named thing visible in its own frame; the silent held shot (s16) has
no caption at all.
"""
import rig
from PIL import Image, ImageDraw
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor

ADIL = dict(kind="boy", s=1.38, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
UMM = dict(kind="granny", s=1.30, fig=dict(dress=hx("#B9C6BE")))

SC = 2.0
SKY = (244, 224, 186)
SKY2 = (252, 238, 204)
GROUND_C = (206, 182, 146)
GROUND_D = (182, 156, 120)
WALL = (198, 172, 138)
WALL_D = (172, 146, 112)
WALL_L = (214, 190, 156)
DOOR = (146, 108, 74)
DOOR_D = (118, 84, 56)
MAT = (206, 168, 112)
MAT_D = (176, 138, 88)
JAR = (186, 122, 88)
JAR_D = (156, 96, 66)
PAPER = (248, 242, 226)
PAPER_D = (226, 216, 196)
INK = (86, 76, 68)
CARD_WALL = (236, 222, 196)
CARD_WALL_D = (212, 196, 168)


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


def _door(d, x0, x1):
    d.rectangle(Q((x0, GROUND - 340), (x1, GROUND)), fill=DOOR_D)
    d.rectangle(Q((x0 + 14, GROUND - 326), (x1 - 14, GROUND)), fill=DOOR)
    d.rectangle(Q((x0 + 34, GROUND - 300), (x0 + 54, GROUND)), fill=DOOR_D)
    d.rectangle(Q((x1 - 54, GROUND - 300), (x1 - 34, GROUND)), fill=DOOR_D)


def _window(d, x0, x1, y0, y1):
    d.rectangle(Q((x0 - 8, y0 - 8), (x1 + 8, y1 + 8)), fill=DOOR_D)
    d.rectangle(Q((x0, y0), (x1, y1)), fill=(250, 232, 196))
    d.rectangle(Q((x0, (y0 + y1) / 2 - 5), (x1, (y0 + y1) / 2 + 5)), fill=DOOR_D)


def _mat(d, x0, x1, y):
    d.rectangle(Q((x0, y), (x1, y + 40)), fill=MAT_D)
    d.rectangle(Q((x0, y), (x1, y + 30)), fill=MAT)
    for x in range(int(x0) + 20, int(x1) - 10, 34):
        d.rectangle(Q((x, y + 4), (x + 6, y + 28)), fill=MAT_D)


def _jar(d, cx, cy, r):
    d.ellipse(Q((cx - r, cy - r * 1.2), (cx + r, cy + r * 1.2)), fill=JAR_D)
    d.ellipse(Q((cx - r + 8, cy - r * 1.1), (cx + r - 8, cy + r * 1.1)), fill=JAR)
    d.ellipse(Q((cx - r * 0.5, cy - r * 1.3), (cx + r * 0.5, cy - r * 0.8)), fill=JAR_D)


def yard_house():
    """Umm Hasan's courtyard in the late afternoon."""
    im = Image.new("RGB", (2160, 3840), SKY)
    d = ImageDraw.Draw(im)
    _sky(d)
    _wall(d, 0, 1080, 520)
    _door(d, 120, 330)
    _window(d, 760, 940, 660, 880)
    d.rectangle(Q((0, GROUND), (1080, 1920)), fill=GROUND_C)
    for y in range(GROUND + 50, 1920, 104):
        d.rectangle(Q((0, y), (1080, y + 6)), fill=GROUND_D)
    _mat(d, 420, 900, GROUND + 120)
    _jar(d, 980, GROUND + 210, 76)
    return im


def mat_close():
    """Closer on the mat and the wall behind it."""
    im = Image.new("RGB", (2160, 3840), WALL_L)
    d = ImageDraw.Draw(im)
    d.rectangle(Q((0, 0), (1080, GROUND - 120)), fill=WALL)
    d.rectangle(Q((0, GROUND - 160), (1080, GROUND - 120)), fill=WALL_D)
    for y in range(700, GROUND, 92):
        d.rectangle(Q((0, y), (1080, y + 5)), fill=WALL_D)
    d.rectangle(Q((0, GROUND), (1080, 1920)), fill=GROUND_C)
    for y in range(GROUND + 50, 1920, 104):
        d.rectangle(Q((0, y), (1080, y + 6)), fill=GROUND_D)
    _mat(d, 120, 980, GROUND + 140)
    _seated_granny(d)
    return im


def _lines(d, x0, y0, x1, y1):
    """The ruled lines of handwriting on the letter. The FIRST line runs the full
    inner width of the paper, because the name «حَسَن» is written on it and its
    baseline must sit on that line (main, 00:35)."""
    rows = 6
    for k in range(rows):
        y = y0 + (y1 - y0) * (k + 1) / (rows + 1)
        xa = x0 + 30 if k == 0 else x0 + 40
        xb = x1 - 10 if k == 0 else (x1 - (120 if k == rows - 1 else 40))
        d.rectangle(Q((xa, y), (xb, y + 5)), fill=INK)


FONT_LETTER = "/usr/share/fonts/truetype/noto/NotoNaskhArabic-Bold.ttf"
WORD = "حَسَن"          # the name on the first line - block 15 reads it aloud


def _hassan(d, right_x, baseline_y, fs, dark_ha=True):
    """The name «حَسَن» written on the letter in the same Naskh face as the cards,
    right-aligned so the ح is the rightmost letter, with the ح itself in a DARKER
    ink than the rest of the word (main, 00:33: 'the letter ha darker or
    underlined, and the finger on the ha'). The darker letter is the same glyph
    from the same shaped word, clipped by ink column, so the joins stay correct."""
    from PIL import ImageFont
    font = ImageFont.truetype(FONT_LETTER, int(fs * SC), layout_engine=ImageFont.Layout.RAQM)
    kw = dict(font=font, anchor="rs", direction="rtl", language="ar")
    x, y = right_x * SC, baseline_y * SC
    d.text((x, y), WORD, fill=INK, **kw)
    im = getattr(d, "_image", None)
    if not dark_ha or im is None:
        return
    TW, TH = int(fs * SC * 4.2), int(fs * SC * 2.6)
    AX, AY = int(fs * SC * 3.8), int(fs * SC * 2.0)
    tile = Image.new("RGBA", (TW, TH), (0, 0, 0, 0))
    ImageDraw.Draw(tile).text((AX, AY), WORD, fill=(44, 34, 28, 255), **kw)
    ib = tile.getbbox()
    if ib:
        cut = int(ib[2] - (ib[2] - ib[0]) * 0.40)
        px = tile.load()
        for xx in range(0, max(0, min(cut, TW))):
            for yy in range(TH):
                if px[xx, yy][3]:
                    px[xx, yy] = (0, 0, 0, 0)
    im.paste(tile, (int(x - AX), int(y - AY)), tile)


def _seated_granny(d, cx=560, cy=None):
    """Umm Hasan sitting on the mat: folded legs, a wide dress, a white headscarf,
    one open eye, a small smile. Drawn on the plate (the rig has no sit for her)."""
    base = cy if cy is not None else GROUND + 130
    d.ellipse(Q((cx - 150, base - 40), (cx + 150, base + 70)), fill=(176, 190, 184))
    d.ellipse(Q((cx - 140, base - 46), (cx + 140, base + 54)), fill=(186, 200, 194))
    d.polygon(Q((cx - 96, base - 210), (cx + 96, base - 210), (cx + 132, base - 10),
                (cx - 132, base - 10)), fill=(186, 200, 194))
    d.polygon(Q((cx - 78, base - 210), (cx + 78, base - 210), (cx + 104, base - 30),
                (cx - 104, base - 30)), fill=(198, 212, 206))
    # arms resting on the knees
    d.ellipse(Q((cx - 138, base - 150), (cx - 86, base - 60)), fill=(198, 212, 206))
    d.ellipse(Q((cx + 86, base - 150), (cx + 138, base - 60)), fill=(198, 212, 206))
    d.ellipse(Q((cx - 130, base - 90), (cx - 88, base - 46)), fill=(214, 168, 128))
    d.ellipse(Q((cx + 88, base - 90), (cx + 130, base - 46)), fill=(214, 168, 128))
    # head, headscarf, face
    hy = base - 300
    d.ellipse(Q((cx - 96, hy - 96), (cx + 96, hy + 96)), fill=(214, 168, 128))
    d.ellipse(Q((cx - 108, hy - 118), (cx + 108, hy + 20)), fill=(246, 246, 242))
    d.ellipse(Q((cx - 96, hy - 96), (cx + 96, hy + 30)), fill=(246, 246, 242))
    d.ellipse(Q((cx - 78, hy - 30), (cx + 78, hy + 92)), fill=(214, 168, 128))
    for sx in (-1, 1):
        d.ellipse(Q((cx + sx * 34 - 16, hy + 16), (cx + sx * 34 + 16, hy + 44)), fill=(250, 248, 244))
        d.ellipse(Q((cx + sx * 34 - 8, hy + 24), (cx + sx * 34 + 8, hy + 40)), fill=(58, 44, 36))
    d.arc(Q((cx - 30, hy + 40), (cx + 30, hy + 70)), 20, 160, fill=(140, 92, 78), width=int(5 * SC))


def letter_close():
    """The letter itself: cream paper, ruled lines of writing, a thumb on it."""
    im = Image.new("RGB", (2160, 3840), WALL_L)
    d = ImageDraw.Draw(im)
    d.rectangle(Q((0, 0), (1080, 1920)), fill=WALL_L)
    d.polygon(Q((150, 520), (930, 470), (960, 1420), (170, 1450)), fill=PAPER_D)
    d.polygon(Q((170, 540), (910, 492), (938, 1400), (190, 1430)), fill=PAPER)
    _lines(d, 220, 600, 880, 1300)
    _hassan(d, 862, 700, 118)
    # the hand holding the corner
    d.ellipse(Q((700, 1180), (900, 1380)), fill=(214, 168, 128))
    d.ellipse(Q((740, 1220), (860, 1340)), fill=(226, 182, 142))
    return im


def letter_point():
    """The letter with a hand entering from the right, index finger on the ح of
    «حَسَن» on the FIRST line (s13 'she put her finger on the first letter',
    s19 'she pointed at the first line'). The word is really there: the episode
    is about a boy learning to read, so the paper cannot be blank lines."""
    im = Image.new("RGB", (2160, 3840), WALL_L)
    d = ImageDraw.Draw(im)
    d.rectangle(Q((0, 0), (1080, 1920)), fill=WALL_L)
    d.polygon(Q((150, 520), (930, 470), (960, 1420), (170, 1450)), fill=PAPER_D)
    d.polygon(Q((170, 540), (910, 492), (938, 1400), (190, 1430)), fill=PAPER)
    _lines(d, 220, 600, 880, 1300)
    _hassan(d, 862, 700, 118)
    # sleeve in from the right edge, palm, then the index finger angled up-left
    # so its tip lands on the ح (the rightmost letter, x 760-838, baseline 700)
    d.polygon(Q((1080, 640), (1080, 1010), (1010, 970), (1000, 730)),
              fill=(198, 186, 168))
    d.ellipse(Q((880, 742), (1090, 952)), fill=(214, 168, 128))      # palm
    d.polygon(Q((922, 802), (952, 788), (866, 674), (836, 690)),
              fill=(226, 182, 142))                                   # index finger
    d.ellipse(Q((838, 654), (886, 702)), fill=(206, 158, 120))        # fingertip ON the ح
    d.ellipse(Q((900, 858), (992, 950)), fill=(226, 182, 142))        # thumb
    return im


def _paper(d, x0, y0, x1, y1, tilt=0.0):
    """A small sheet of the letter: cream paper, three ruled lines, a fold."""
    if tilt:
        d.polygon(Q((x0, y0 + tilt), (x1, y0), (x1, y1 - tilt), (x0, y1)),
                  fill=PAPER_D)
        d.polygon(Q((x0 + 6, y0 + tilt + 6), (x1 - 6, y0 + 6),
                    (x1 - 6, y1 - tilt - 6), (x0 + 6, y1 - 6)), fill=PAPER)
    else:
        d.rectangle(Q((x0, y0), (x1, y1)), fill=PAPER_D)
        d.rectangle(Q((x0 + 6, y0 + 6), (x1 - 6, y1 - 6)), fill=PAPER)
    for k in range(3):
        y = y0 + (y1 - y0) * (k + 1) / 4.0
        d.rectangle(Q((x0 + 22, y), (x1 - 22, y + 8)), fill=(96, 78, 60))
    _hassan(d, x1 - 24, y0 + (y1 - y0) * 0.27, 34, dark_ha=False)


def _fg_layer():
    return Image.new("RGBA", (2160, 3840), (0, 0, 0, 0))


def _folded(d, x0, y0, x1, y1, tilt=8.0):
    """A folded sheet: cream paper, a crease and a shadowed fold - NO writing,
    because the writing side is folded in."""
    d.polygon(Q((x0, y0 + tilt), (x1, y0), (x1, y1 - tilt), (x0, y1)), fill=PAPER_D)
    d.polygon(Q((x0 + 6, y0 + tilt + 6), (x1 - 6, y0 + 6),
                (x1 - 6, y1 - tilt - 6), (x0 + 6, y1 - 6)), fill=PAPER)
    ym = (y0 + y1) / 2.0
    d.polygon(Q((x0 + 10, ym), (x1 - 10, ym - 4), (x1 - 10, ym + 10), (x0 + 10, ym + 14)),
              fill=(214, 202, 180))
    d.rectangle(Q((x0 + 10, y1 - 14), (x1 - 10, y1 - 8)), fill=(214, 202, 180))


def _granny_hand(d, cx_hand, base):
    """Her hand, redrawn ON TOP of the paper so the paper reads as held."""
    d.ellipse(Q((cx_hand - 21, base - 90), (cx_hand + 21, base - 46)),
              fill=(214, 168, 128))


def letter_folded():
    """The folded letter in Umm Hasan's hands (s2 and s3 - the same sheet in the
    same place, so it cannot jump between the two scenes). Her two hands are
    redrawn over the paper's bottom corners: the hand must be ON TOP of the paper."""
    im = _fg_layer(); d = ImageDraw.Draw(im)
    base = GROUND + 130
    _folded(d, 470, base - 180, 650, base - 70, tilt=10)
    _granny_hand(d, 451, base)
    _granny_hand(d, 669, base)
    return im


def letter_open():
    """The opened letter in Adil's hands (s4 'he sat beside her and opened it')."""
    im = _fg_layer(); d = ImageDraw.Draw(im)
    base = GROUND + 130
    _paper(d, 282, base - 86, 472, base + 6, tilt=9)
    return im


def letter_lap():
    """The letter lying across Umm Hasan's knees (s3 'a letter came from my son')."""
    im = _fg_layer(); d = ImageDraw.Draw(im)
    base = GROUND + 130
    _paper(d, 470, base - 158, 655, base - 74, tilt=8)
    return im


def letter_out():
    """The opened letter held OUT to Adil by Umm Hasan (s18 'she held the paper out
    to him'): her left hand is redrawn over the paper's right end, the rest of the
    sheet reaches toward Adil."""
    im = _fg_layer(); d = ImageDraw.Draw(im)
    base = GROUND + 130
    _paper(d, 402, base - 150, 550, base - 70, tilt=10)
    _granny_hand(d, 531, base)
    return im


def letter_hand():
    """The NEW letter, still folded, in Adil's RIGHT hand at the door (s17).
    The paper starts at his hand and his fingers are drawn over its near edge,
    so the hand is on top of the paper."""
    im = _fg_layer(); d = ImageDraw.Draw(im)
    _folded(d, 190, GROUND - 214, 342, GROUND - 138, tilt=8)
    for k in range(3):                                   # three fingers across the paper
        y = GROUND - 206 + k * 24
        d.rounded_rectangle(Q((196, y), (256, y + 17)), radius=int(8 * SC),
                            fill=(198, 141, 98))
    d.ellipse(Q((200, GROUND - 146), (252, GROUND - 110)), fill=(198, 141, 98))
    return im


def wall_card():
    """The bare warm-cream wall both cards sit on."""
    im = Image.new("RGB", (2160, 3840), CARD_WALL)
    d = ImageDraw.Draw(im)
    d.rectangle(Q((0, 0), (1080, 240)), fill=CARD_WALL_D)
    for y in range(280, 1920, 140):
        d.rectangle(Q((0, y), (1080, y + 4)), fill=(224, 208, 180))
    d.rectangle(Q((0, 1770), (1080, 1920)), fill=CARD_WALL_D)
    return im


DECOR = dict(yard_house=yard_house, mat_close=mat_close,
             letter_close=letter_close, letter_point=letter_point,
             letter_folded=letter_folded, letter_open=letter_open,
             letter_out=letter_out, letter_hand=letter_hand,
             wall_card=wall_card)

# cameras new for this episode: every single letter A-Z is taken by an earlier
# episode (B/C/D, E/F/J, G/H, K/L/M, N/Q/R, V/W/X, S/T/U, P/Y/Z, A/I/O), so this
# episode uses two-letter names - AA wide, AB mid, AC close-up
AA = dict(z=(1.02, 1.08), pan=(0.03, -0.02), y=0.05)
AB = dict(z=(1.16, 1.26), pan=(-0.05, 0.03), y=0.11)
AC = dict(z=(1.46, 1.34), pan=(0.03, -0.03), y=0.22)

SCENES = {
    1: dict(decor="yard_house", cam=AA, actors=[_actor(ADIL, 300, seed=1.1, arm_l=34, arm_r=28)]),
    2: dict(decor="mat_close", cam=AB, actors=[], fg="letter_folded"),
    3: dict(decor="mat_close", cam=AB, actors=[], fg="letter_folded"),
    4: dict(decor="mat_close", cam=AB,
            actors=[_actor(dict(ADIL, fig=dict(ADIL["fig"], sit=0.9)), 230,
                           y=GROUND + 150, seed=1.1, arm_l=52, arm_r=46)],
            fg="letter_open"),
    5: dict(decor="letter_close", cam=AC, actors=[]),
    6: dict(decor="mat_close", cam=AC, actors=[]),
    7: dict(decor="letter_close", cam=AB, actors=[]),
    8: dict(decor="mat_close", cam=AB, actors=[]),
    9: dict(decor="mat_close", cam=AC, actors=[]),
    10: dict(decor="letter_close", cam=AC, actors=[]),
    11: dict(decor="mat_close", cam=AC, actors=[]),
    12: dict(decor="letter_close", cam=AB, actors=[]),
    13: dict(decor="letter_point", cam=AB, actors=[]),
    14: dict(decor="mat_close", cam=AC, actors=[]),
    15: dict(decor="mat_close", cam=AB, actors=[]),
    16: dict(decor="mat_close", cam=AC, actors=[]),
    17: dict(decor="yard_house", cam=AA, actors=[_actor(ADIL, 320, seed=1.1, arm_l=38, arm_r=30)], fg="letter_hand"),
    18: dict(decor="mat_close", cam=AB,
             actors=[_actor(dict(ADIL, fig=dict(ADIL["fig"], sit=0.9)), 230,
                            y=GROUND + 150, seed=1.6, arm_l=44, arm_r=40)],
             fg="letter_out"),
    19: dict(decor="letter_point", cam=AB, actors=[]),
    20: dict(decor="mat_close", cam=AC, actors=[]),
    21: dict(decor="mat_close", cam=AC, actors=[]),
    22: dict(decor="mat_close", cam=AB,
             actors=[_actor(dict(ADIL, fig=dict(ADIL["fig"], sit=0.9)), 240,
                            y=GROUND + 150, seed=1.2, arm_l=48, arm_r=42)]),
    23: dict(decor="mat_close", cam=AB,
             actors=[_actor(dict(ADIL, fig=dict(ADIL["fig"], sit=0.9)), 240,
                            y=GROUND + 150, seed=1.7, arm_l=46, arm_r=40)]),
}


def title_card():
    return wall_card()


def moral_card():
    return wall_card()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep121/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
