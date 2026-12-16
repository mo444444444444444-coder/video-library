#!/usr/bin/env python3
"""scenes_ep118.py - «الطِّيبَةُ تَمْشِي» - the blanket Adil gave away.

New plates for this episode:
  street_night() - the lane at night: Adil's house on the left with a lit
                   window and a door, the neighbour's house on the right with a
                   door and a stone STEP, a night sky with a moon and stars.
  street_dawn()  - the same lane in early morning light (the return scenes).
  adil_room()    - Adil's room at night: a wall, a window onto the dark lane,
                   a bed with a pillow and the folded blanket on it.
  wall_clean()   - the bare pale-blue wall both cards sit on (a tone that exists
                   in no earlier episode: ep111 brick, ep112 warm boards, ep113
                   cool plaster, ep114 warm sand, ep115 mint, ep116 lavender).
Foreground plates (drawn OVER the figures):
  fg_blanket_given()  - the blanket on the old man's shoulders (s06-s07)
  fg_blanket_door()   - the washed blanket folded on a tray + the little shirt
  fg_blanket_chest()  - the folded blanket hugged to Adil's chest (s23)

Rules: every base on GROUND; both cards on a bare wall; hard cuts; every
caption's named thing visible in its own frame.
"""
import math

import rig
from PIL import Image, ImageDraw
from paperart import hx

from scenes_ep24 import GROUND, BAND_Y, _actor, courtyard
from scenes_ep25 import room

ADIL = dict(kind="boy", s=1.22, fig=dict(dress=hx("#EFE8D4"), vest=hx("#7A8C5A")))
UMM = dict(kind="granny", s=1.30, fig=dict(dress=hx("#B9C6BE")))
# the old man: plain robe, a short cap, a long beard - told apart by silhouette
OLD = dict(kind="man", s=1.20, fig=dict(robe=hx("#CFC4AE"), vest=hx("#8A7A62"),
                                        head="cap", beard_len="long"))
OLD_POOR = dict(kind="man", s=1.20, fig=dict(robe=hx("#C3B69C"), vest=hx("#7A6C56"),
                                             head="cap", beard_len="long"))

SC = 2.0
# night palette
SKY = (38, 52, 82)
SKY_D = (28, 38, 62)
MOON = (240, 236, 206)
WALL_N = (96, 96, 122)       # mud-brick wall in the night
WALL_ND = (78, 78, 102)
WALL_D = (150, 118, 96)      # the same wall at dawn
WALL_DD = (128, 98, 78)
ROAD_N = (66, 70, 88)
ROAD_ND = (52, 56, 72)
ROAD_D = (168, 150, 128)
WOOD = (128, 92, 62)
WOOD_D = (100, 70, 46)
LIT = (252, 226, 158)        # warm window light
STEP = (150, 148, 146)
STEP_D = (118, 116, 116)
BLANKET = (206, 128, 110)
BLANKET_D = (176, 100, 86)
CLOAK = (126, 116, 104)
CLOAK_L = (146, 134, 120)
CLOAK_D = (108, 98, 88)
SKIN_H = (196, 150, 116)
CAP = (86, 74, 64)
CAP_D = (66, 56, 48)
THREAD = (58, 108, 172)
CARD_WALL = (198, 210, 222)
CARD_WALL_D = (176, 190, 206)


def P(*xy):
    return [(a * SC, b * SC) for a, b in xy]


def _road(d, dawn=False):
    d.rectangle(P((0, GROUND), (1080, 1920)), fill=ROAD_D if dawn else ROAD_N)
    for y in range(GROUND + 70, 1920, 120):
        d.rectangle(P((0, y), (1080, y + 6)), fill=(150, 132, 110) if dawn else ROAD_ND)
    for x, w in ((150, 60), (420, 44), (760, 70), (980, 40)):
        d.ellipse(P((x, GROUND + 40), (x + w, GROUND + 62)),
                  fill=(178, 160, 138) if dawn else (86, 90, 108))
    if dawn:
        for x, w in ((60, 340), (300, 420), (640, 380)):
            d.polygon(P((x, GROUND + 10), (x + w, GROUND + 10), (x + w + 90, GROUND + 150),
                        (x + 40, GROUND + 150)), fill=(214, 190, 162))


