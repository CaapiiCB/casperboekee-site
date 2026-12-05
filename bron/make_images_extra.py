from PIL import Image, ImageOps
import json
OUT='/home/claude/casperboekee-site/bron/static/img/'
U='/mnt/user-data/uploads/'
meta=json.load(open(OUT+'meta.json'))
def save(name, im, box, widths):
    c=im.crop(box)
    for w in widths:
        c.resize((w, round(c.height*w/c.width)), Image.LANCZOS).save(f'{OUT}{name}-{w}.webp','WEBP',quality=84,method=6)
    meta[name]=[widths, round(c.width/c.height,4)]
def load(p): return ImageOps.exif_transpose(Image.open(p)).convert('RGB')
R=4/5
# hero PT: liggend
im=load(U+'3498c08d-image.jpg'); save('n-mobility', im, (0,0)+im.size, [1024,640])
def portrait_from_land(name, p, x):
    im=load(p); W,H=im.size; cw=round(H*R); x0=min(round(x*W),W-cw); save(name, im, (x0,0,x0+cw,H), [900,600])
def portrait(name, p, top):
    im=load(p); W,H=im.size; ch=round(W/R); y=min(round(top*H),H-ch); save(name, im, (0,y,W,y+ch), [900,600])
portrait('n-latpull', U+'392a16f4-image.jpg', 0.0)
portrait_from_land('n-overheadsmile', U+'a158517a-image.jpg', 0.30)
portrait_from_land('n-squatfront', '/tmp/edit/squat-front.jpg', 0.27)
portrait('n-squatlow', '/tmp/edit/squat-low.jpg', 0.167)
portrait_from_land('n-backpress', '/tmp/edit/back-press.jpg', 0.22)
json.dump(meta, open(OUT+'meta.json','w'), indent=1)
