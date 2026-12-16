#!/usr/bin/env python3
"""scenes_ep119.py - «أَشرَحُ الدَّرسَ لِصَديقي» - Adil teaches Salim, and learns it twice.

New plates for this episode (none of them exists in an earlier episode):
  classroom()        - the village schoolroom at afternoon: the big blackboard on
                       the back wall, a shelf of slates, two rows of low wooden
                       benches, one tall window with the afternoon sun coming in.
  classroom_board()  - closer on the board: the chalk tray, a rag, the bench edge.
  classroom_window() - the window itself, light falling across an empty bench.
  school_path()      - outside after school: the school wall and its door on the
                       left, the dirt lane, a palm, a warm sky.
  home_evening()     - Adil's room at dusk: a wall, a window with the last light,
                       a low table with the open book, a mat on the floor.
  wall_olive()       - the bare sage-olive wall both cards sit on (a tone used by
                       no earlier episode: ep111 brick, ep112 boards, ep113 plaster,
                       ep114 sand, ep115 mint, ep116 lavender, ep118 pale blue).
Foreground plates (drawn OVER the figures):
  fg_chalk_quarter() - a chalk circle cut into four with one quarter filled (s05)
  fg_chalk_split()   - two chalk circles, each cut in half, halves shaded (s15-s16)
  fg_book_open()     - Adil's open book held in front of him (s10-s12)

Rules: every base on GROUND; both cards on a bare wall; hard cuts only; every
caption's named thing visible in its own frame.
"""
import rig
from PIL import Image, ImageDraw
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor

