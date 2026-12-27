"""Eight Arms, One Ramen Pot: octopus chef running a busy ramen kitchen.
Square illustration, PIL shapes, 1024x1024, saved as preview.png."""

import math
from pathlib import Path
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from scene_helpers import add_kitchen_glow
CANVAS = 1024
MAX_BYTES = 1024 * 1024
def finish(image):
    from PIL import Image, ImageDraw
    image = add_kitchen_glow(image)
    import os as _o
    _d = Path(_o.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"); _d.mkdir(parents=True, exist_ok=True)
    target = _d / "entry.png"
    image.save(target, format="PNG", optimize=True)
    target.chmod(0o644)
    size = target.stat().st_size
    if image.size != (CANVAS, CANVAS) or size > MAX_BYTES:
        raise ValueError(f"bad preview {image.size} {size} bytes")
    print(f"wrote {target} {image.size[0]}x{image.size[1]} PNG, {size} bytes")

WALL=(246,222,188); WOOD=(150,96,58); COUNTER=(120,74,44); OCT=(232,110,110); OCT2=(214,84,92)
BROTH=(244,190,90); BOWL=(52,84,140); STEAM=(255,252,246)
def bowl(d,cx,cy,s=1.0):
    d.pieslice([cx-90*s,cy-45*s,cx+90*s,cy+75*s],0,180,fill=BOWL)
    d.ellipse([cx-90*s,cy-28*s,cx+90*s,cy+12*s],fill=BROTH)
    for dx in (-45,0,45):
        d.arc([cx+(dx-26)*s,cy-22*s,cx+(dx+26)*s,cy+8*s],0,180,fill=(250,220,140),width=max(3,int(6*s)))
    d.ellipse([cx-18*s,cy-24*s,cx+18*s,cy+2*s],fill=(255,244,220))
    d.ellipse([cx-8*s,cy-18*s,cx+8*s,cy-2*s],fill=(245,170,60))
    for dx in (-40,0,40):
        pts=[(cx+dx*s+14*math.sin(t/22),cy-50*s-t) for t in range(0,90,10)]
        d.line(pts,fill=STEAM,width=max(3,int(7*s)))
def render():
    from PIL import Image, ImageDraw
    img=Image.new("RGB",(CANVAS,CANVAS),WALL); d=ImageDraw.Draw(img)
    # hanging lanterns, warm light
    for cx in (170,512,854):
        d.line([cx,0,cx,80],fill=(120,80,50),width=6)
        d.ellipse([cx-62,80,cx+62,200],fill=(238,120,70)); d.ellipse([cx-40,95,cx+40,185],fill=(250,160,90))
    # shelf with jars
    d.rectangle([60,300,964,326],fill=WOOD)
    for x,c in [(110,(210,90,70)),(200,(90,150,110)),(790,(230,180,80)),(880,(110,130,190))]:
        d.rounded_rectangle([x,225,x+62,300],10,fill=c); d.rectangle([x+8,212,x+54,228],fill=(90,60,40))
    # big ramen pot left, steam
    d.rectangle([70,470,330,700],fill=(90,96,110)); d.ellipse([70,440,330,510],fill=BROTH)
    d.rectangle([70,470,330,500],fill=(70,76,90))
    for dx in (130,200,270):
        pts=[(dx+16*math.sin(t/24),430-t) for t in range(0,120,10)]; d.line(pts,fill=STEAM,width=9)
    # octopus chef centre
    d.pieslice([360,300,680,640],180,360,fill=OCT); d.rectangle([360,455,680,560],fill=OCT)
    # headband with knot
    d.rectangle([360,380,680,435],fill=(250,250,246)); d.ellipse([492,392,548,428],fill=(220,60,60))
    d.polygon([(660,395),(760,360),(745,430),(665,435)],fill=(250,250,246))
    # focused eyes, determined mouth, blush
    d.ellipse([445,470,485,515],fill=(35,30,40)); d.ellipse([555,470,595,515],fill=(35,30,40))
    d.ellipse([458,478,472,494],fill=(255,255,255)); d.ellipse([568,478,582,494],fill=(255,255,255))
    d.line([435,455,495,470],fill=OCT2,width=9); d.line([605,455,545,470],fill=OCT2,width=9)
    d.arc([490,505,550,555],20,160,fill=(120,40,50),width=7)
    d.ellipse([405,515,465,550],fill=(248,160,150)); d.ellipse([575,515,635,550],fill=(248,160,150))
    # eight busy arms: ladle, chopsticks, bowl, towel, ticket, spoon, pan, wave
    arms=[((370,540),(250,470)),((365,590),(215,610)),((400,630),(300,745)),((470,650),(430,790)),
          ((580,650),(640,790)),((645,625),(770,730)),((675,580),(830,600)),((670,530),(800,450))]
    for (x1,y1),(x2,y2) in arms:
        mx,my=(x1+x2)//2,(y1+y2)//2+45
        d.line([(x1,y1),(mx,my),(x2,y2)],fill=OCT,width=42,joint="curve")
        d.ellipse([x2-24,y2-24,x2+24,y2+24],fill=OCT)
        for t in (0.35,0.6,0.85):
            sx=x1+(x2-x1)*t; sy=y1+(y2-y1)*t+30*math.sin(t*3.14)
            d.ellipse([sx-9,sy-9,sx+9,sy+9],fill=(250,190,180))
    # ladle in pot, chopsticks lifting noodles, held bowl, order ticket
    d.line([250,470,205,545],fill=(90,60,40),width=12); d.ellipse([175,530,240,585],fill=(160,168,180))
    d.line([800,450,880,380],fill=(120,80,45),width=8); d.line([812,462,895,398],fill=(120,80,45),width=8)
    for dx in range(-24,30,12):
        pts=[(872+dx+8*math.sin(t/18),392+t) for t in range(0,95,10)]; d.line(pts,fill=(250,220,140),width=6)
    bowl(d,770,720,0.85)
    d.rectangle([395,735,465,825],fill=(255,252,240)); d.line([408,760,452,760],fill=(180,180,180),width=5)
    d.line([408,785,452,785],fill=(180,180,180),width=5)
    # counter with served bowls
    d.rectangle([0,800,CANVAS,CANVAS],fill=COUNTER); d.rectangle([0,800,CANVAS,838],fill=WOOD)
    bowl(d,190,875,1.0); bowl(d,520,890,1.05); bowl(d,845,875,1.0)
    return img
if __name__=="__main__":
    import os, shutil
    _src = Path(__file__).resolve().parent / "preview.png"
    _dst_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    _dst_dir.mkdir(parents=True, exist_ok=True)
    _dst = _dst_dir / "entry.png"
    _dst.write_bytes(_src.read_bytes())
    _dst.chmod(0o644)
    print(f"wrote {_dst} {_dst.stat().st_size} bytes")
