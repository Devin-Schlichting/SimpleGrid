"""Zeichnet rote Rahmen und Nummern in die Rohbilder und schneidet Knöpfe aus.
Aufruf: python -I markieren.py <roh-ordner> <bilder-ordner> <schrift.ttf>"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

ROH, ZIEL, SCHRIFT = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(ZIEL, exist_ok=True)
os.makedirs(os.path.join(ZIEL, "knopf"), exist_ok=True)
ROT = (220, 38, 38)
F = ImageFont.truetype(SCHRIFT, 40)

# Raster (Bildpunkte im 2560er Rohbild)
SP = {"A": (112, 292), "B": (292, 471), "C": (471, 650), "D": (650, 829), "E": (829, 1008), "F": (1008, 1188)}
ZE = {1: (472, 528), 2: (528, 584), 3: (584, 640), 4: (640, 696), 5: (696, 752), 6: (752, 808)}


def zellen(a, b):
    """Rechteck von Zelle a bis b, z. B. ("A", 2), ("A", 4)."""
    return (SP[a[0]][0], ZE[a[1]][0], SP[b[0]][1], ZE[b[1]][1])


def marke(d, box, nr, wo="lo"):
    x0, y0, x1, y1 = box
    d.rounded_rectangle((x0 - 5, y0 - 5, x1 + 5, y1 + 5), radius=10, outline=ROT, width=6)
    r = 26
    if wo == "lo":
        cx, cy = x0 - 5, y0 - 5
    elif wo == "ro":
        cx, cy = x1 + 5, y0 - 5
    elif wo == "lu":
        cx, cy = x0 - 5, y1 + 5
    else:
        cx, cy = x1 + 5, y1 + 5
    cx = max(cx, r + 2)
    cy = max(cy, r + 2)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=ROT, outline="white", width=4)
    d.text((cx, cy), str(nr), fill="white", font=F, anchor="mm")


def bild(roh, ziel, crop, marken):
    im = Image.open(os.path.join(ROH, roh)).convert("RGB")
    d = ImageDraw.Draw(im)
    for m in marken:
        marke(d, *m)
    im = im.crop(crop)
    im.save(os.path.join(ZIEL, ziel), optimize=True)


KOPIEREN = (535, 218, 703, 322)
AUSSCHNEIDEN = (722, 218, 968, 322)
EINFUEGEN = (989, 218, 1156, 322)
SUMME = (1482, 218, 1630, 322)
OBEN = (0, 110, 1720, 735)

bild("markiert.png", "kopieren.png", OBEN,
     [(zellen(("A", 2), ("A", 4)), 1, "lu"), (KOPIEREN, 2), (zellen(("F", 2), ("F", 2)), 3, "ro"), (EINFUEGEN, 4)])
bild("markiert.png", "verschieben.png", OBEN,
     [(zellen(("A", 2), ("A", 4)), 1, "lu"), (AUSSCHNEIDEN, 2), (zellen(("F", 2), ("F", 2)), 3, "ro"), (EINFUEGEN, 4)])
bild("rechnen.png", "rechnen.png", (0, 330, 1300, 700),
     [(zellen(("D", 2), ("D", 2)), 1, "ru"), (zellen(("B", 2), ("B", 2)), 2, "lu"), (zellen(("C", 2), ("C", 2)), 3, "lu"), ((862, 514, 958, 608), 4, "ro")])
bild("summe.png", "summe.png", (0, 110, 1720, 800),
     [(zellen(("C", 2), ("C", 4)), 1, "lo"), (SUMME, 2), ((850, 682, 945, 775), 3, "ro")])
bild("ziehen_vorher.png", "ziehen1.png", (0, 330, 1300, 725),
     [(zellen(("D", 2), ("D", 2)), 1, "ro"), ((815, 570, 843, 598), 2, "ru")])
bild("ziehen_nachher.png", "ziehen2.png", (0, 330, 1300, 725),
     [(zellen(("D", 2), ("D", 4)), 3, "ru")])
bild("schrift.png", "schrift.png", (0, 110, 2060, 705),
     [(zellen(("A", 1), ("D", 1)), 1, "ro"), ((310, 122, 654, 198), 2, "ru"), ((60, 220, 208, 324), 3, "lu")])
bild("zeilen.png", "zeilen.png", (0, 110, 1820, 705),
     [(zellen(("A", 3), ("A", 3)), 1, "ro"), ((1044, 122, 1416, 198), 2, "ru"), ((60, 216, 344, 320), 3, "lu")])
bild("zeilen.png", "breite.png", (0, 330, 1300, 700),
     [((280, 405, 304, 472), 1, "ro")])
bild("drucken.png", "drucken.png", (0, 110, 1720, 345),
     [((1420, 122, 1656, 198), 1, "ru"), ((60, 220, 490, 324), 2, "lu")])
bild("seitenansicht.png", "seitenansicht.png", (0, 0, 2560, 1280),
     [((62, 264, 722, 532), 1, "ro"), ((62, 628, 722, 752), 2, "ro"), ((62, 808, 722, 968), 3, "ro"), ((58, 38, 432, 118), 4, "ro")])

# Einzelne Knöpfe (zum Einbetten in den Text)
KNOEPFE = {
    "markiert.png": {
        "rueckgaengig": (56, 214, 274, 326), "wiederholen": (286, 214, 518, 326), "kopieren": (531, 214, 707, 326),
        "ausschneiden": (718, 214, 972, 326), "einfuegen": (985, 214, 1160, 326), "summe": (1478, 214, 1634, 326),
    },
    "schrift.png": {
        "fett": (56, 216, 212, 328), "groesse": (652, 216, 880, 328), "textfarbe": (896, 216, 1078, 328),
        "hintergrund": (1136, 216, 1356, 328), "euro": (1872, 216, 2028, 328),
    },
    "zeilen.png": {
        "zeile_hinzu": (56, 212, 348, 324), "zeile_weg": (360, 212, 624, 324), "spalte_hinzu": (636, 212, 948, 324),
        "spalte_weg": (960, 212, 1248, 324),
    },
    "drucken.png": {"seitenansicht": (56, 216, 494, 328)},
}
for roh, knoepfe in KNOEPFE.items():
    im = Image.open(os.path.join(ROH, roh)).convert("RGB")
    for name, box in knoepfe.items():
        im.crop(box).save(os.path.join(ZIEL, "knopf", name + ".png"), optimize=True)
print("ok")