ADIL = dict(kind="boy", s=1.45, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
SALIM = dict(kind="boy", s=1.45, fig=dict(dress=hx("#E8E2D0"), vest=hx("#96624C")))
TEACH = dict(kind="man", s=1.52, fig=dict(robe=hx("#E4DCC8"), vest=hx("#6E7C88"),
                                          head="turban", beard_len="short"))

SC = 2.0
# afternoon schoolroom palette
WALL_C = (216, 200, 170)
WALL_CD = (190, 172, 142)
WALL_CLL = (230, 216, 188)
FLOOR_C = (178, 152, 118)
FLOOR_CD = (152, 126, 94)
BOARD = (46, 60, 52)
BOARD_L = (58, 74, 64)
BOARD_FR = (142, 108, 72)
BOARD_FRD = (112, 82, 52)
BENCH = (158, 118, 78)
BENCH_D = (126, 90, 58)
BENCH_L = (178, 138, 96)
CHALK = (240, 240, 232)
WIN_L = (252, 238, 198)
WIN_FR = (150, 116, 80)
SLATE = (74, 78, 82)
SKY_A = (238, 216, 172)
SKY_A2 = (250, 232, 190)
DIRT = (196, 168, 128)
DIRT_D = (170, 142, 104)
LEAF = (86, 118, 72)
LEAF_D = (66, 96, 58)
TRUNK = (128, 96, 66)
SUN_DUSK = (250, 206, 150)
ROOM_D = (196, 176, 148)
ROOM_DD = (168, 148, 122)
CARD_WALL = (200, 212, 190)
CARD_WALL_D = (176, 190, 164)


def P(*xy):
    return [(a * SC, b * SC) for a, b in xy]


def _floor(d):
    d.rectangle(P((0, GROUND), (1080, 1920)), fill=FLOOR_C)
    for y in range(GROUND + 40, 1920, 88):
        d.rectangle(P((0, y), (1080, y + 5)), fill=FLOOR_CD)


def _window(d, x0, x1, y0, y1, beams=True):
    """A tall schoolroom window: wooden frame, four panes, warm afternoon light."""
    d.rectangle(P((x0 - 10, y0 - 10), (x1 + 10, y1 + 10)), fill=WIN_FR)
    d.rectangle(P((x0, y0), (x1, y1)), fill=WIN_L)
    mx = (x0 + x1) / 2
    my = (y0 + y1) / 2
    d.rectangle(P((mx - 5, y0), (mx + 5, y1)), fill=WIN_FR)
    d.rectangle(P((x0, my - 5), (x1, my + 5)), fill=WIN_FR)
    if beams:
        for k in range(3):
            x = x0 + 30 + k * 60
            d.polygon(P((x, y1), (x + 70, y1), (x + 250, GROUND + 120), (x + 150, GROUND + 120)),
                      fill=(250, 234, 190))


def _board(d, x0, x1, y0, y1):
    """The blackboard: a wooden frame, a dark green-black surface, chalk dust."""
    d.rectangle(P((x0 - 16, y0 - 16), (x1 + 16, y1 + 16)), fill=BOARD_FRD)
    d.rectangle(P((x0 - 8, y0 - 8), (x1 + 8, y1 + 8)), fill=BOARD_FR)
    d.rectangle(P((x0, y0), (x1, y1)), fill=BOARD)
    for y in range(int(y0) + 30, int(y1) - 20, 70):
        d.rectangle(P((x0 + 20, y), (x1 - 20, y + 3)), fill=BOARD_L)
    d.rectangle(P((x0 - 8, y1 + 8), (x1 + 8, y1 + 30)), fill=BOARD_FR)
    d.rectangle(P((x0 + 40, y1 + 6), (x0 + 150, y1 + 22)), fill=CHALK)
    d.rectangle(P((x0 + 180, y1 + 8), (x0 + 236, y1 + 20)), fill=(198, 190, 176))


def _bench(d, x0, x1, y):
    """A low schoolroom bench: a seat slab, two legs, a rail."""
    d.rectangle(P((x0, y), (x1, y + 22)), fill=BENCH_L)
    d.rectangle(P((x0, y + 22), (x1, y + 44)), fill=BENCH)
    d.rectangle(P((x0 + 18, y + 44), (x0 + 40, y + 150)), fill=BENCH_D)
    d.rectangle(P((x1 - 40, y + 44), (x1 - 18, y + 150)), fill=BENCH_D)
    d.rectangle(P((x0 + 18, y + 108), (x1 - 18, y + 126)), fill=BENCH_D)


def _shelf(d, x0, x1, y0, y1):
    """A shelf of slates with a clay inkwell, standing on the floor by the wall."""
    d.rectangle(P((x0, y0), (x1, y1)), fill=BENCH)
    d.rectangle(P((x0, y0), (x1, y0 + 18)), fill=BENCH_L)
    d.rectangle(P((x0, y0 + 210), (x1, y0 + 228)), fill=BENCH_L)
    d.rectangle(P((x0 + 8, y1 - 26), (x1 - 8, y1)), fill=BENCH_D)
    for x in range(int(x0) + 14, int(x1) - 40, 46):
        d.rectangle(P((x, y0 + 26), (x + 34, y0 + 104)), fill=SLATE)
        d.rectangle(P((x + 5, y0 + 33), (x + 29, y0 + 96)), fill=(98, 102, 106))
    for x in range(int(x0) + 14, int(x1) - 40, 46):
        d.rectangle(P((x, y0 + 236), (x + 34, y0 + 300)), fill=(152, 118, 96))
    d.ellipse(P((x0 + 40, y0 + 160), (x0 + 92, y0 + 208)), fill=(88, 92, 100))


def classroom():
    """The village schoolroom in the afternoon: board on the back wall, the
    shelf of slates on the left, the tall window on the right with the sun
    coming in, two rows of low benches on the plank floor."""
    im = Image.new("RGB", (2160, 3840), WALL_C)
    d = ImageDraw.Draw(im)
    # wall only down to the skirting; the floor takes the lower third
    d.rectangle(P((0, 0), (1080, GROUND - 120)), fill=WALL_C)
    d.rectangle(P((0, GROUND - 200), (1080, GROUND - 120)), fill=WALL_CLL)
    d.rectangle(P((0, GROUND - 120), (1080, GROUND - 96)), fill=WALL_CD)
    _floor(d)
    _board(d, 200, 690, 300, 820)
    _shelf(d, 40, 190, 780, 1180)
    _window(d, 780, 1040, 180, 760)
    # the window sill
    d.rectangle(P((762, 760), (1058, 792)), fill=WIN_FR)
    _bench(d, 90, 470, GROUND + 180)
    _bench(d, 610, 990, GROUND + 180)
    _bench(d, 330, 750, GROUND + 360)
    return im


def classroom_board():
    """Closer on the board: the chalk tray, the rag, the edge of a bench."""
    im = Image.new("RGB", (2160, 3840), WALL_C)
    d = ImageDraw.Draw(im)
    d.rectangle(P((0, 0), (1080, GROUND - 120)), fill=WALL_C)
    d.rectangle(P((0, GROUND - 160), (1080, GROUND - 120)), fill=WALL_CD)
    _floor(d)
    _board(d, 90, 990, 380, 1080)
    _bench(d, 40, 380, GROUND + 250)
    return im


def classroom_window():
    """The tall window and the light it throws across an empty bench."""
    im = Image.new("RGB", (2160, 3840), WALL_C)
    d = ImageDraw.Draw(im)
    d.rectangle(P((0, 0), (1080, GROUND - 200)), fill=WALL_CLL)
    d.rectangle(P((0, GROUND - 240), (1080, GROUND - 200)), fill=WALL_CD)
    _floor(d)
    _window(d, 300, 780, 180, 820)
    d.rectangle(P((150, 900), (930, 906)), fill=WALL_CD)
    _bench(d, 140, 520, GROUND + 240)
    _bench(d, 620, 1000, GROUND + 240)
    return im


def school_path():
    """Outside after school: the school wall with its door and two windows on the
    left, the dirt lane running to the right, a palm, the sky going warm."""
    im = Image.new("RGB", (2160, 3840), SKY_A)
    d = ImageDraw.Draw(im)
    for y0, y1, col in ((0, 380, SKY_A2), (380, 700, SKY_A), (700, 1080, (244, 222, 178))):
        d.rectangle(P((0, y0), (1080, y1)), fill=col)
    d.ellipse(P((740, 250), (960, 470)), fill=(252, 236, 190))
    d.ellipse(P((770, 280), (930, 440)), fill=(254, 244, 210))
    # the school wall: mud brick with courses, two windows, a wooden door
    d.rectangle(P((0, 620), (430, GROUND)), fill=(210, 192, 160))
    d.rectangle(P((0, 620), (430, 646)), fill=(182, 162, 130))
    for y in range(700, GROUND, 92):
        d.rectangle(P((0, y), (430, y + 5)), fill=(182, 162, 130))
    for wx in (40, 300):
        d.rectangle(P((wx, 760), (wx + 120, 960)), fill=(150, 118, 80))
        d.rectangle(P((wx + 10, 770), (wx + 110, 950)), fill=(236, 214, 172))
        d.rectangle(P((wx + 60, 770), (wx + 70, 950)), fill=(150, 118, 80))
    d.rectangle(P((120, GROUND - 330), (300, GROUND)), fill=BENCH_D)
    d.rectangle(P((134, GROUND - 316), (286, GROUND)), fill=BENCH)
    d.rectangle(P((150, GROUND - 300), (170, GROUND)), fill=BENCH_D)
    d.rectangle(P((250, GROUND - 300), (270, GROUND)), fill=BENCH_D)
    # the lane
    d.rectangle(P((0, GROUND), (1080, 1920)), fill=DIRT)
    for y in range(GROUND + 60, 1920, 110):
        d.rectangle(P((0, y), (1080, y + 6)), fill=DIRT_D)
    for x, w in ((480, 70), (760, 90), (980, 60)):
        d.ellipse(P((x, GROUND + 120), (x + w, GROUND + 150)), fill=(178, 152, 116))
    # a palm on the right: trunk with rings, six fronds
    d.rectangle(P((880, GROUND - 700), (940, GROUND)), fill=TRUNK)
    for y in range(GROUND - 680, GROUND, 70):
        d.rectangle(P((880, y), (940, y + 6)), fill=(108, 80, 54))
    for a, b, c, e in ((790, 300, 980, 400), (870, 250, 1050, 390), (700, 380, 900, 470),
                       (860, 380, 1060, 470), (740, 250, 900, 330), (950, 320, 1070, 430)):
        d.ellipse(P((a, b), (c, e)), fill=LEAF)
    d.ellipse(P((850, 250), (990, 350)), fill=LEAF_D)
    return im


def home_evening():
    """Adil's room at dusk: a wall, a window with the last light, a low table with
    the open book on it, a mat and a cushion on the floor."""
    im = Image.new("RGB", (2160, 3840), ROOM_D)
    d = ImageDraw.Draw(im)
    d.rectangle(P((0, 0), (1080, GROUND - 120)), fill=ROOM_D)
    d.rectangle(P((0, GROUND - 200), (1080, GROUND - 120)), fill=(206, 188, 160))
    d.rectangle(P((0, GROUND - 120), (1080, GROUND - 96)), fill=ROOM_DD)
    _floor(d)
    # the window with the last light
    d.rectangle(P((680, 200), (1010, 700)), fill=WIN_FR)
    d.rectangle(P((696, 216), (994, 684)), fill=SUN_DUSK)
    d.rectangle(P((838, 216), (852, 684)), fill=WIN_FR)
    d.rectangle(P((696, 440), (994, 454)), fill=WIN_FR)
    d.polygon(P((696, 684), (994, 684), (1010, GROUND + 40), (420, GROUND + 40)),
              fill=(246, 214, 172))
    # the low table with the open book
    d.rectangle(P((240, GROUND + 120), (760, GROUND + 158)), fill=BENCH_L)
    d.rectangle(P((240, GROUND + 158), (760, GROUND + 196)), fill=BENCH)
    d.rectangle(P((272, GROUND + 196), (302, GROUND + 380)), fill=BENCH_D)
    d.rectangle(P((700, GROUND + 196), (730, GROUND + 380)), fill=BENCH_D)
    d.polygon(P((330, GROUND + 120), (500, GROUND + 120), (516, GROUND + 44),
                (344, GROUND + 44)), fill=(248, 244, 232))
    d.polygon(P((500, GROUND + 120), (680, GROUND + 120), (666, GROUND + 44),
                (516, GROUND + 44)), fill=(238, 234, 222))
    d.line(P((500, GROUND + 44), (500, GROUND + 120)), fill=(206, 198, 182), width=int(5 * SC))
    for k in range(4):
        y = GROUND + 58 + k * 16
        d.line(P((356, y), (486, y)), fill=(178, 170, 154), width=int(3 * SC))
        d.line(P((514, y), (654, y)), fill=(178, 170, 154), width=int(3 * SC))
    # the mat and a cushion
    d.rounded_rectangle(P((60, GROUND + 330), (420, GROUND + 420)), radius=14 * SC,
                        fill=(178, 122, 96))
    d.rounded_rectangle(P((110, GROUND + 300), (300, GROUND + 356)), radius=18 * SC,
                        fill=(198, 148, 116))
    return im


def wall_olive():
    """The bare sage-olive wall both cards sit on."""
    im = Image.new("RGB", (2160, 3840), CARD_WALL)
    d = ImageDraw.Draw(im)
    d.rectangle(P((0, 0), (1080, 260)), fill=CARD_WALL_D)
    for y in range(300, 1920, 140):
        d.rectangle(P((0, y), (1080, y + 4)), fill=(190, 202, 180))
    d.rectangle(P((0, 1760), (1080, 1920)), fill=CARD_WALL_D)
    return im


def _chalk_circle(d, cx, cy, r, cuts=1, fill_last=False):
    """A chalk circle drawn on the board, optionally cut into halves or quarters."""
    w = int(6 * SC)
    d.ellipse(P((cx - r, cy - r), (cx + r, cy + r)), outline=CHALK, width=w)
    if cuts >= 1:
        d.line(P((cx, cy - r), (cx, cy + r)), fill=CHALK, width=w)
    if cuts >= 2:
        d.line(P((cx - r, cy), (cx + r, cy)), fill=CHALK, width=w)
    if fill_last:
        d.pieslice(P((cx - r, cy - r), (cx + r, cy + r)), 270, 360, fill=(226, 226, 214))


def fg_chalk_quarter():
    """One circle cut into four with a single quarter chalked in - the board at s05."""
    im = Image.new("RGBA", (2160, 3840), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    _chalk_circle(d, 540, 730, 170, cuts=2, fill_last=True)
    return im


def fg_chalk_split():
    """Two circles, each cut in half with one half chalked in - the board at s15-s16."""
    im = Image.new("RGBA", (2160, 3840), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    _chalk_circle(d, 390, 730, 150, cuts=1)
    d.pieslice(P((240, 580), (540, 880)), 90, 270, fill=(226, 226, 214))
    _chalk_circle(d, 720, 730, 150, cuts=1)
    d.pieslice(P((570, 580), (870, 880)), 90, 270, fill=(226, 226, 214))
    return im


def fg_book_open():
    """Adil's open book held in front of him: two cream pages, a stitched spine."""
    im = Image.new("RGBA", (2160, 3840), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.polygon(P((300, GROUND - 300), (540, GROUND - 340), (540, GROUND - 120),
                (300, GROUND - 160)), fill=(248, 244, 232, 255))
    d.polygon(P((540, GROUND - 340), (780, GROUND - 300), (780, GROUND - 160),
                (540, GROUND - 120)), fill=(238, 234, 222, 255))
    d.line(P((540, GROUND - 340), (540, GROUND - 120)), fill=(206, 198, 182, 255),
           width=int(6 * SC))
    for k in range(4):
        y = GROUND - 290 + k * 34
        d.line(P((340, y), (520, y - 12)), fill=(176, 168, 152, 255), width=int(3 * SC))
        d.line(P((560, y - 12), (740, y)), fill=(176, 168, 152, 255), width=int(3 * SC))
    return im


DECOR = dict(classroom=classroom, classroom_board=classroom_board,
             classroom_window=classroom_window, school_path=school_path,
             home_evening=home_evening, wall_olive=wall_olive,
             fg_chalk_quarter=fg_chalk_quarter, fg_chalk_split=fg_chalk_split,
             fg_book_open=fg_book_open)

# cameras new for this episode (used so far: B/C/D, E/F/J, G/H, K/L/M, N/Q/R,
# V/W/X and A/I/O) - S wide, T mid, U close-up
S = dict(z=(1.02, 1.08), pan=(0.03, -0.02), y=0.05)
T = dict(z=(1.16, 1.26), pan=(-0.05, 0.03), y=0.11)
U = dict(z=(1.42, 1.30), pan=(0.04, -0.04), y=0.20)

SCENES = {
    1: dict(decor="classroom", cam=S, actors=[_actor(dict(ADIL, s=1.30, expr="happy"), 300, seed=1.1, arm_l=40, arm_r=30),
                                              _actor(dict(SALIM, s=1.30, expr="happy"), 800, seed=1.6, arm_l=30, arm_r=26)]),
    2: dict(decor="classroom", cam=T, actors=[_actor(dict(SALIM, expr="worried"), 620, seed=1.2,
                                                     arm_l=26, arm_r=30)]),
    3: dict(decor="classroom", cam=U, actors=[_actor(dict(SALIM, expr="happy"), 520, seed=1.7, arm_l=54, arm_r=44)]),
    4: dict(decor="classroom_board", cam=T, actors=[_actor(dict(ADIL, expr="happy"), 300, seed=1.1, arm_l=96, arm_r=30)]),
    5: dict(decor="classroom_board", cam=U, fg="fg_chalk_quarter",
            actors=[_actor(dict(ADIL, expr="happy"), 860, seed=1.6, arm_l=88, arm_r=34)]),
    6: dict(decor="classroom_board", cam=T, actors=[_actor(dict(ADIL, expr="happy"), 320, seed=1.2, arm_l=70, arm_r=40)]),
    7: dict(decor="classroom_board", cam=U, actors=[_actor(dict(ADIL, expr="worried"), 420, seed=1.7,
                                                           arm_l=34, arm_r=30)]),
    8: dict(decor="classroom", cam=T, actors=[_actor(dict(ADIL, expr="worried", s=1.22), 270, seed=1.1,
                                                     arm_l=4, arm_r=4),
                                              _actor(dict(SALIM, s=1.22, expr="happy"), 840, seed=1.6, arm_l=4, arm_r=4)]),
    9: dict(decor="classroom_window", cam=S, actors=[_actor(dict(ADIL, expr="happy"), 460, seed=1.2, arm_l=30, arm_r=26)]),
    10: dict(decor="classroom", cam=T, fg="fg_book_open",
             actors=[_actor(dict(ADIL, expr="happy", fig=dict(ADIL["fig"], sit=0.9)), 520, y=GROUND + 150,
                            seed=1.7, arm_l=62, arm_r=58)]),
    11: dict(decor="classroom", cam=U, fg="fg_book_open",
             actors=[_actor(dict(ADIL, expr="happy", fig=dict(ADIL["fig"], sit=0.9)), 520, y=GROUND + 150,
                            seed=1.1, arm_l=64, arm_r=60)]),
    12: dict(decor="home_evening", cam=T, actors=[_actor(dict(ADIL, expr="happy"), 480, seed=1.6, arm_l=40, arm_r=34)]),
    13: dict(decor="home_evening", cam=U, actors=[_actor(dict(ADIL, expr="happy"), 520, seed=1.2, arm_l=34, arm_r=30)]),
    14: dict(decor="home_evening", cam=S, actors=[_actor(dict(ADIL, expr="happy"), 420, seed=1.7,
                                                         arm_l=58, arm_r=50)]),
    15: dict(decor="classroom_board", cam=T, fg="fg_chalk_split",
             actors=[_actor(dict(ADIL, expr="happy"), 300, seed=1.1, arm_l=92, arm_r=30)]),
    16: dict(decor="classroom_board", cam=U, fg="fg_chalk_split",
             actors=[_actor(dict(ADIL, s=1.30, expr="happy"), 860, seed=1.6, arm_l=80, arm_r=30),
                     _actor(dict(SALIM, expr="happy", s=1.30, shadow_alpha=0.85), 150, seed=1.2, arm_l=26, arm_r=24)]),
    17: dict(decor="classroom", cam=T, actors=[_actor(dict(SALIM, expr="happy"), 520, seed=1.7,
                                                      arm_l=40, arm_r=36)]),
    18: dict(decor="classroom", cam=S, actors=[_actor(dict(TEACH, s=1.40, expr="happy"), 660, seed=1.1, arm_l=40, arm_r=34),
                                               _actor(dict(ADIL, s=1.30, expr="happy"), 180, seed=1.6, arm_l=22, arm_r=20)]),
    19: dict(decor="classroom", cam=U, actors=[_actor(dict(ADIL, expr="happy", fig=dict(ADIL["fig"], arm_raise=148)), 520, seed=1.2, arm_l=20, arm_r=28)]),
    20: dict(decor="classroom", cam=T, actors=[_actor(dict(TEACH, expr="happy"), 560, seed=1.7, arm_l=56, arm_r=44)]),
    21: dict(decor="classroom", cam=U, actors=[_actor(dict(TEACH, expr="happy"), 520, seed=1.1, arm_l=60, arm_r=40)]),
    22: dict(decor="classroom", cam=T, actors=[_actor(dict(ADIL, expr="happy"), 500, seed=1.6, arm_l=48, arm_r=38)]),
    23: dict(decor="classroom", cam=U, actors=[_actor(dict(TEACH, expr="happy"), 500, seed=1.2,
                                                      arm_l=52, arm_r=42)]),
    24: dict(decor="school_path", cam=S, actors=[_actor(dict(ADIL, s=1.30, expr="happy"), 300, seed=1.7, arm_l=32, arm_r=28),
                                                 _actor(dict(SALIM, s=1.30, expr="happy"), 780, seed=1.1, arm_l=30, arm_r=26)]),
    25: dict(decor="school_path", cam=T, actors=[_actor(dict(SALIM, expr="happy"), 480, seed=1.6,
                                                        arm_l=52, arm_r=44)]),
    26: dict(decor="home_evening", cam=S, actors=[_actor(dict(ADIL, expr="happy"), 440, seed=1.2, arm_l=44, arm_r=36)]),
    27: dict(decor="school_path", cam=S, actors=[_actor(dict(ADIL, expr="happy"), 420, seed=1.7, arm_l=46, arm_r=38)]),
}


def title_card():
    return wall_olive()


def moral_card():
    return wall_olive()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep119/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