def _house_left(d, dawn=False):
    """Adil's house: a wall, a lit window, a wooden door."""
    w = WALL_D if dawn else WALL_N
    wd = WALL_DD if dawn else WALL_ND
    d.rectangle(P((0, GROUND - 760), (330, GROUND)), fill=w)
    d.rectangle(P((0, GROUND - 760), (330, GROUND - 748)), fill=wd)
    for y in range(GROUND - 700, GROUND, 96):
        d.rectangle(P((0, y), (330, y + 5)), fill=wd)
    # the window Adil looks through
    d.rectangle(P((96, GROUND - 600), (268, GROUND - 400)), fill=wd)
    d.rectangle(P((108, GROUND - 588), (256, GROUND - 412)),
                fill=LIT if not dawn else (250, 240, 216))
    d.rectangle(P((176, GROUND - 588), (192, GROUND - 412)), fill=wd)
    d.rectangle(P((108, GROUND - 508), (256, GROUND - 492)), fill=wd)
    # the door
    d.rectangle(P((120, GROUND - 300), (270, GROUND)), fill=WOOD_D)
    d.rectangle(P((132, GROUND - 288), (258, GROUND)), fill=WOOD)
    d.ellipse(P((222, GROUND - 160), (244, GROUND - 138)),
              fill=(214, 184, 120) if dawn else (196, 176, 130))


def _house_right(d, dawn=False):
    """The neighbour's house: a wall, a door and the stone STEP the old man sat on."""
    w = WALL_D if dawn else WALL_N
    wd = WALL_DD if dawn else WALL_ND
    d.rectangle(P((760, GROUND - 700), (1080, GROUND)), fill=w)
    d.rectangle(P((760, GROUND - 700), (1080, GROUND - 688)), fill=wd)
    for y in range(GROUND - 640, GROUND, 96):
        d.rectangle(P((760, y), (1080, y + 5)), fill=wd)
    d.rectangle(P((840, GROUND - 300), (990, GROUND - 40)), fill=WOOD_D)
    d.rectangle(P((852, GROUND - 288), (978, GROUND - 40)), fill=WOOD)
    # the stone step, its base on the ground line
    d.rectangle(P((812, GROUND - 44), (1018, GROUND)), fill=STEP_D)
    d.rectangle(P((806, GROUND - 58), (1024, GROUND - 22)), fill=STEP)


def _sky(d, dawn=False):
    if dawn:
        for y0, y1, col in ((0, 300, (206, 168, 152)), (300, 520, (226, 178, 150)),
                            (520, 660, (240, 190, 152)), (660, GROUND - 700, (250, 208, 164))):
            d.rectangle(P((0, y0), (1080, y1)), fill=col)
        d.ellipse(P((120, 430), (280, 590)), fill=(252, 232, 186))
        return
    d.rectangle(P((0, 0), (1080, GROUND - 700)), fill=SKY)
    d.rectangle(P((0, GROUND - 800), (1080, GROUND - 700)), fill=SKY_D)
    d.ellipse(P((830, 190), (940, 300)), fill=MOON)
    for (x, y, r) in ((120, 150, 5), (240, 90, 4), (400, 180, 5), (560, 120, 4),
                      (700, 60, 5), (300, 300, 4), (980, 120, 4), (60, 330, 4)):
        d.ellipse(P((x - r, y - r), (x + r, y + r)), fill=(238, 240, 250))



def _blanket(d, x, y, w, h, alpha=255):
    """THE blanket: two stacked folds with a shadow between them and a border band
    on the top fold - the same shape and colours in s04, s09, s19 and s23."""
    a = alpha
    d.rounded_rectangle(P((x - 4, y + h - 4), (x + w + 4, y + h + 10)), radius=8 * SC,
                        fill=(90, 70, 66, int(a * 0.30)))
    d.rounded_rectangle(P((x, y + h * 0.42), (x + w, y + h)), radius=11 * SC,
                        fill=BLANKET_D + (a,))
    d.line(P((x + 6, y + h * 0.62), (x + w - 6, y + h * 0.62)),
           fill=(160, 92, 80, a), width=int(4 * SC))
    d.rounded_rectangle(P((x + 6, y + h * 0.40), (x + w - 6, y + h * 0.54)), radius=7 * SC,
                        fill=(150, 86, 76, int(a * 0.55)))
    d.rounded_rectangle(P((x + 4, y), (x + w - 4, y + h * 0.56)), radius=11 * SC,
                        fill=BLANKET + (a,))
    d.rounded_rectangle(P((x + 4, y), (x + w - 4, y + h * 0.22)), radius=11 * SC,
                        fill=(214, 140, 122, a))
    d.rounded_rectangle(P((x + w * 0.10, y + h * 0.26), (x + w * 0.90, y + h * 0.50)),
                        radius=8 * SC, fill=(224, 166, 148, a))


