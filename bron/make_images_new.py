"""Nieuwe foto's (dec 2026, kracht & coaching) naar webformaten (WebP, 4:5 staand).

Voegt alleen nieuwe afbeeldingen toe aan static/img/ en meta.json.
De bestaande foto's (make_images.py) worden niet aangeraakt.
Gebruik: python3 make_images_new.py /pad/naar/uploads/
"""
from PIL import Image, ImageOps
import json, os, sys

UP = sys.argv[1] if len(sys.argv) > 1 else '/mnt/user-data/uploads/'
OUT = os.path.join(os.path.dirname(__file__), 'static/img/')
RATIO = 4 / 5
WIDTHS = [900, 600]

# korte naam: (bronbestand-prefix, top als fractie bij staande foto; of ('x', links) bij liggende foto)
JOBS = {
    # Homepage: kracht & coaching
    'n-carry':      ('3cd21af2', 0.1667),  # IMG_9963 farmer's carry, uitleg
    'n-ohpress':    ('1d3b5cea', 0.12),    # IMG_9810 overhead press, hands-on
    'n-lunge':      ('36a6c316', 0.1667),  # IMG_0265 lunge met Bulgarian bag
    'n-cable':      ('85e4421c', 0.10),    # IMG_9825 kabel bijstellen
    'n-lungecue':   ('ba97a011', 0.1667),  # IMG_0280 lunge, coaching op ooghoogte
    # Personal training-pagina
    'n-spot':       ('7ee8fdf1', 0.08),    # IMG_9737 spotten dumbbell press
    'n-cablesmile': ('1f547ff3', 0.12),    # IMG_9821 kabel, lach
    'n-cue':        ('920f6658', 0.08),    # IMG_9733 cue bij dumbbell press
    'n-spotwide':   ('730ac92f', ('x', 0.24)), # IMG_9748 spotten, liggend bijgesneden
    'n-stretch':    ('6a3958cb', 0.12),    # IMG_0312 stretch-rek
    # Muay Thai-pagina
    'n-guard':      ('ce4b8014', 0.05),    # IMG_01792 guard omhoog
    'n-back':       ('536b98cc', 0.15),    # IMG_9922 rugprint met kettlebells
    'n-product':    ('5155a512', 0.12),    # IMG_9846 bidon productfoto
    # Performance Scan-pagina
    'n-observe':    ('ab5dbaa2', 0.08),    # IMG_02442 observeren lat pulldown
    'n-reps':       ('19832e3d', 0.1667),  # IMG_9896 herhalingen tellen (gymbord weggesneden)
    'n-overhead':   ('38b47099', ('x', 0.244)),  # IMG_9801 overhead, liggend bijgesneden
    # Over mij-pagina
    'n-portrait':   ('203da063', 0.12),    # IMG_0172 portret
    'n-smile':      ('40986162', 0.15),    # IMG_9842 lach
    'n-profile':    ('c90f44d6', 0.08),    # IMG_9899 profiel met bidon
}

meta_path = OUT + 'meta.json'
meta = json.load(open(meta_path))
for name, (src, pos) in JOBS.items():
    f = [x for x in os.listdir(UP) if x.startswith(src)][0]
    im = ImageOps.exif_transpose(Image.open(UP + f)).convert('RGB')
    W, H = im.size
    if isinstance(pos, tuple):  # liggend: volle hoogte, smalle strook
        cw = round(H * RATIO); x = round(pos[1] * W)
        box = (x, 0, x + cw, H)
    else:
        ch = round(W / RATIO); y = min(round(pos * H), H - ch)
        box = (0, y, W, y + ch)
    crop = im.crop(box)
    for w in WIDTHS:
        h = round(crop.height * w / crop.width)
        crop.resize((w, h), Image.LANCZOS).save(f'{OUT}{name}-{w}.webp', 'WEBP', quality=84, method=6)
    meta[name] = [WIDTHS, round(crop.width / crop.height, 4)]
json.dump(meta, open(meta_path, 'w'), indent=1)
print('klaar:', ', '.join(JOBS))