def _old_seated(d):
    """The old man SITTING on the stoop: hips on the stone, one knee mound in front,
    shoulders against the wall, hands on the knee, a ROUNDED white beard, one open
    eye, and the BLUE THREAD on the cloak edge."""
    cx = 906
    head_r = 74
    head_y = GROUND - 420
    hip = GROUND - 132
    d.polygon(P((cx - 104, hip), (cx + 104, hip), (cx + 74, GROUND - 356),
                (cx - 74, GROUND - 356)), fill=CLOAK)
    d.polygon(P((cx - 84, hip), (cx + 84, hip), (cx + 58, GROUND - 340),
                (cx - 58, GROUND - 340)), fill=CLOAK_L)
    d.ellipse(P((cx - 118, GROUND - 200), (cx + 118, GROUND - 108)), fill=CLOAK_D)
    d.ellipse(P((cx - 100, GROUND - 192), (cx + 100, GROUND - 120)), fill=CLOAK)
    d.rectangle(P((cx - 34, GROUND - 128), (cx + 34, GROUND - 30)), fill=CLOAK_D)
    d.rounded_rectangle(P((cx - 44, GROUND - 40), (cx + 44, GROUND - 10)), radius=8 * SC,
                        fill=(96, 78, 62))
    d.line(P((cx - 100, hip - 6), (cx + 100, hip - 6)), fill=THREAD, width=int(6 * SC))
    d.line(P((cx - 80, hip - 12), (cx - 62, GROUND - 348)), fill=THREAD, width=int(5 * SC))
    d.ellipse(P((cx - 40, GROUND - 190), (cx + 6, GROUND - 148)), fill=SKIN_H)
    d.ellipse(P((cx + 2, GROUND - 190), (cx + 48, GROUND - 148)), fill=SKIN_H)
    d.ellipse(P((cx - head_r, head_y - head_r), (cx + head_r, head_y + head_r)), fill=SKIN_H)
    d.ellipse(P((cx - 46, head_y + 18), (cx + 46, head_y + 96)), fill=(242, 242, 240))
    d.rounded_rectangle(P((cx - 44, head_y + 6), (cx + 44, head_y + 62)), radius=16 * SC,
                        fill=(242, 242, 240))
    d.ellipse(P((cx - head_r + 2, head_y - head_r - 2), (cx + head_r - 2, head_y - 20)), fill=CAP)
    d.rectangle(P((cx - head_r, head_y - 26), (cx + head_r, head_y - 8)), fill=CAP_D)
    d.ellipse(P((cx - 40, head_y - 2), (cx - 12, head_y + 18)), fill=(250, 248, 244))
    d.ellipse(P((cx - 30, head_y + 2), (cx - 20, head_y + 14)), fill=(58, 44, 36))
    d.line(P((cx + 12, head_y + 8), (cx + 40, head_y + 6)), fill=(70, 54, 44), width=int(4 * SC))
    d.line(P((cx - 44, head_y - 22), (cx - 14, head_y - 26)), fill=(120, 110, 100), width=int(4 * SC))
    d.line(P((cx + 14, head_y - 26), (cx + 44, head_y - 22)), fill=(120, 110, 100), width=int(4 * SC))
    d.arc(P((cx - 18, head_y + 52), (cx + 18, head_y + 78)), 200, 340, fill=(120, 84, 70),
          width=int(4 * SC))


def street_night():
    """A NARROW cold alley: a near wall close on the left, Adil's house in the
    middle with its lit window, the neighbour's door and stone stoop on the right
    with the old man sitting on it."""
    im = Image.new("RGB", (2160, 3840), SKY)
    d = ImageDraw.Draw(im)
    _sky(d)
    _road(d)
    d.rectangle(P((300, GROUND - 560), (790, GROUND)), fill=(70, 70, 94))
    for y in range(GROUND - 500, GROUND, 92):
        d.rectangle(P((300, y), (790, y + 4)), fill=(58, 58, 80))
    d.rectangle(P((380, GROUND - 820), (700, GROUND)), fill=WALL_N)
    d.rectangle(P((380, GROUND - 820), (700, GROUND - 806)), fill=WALL_ND)
    for y in range(GROUND - 760, GROUND, 96):
        d.rectangle(P((380, y), (700, y + 5)), fill=WALL_ND)
    d.rectangle(P((470, GROUND - 660), (612, GROUND - 500)), fill=WALL_ND)
    d.rectangle(P((480, GROUND - 650), (602, GROUND - 510)), fill=LIT)
    d.rectangle(P((536, GROUND - 650), (550, GROUND - 510)), fill=WALL_ND)
    d.rectangle(P((480, GROUND - 584), (602, GROUND - 572)), fill=WALL_ND)
    d.rectangle(P((470, GROUND - 260), (620, GROUND)), fill=WOOD_D)
    d.rectangle(P((480, GROUND - 250), (610, GROUND)), fill=WOOD)
    _house_right(d)
    d.rectangle(P((0, GROUND - 1100), (240, GROUND)), fill=(48, 48, 68))
    d.rectangle(P((240, GROUND - 1100), (262, GROUND)), fill=(38, 38, 56))
    for y in range(GROUND - 1040, GROUND, 104):
        d.rectangle(P((0, y), (240, y + 6)), fill=(40, 40, 58))
    _old_seated(d)
    return im


def street_dawn():
    im = Image.new("RGB", (2160, 3840), (250, 214, 168))
    d = ImageDraw.Draw(im)
    _sky(d, dawn=True)
    _house_left(d, dawn=True)
    _house_right(d, dawn=True)
    _road(d, dawn=True)
    return im


def adil_room():
    """Adil's room at night: a wall, the window onto the dark lane, and a real bed -
    a wooden headboard, a pillow, a blanket over the mattress and THE blanket
    folded at the foot (s04 looks at it, s05 takes it)."""
    im = Image.new("RGB", (2160, 3840), (150, 140, 150))
    d = ImageDraw.Draw(im)
    d.rectangle(P((0, GROUND - 900), (1080, GROUND)), fill=(150, 140, 150))
    d.rectangle(P((0, GROUND - 900), (1080, GROUND - 886)), fill=(128, 118, 128))
    _road(d)
    d.rectangle(P((660, GROUND - 760), (960, GROUND - 470)), fill=(96, 86, 96))
    d.rectangle(P((674, GROUND - 746), (946, GROUND - 484)), fill=SKY)
    d.ellipse(P((850, GROUND - 710), (920, GROUND - 640)), fill=MOON)
    d.rectangle(P((802, GROUND - 746), (816, GROUND - 484)), fill=(96, 86, 96))
    d.rectangle(P((674, GROUND - 620), (946, GROUND - 606)), fill=(96, 86, 96))
    d.rectangle(P((96, GROUND - 420), (170, GROUND)), fill=WOOD_D)
    d.rectangle(P((104, GROUND - 410), (162, GROUND)), fill=WOOD)
    d.rectangle(P((150, GROUND - 260), (640, GROUND - 40)), fill=WOOD_D)
    d.rectangle(P((164, GROUND - 250), (626, GROUND - 52)), fill=(242, 236, 220))
    d.rounded_rectangle(P((176, GROUND - 232), (330, GROUND - 176)), radius=12 * SC,
                        fill=(252, 248, 238))
    _blanket(d, 340, GROUND - 244, 280, 78)
    _blanket(d, 500, GROUND - 300, 130, 56)
    for x in (160, 596):
        d.rectangle(P((x, GROUND - 44), (x + 24, GROUND)), fill=WOOD_D)
    return im


def fg_sheet_curl():
    """A thin sheet over Adil's drawn-up knees: he lies in the bed with no blanket,
    his knees pulled to his chest (s09)."""
    lay = Image.new("RGBA", (2160, 3840), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.polygon(P((150, GROUND - 268), (470, GROUND - 268), (486, GROUND - 40),
                (150, GROUND - 40)), fill=(206, 214, 224, 255))
    d.ellipse(P((230, GROUND - 336), (450, GROUND - 186)), fill=(214, 222, 232, 255))
    d.polygon(P((150, GROUND - 268), (470, GROUND - 268), (466, GROUND - 240),
                (150, GROUND - 240)), fill=(186, 196, 208, 255))
    d.line(P((168, GROUND - 120), (480, GROUND - 120)), fill=(180, 190, 202, 255), width=5)
    return lay


def fg_blanket_given():
    """The blanket laid over the seated old man's knees (s06-s07)."""
    lay = Image.new("RGBA", (2160, 3840), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    # over the seated old man's knees (his centre is x=906, knees at GROUND-214)
    _blanket(d, 790, GROUND - 250, 240, 118)
    return lay


def fg_blanket_door():
    """The tray at the door with THE washed blanket folded on it and the little
    shirt the old man sewed, its blue thread showing (s19-s21)."""
    lay = Image.new("RGBA", (2160, 3840), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.rectangle(P((300, GROUND - 30), (720, GROUND - 6)), fill=(198, 170, 122))
    d.rectangle(P((300, GROUND - 12), (720, GROUND)), fill=(170, 142, 98))
    _blanket(d, 330, GROUND - 132, 300, 96)
    d.polygon(P((680, GROUND - 34), (790, GROUND - 34), (790, GROUND - 104), (680, GROUND - 104)),
              fill=(240, 236, 226, 255))
    d.polygon(P((680, GROUND - 100), (664, GROUND - 80), (680, GROUND - 66)),
              fill=(240, 236, 226, 255))
    d.polygon(P((790, GROUND - 100), (806, GROUND - 80), (790, GROUND - 66)),
              fill=(240, 236, 226, 255))
    d.line(P((684, GROUND - 54), (786, GROUND - 54)), fill=THREAD + (255,), width=int(4 * SC))
    return lay


def fg_blanket_chest():
    """THE folded blanket hugged to Adil's chest (s23)."""
    lay = Image.new("RGBA", (2160, 3840), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    _blanket(d, 430, 1150, 280, 110)
    return lay


def fg_step_front():
    """The front face of the stone step, drawn OVER the figures so the old man's
    shins disappear behind it and he reads as sitting on the step."""
    lay = Image.new("RGBA", (2160, 3840), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.rectangle(P((806, GROUND - 62), (1024, GROUND)), fill=STEP_D + (255,))
    d.rectangle(P((806, GROUND - 62), (1024, GROUND - 40)), fill=STEP + (255,))
    d.rectangle(P((812, GROUND - 40), (1018, GROUND - 30)), fill=(136, 134, 132, 255))
    return lay


def wall_clean():
    """The bare pale-blue wall for both cards: nothing behind, nothing under."""
    im = Image.new("RGB", (2160, 3840), CARD_WALL)
    d = ImageDraw.Draw(im)
    d.rectangle(P((0, GROUND - 780), (1080, GROUND)), fill=CARD_WALL)
    d.rectangle(P((0, GROUND), (1080, 1920)), fill=CARD_WALL_D)
    d.rectangle(P((0, GROUND - 18), (1080, GROUND + 8)), fill=(156, 172, 190))
    d.rectangle(P((0, GROUND - 560), (1080, GROUND - 552)), fill=(178, 192, 208))
    return im


def home_room():
    return room()


DECOR = dict(street_night=street_night, street_dawn=street_dawn,
             adil_room=adil_room, wall_clean=wall_clean, home_room=home_room,
             fg_blanket_given=fg_blanket_given, fg_blanket_door=fg_blanket_door,
             fg_blanket_chest=fg_blanket_chest, fg_step_front=fg_step_front,
             fg_sheet_curl=fg_sheet_curl)

# cameras new for this episode (used so far: G/H, K/L/M, N/Q/R, B/C/D, E/F/J,
# A/I/O, V/W/X) - S wide, T mid, U close-up
S = dict(z=(1.02, 1.08), pan=(0.03, -0.02), y=0.05)
T = dict(z=(1.16, 1.26), pan=(-0.05, 0.03), y=0.11)
U = dict(z=(1.42, 1.30), pan=(0.04, -0.04), y=0.20)


def _night_actor(base, x, y=GROUND, **kw):
    return _actor(base, x, y=y, **kw)


SCENES = {
    1: dict(decor="street_night", cam=S, actors=[]),
    2: dict(decor="adil_room", cam=T, actors=[_actor(dict(ADIL, expr="happy"), 760, seed=1.1, arm_l=52, arm_r=40)]),
    3: dict(decor="street_night", cam=U, actors=[]),
    4: dict(decor="adil_room", cam=S, actors=[_actor(dict(ADIL, expr="happy"), 330, seed=1.2, arm_l=48, arm_r=38)]),
    5: dict(decor="street_night", cam=T, fg="fg_blanket_chest",
            actors=[_actor(dict(ADIL, expr="happy"), 430, seed=1.7, arm_l=64, arm_r=56)]),
    6: dict(decor="street_night", cam=U, fg="fg_blanket_given",
            actors=[_actor(dict(ADIL, expr="happy"), 560, seed=1.1, arm_l=70, arm_r=52)]),
    7: dict(decor="street_night", cam=T, actors=[]),
    8: dict(decor="street_night", cam=S, actors=[_actor(dict(ADIL, expr="happy"), 430, seed=1.2, arm_l=44, arm_r=34)]),
    9: dict(decor="adil_room", cam=T, fg="fg_sheet_curl",
            actors=[_actor(dict(ADIL, expr="happy", fig=dict(ADIL["fig"], sit=0.95)), 380,
                           y=GROUND - 240, seed=1.1, arm_l=112, arm_r=108)]),
    10: dict(decor="adil_room", cam=U, actors=[_actor(dict(UMM, expr="happy"), 760, seed=1.6, arm_l=52, arm_r=40)]),
    11: dict(decor="adil_room", cam=S, actors=[_actor(dict(ADIL, expr="happy", fig=dict(ADIL["fig"], sit=0.85)),
                                                      330, y=GROUND - 150, seed=1.2,
                                                      arm_l=46, arm_r=44)]),
    12: dict(decor="adil_room", cam=T, actors=[_actor(dict(UMM, expr="happy"), 620, seed=1.7, arm_l=58, arm_r=46)]),
    13: dict(decor="adil_room", cam=S, actors=[_actor(dict(ADIL, expr="happy"), 700, seed=1.1, arm_l=50, arm_r=40)]),
    14: dict(decor="street_dawn", cam=T, actors=[]),
    15: dict(decor="adil_room", cam=U, actors=[_actor(dict(ADIL, expr="happy"), 720, seed=1.2, arm_l=48, arm_r=38)]),
    16: dict(decor="adil_room", cam=T, actors=[_actor(dict(ADIL, expr="happy"), 430, seed=1.6, arm_l=54, arm_r=44)]),
    17: dict(decor="adil_room", cam=S, actors=[_actor(dict(UMM, expr="happy"), 700, seed=1.1, arm_l=52, arm_r=42)]),
    18: dict(decor="adil_room", cam=U, actors=[_actor(dict(ADIL, expr="sad"), 470,
                                                      seed=1.7, arm_l=40, arm_r=36)]),
    19: dict(decor="street_dawn", cam=T, fg="fg_blanket_door",
             actors=[_actor(dict(ADIL, expr="happy"), 300, seed=1.2, arm_l=44, arm_r=36)]),
    20: dict(decor="street_dawn", cam=U, fg="fg_blanket_door", actors=[]),
    21: dict(decor="street_dawn", cam=T, fg="fg_blanket_door", actors=[]),
    22: dict(decor="street_dawn", cam=U, actors=[_actor(dict(ADIL, expr="happy"), 420, seed=1.6, arm_l=60, arm_r=50)]),
    23: dict(decor="street_dawn", cam=S, fg="fg_blanket_chest",
             actors=[_actor(dict(ADIL, expr="happy"), 430, seed=1.1, arm_l=64, arm_r=56)]),
    24: dict(decor="street_dawn", cam=T, actors=[_actor(dict(OLD_POOR, expr="happy"), 780, seed=1.7, arm_l=26, arm_r=30)]),
    25: dict(decor="street_dawn", cam=S, actors=[_actor(dict(OLD_POOR, expr="happy"), 820, seed=1.2, arm_l=64, arm_r=30)]),
    26: dict(decor="street_dawn", cam=U, actors=[_actor(dict(ADIL, expr="happy"), 380, seed=1.6, arm_l=52, arm_r=64)]),
    27: dict(decor="street_dawn", cam=S, actors=[_actor(dict(ADIL, expr="happy"), 430, seed=1.1, arm_l=46, arm_r=38)]),
}


def title_card():
    return wall_clean()


def moral_card():
    return wall_clean()


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("../episodes/ep118/images")
    out.mkdir(parents=True, exist_ok=True)
    for name in DECOR:
        DECOR[name]().save(out / (name + ".png"))
        print("drew", name)
    title_card().convert("RGB").save(out / "title.png")
    moral_card().convert("RGB").save(out / "moral.png")
    print("drew title/moral")
