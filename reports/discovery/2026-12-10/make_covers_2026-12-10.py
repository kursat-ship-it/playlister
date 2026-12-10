import numpy as np, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
OUT='/mnt/project-files/playlister/covers/'
BLACK='/usr/share/fonts/opentype/inter/Inter-Black.otf'
W=H=1200; rng=np.random.default_rng(7)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
def holy_bg():
    cx,cy=W*0.5,H*0.28
    r=np.hypot(xx-cx,yy-cy)/W
    ang=np.arctan2(yy-cy,xx-cx)
    rays=(0.5+0.5*np.sin(ang*18))**6*np.exp(-r*1.6)*0.5
    glow=np.exp(-r*3.2)
    base=np.stack([30+120*glow+90*rays,45+150*glow+100*rays,90+160*glow+90*rays],-1)
    halo=np.exp(-((r-0.16)**2)/0.00012)*180
    base+=halo[...,None]*np.array([1,0.95,0.75])
    base+=rng.normal(0,6,(H,W,1))
    return Image.fromarray(np.clip(base,0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2))
def sin_bg():
    r=np.hypot(xx-W*0.5,yy-H*0.35)/W
    glow=np.exp(-r*2.6)
    base=np.stack([12+170*glow,4+10*glow,8+18*glow],-1)
    # horizontal glitch bands
    for _ in range(26):
        y0=rng.integers(0,H); h=rng.integers(2,14); s=rng.integers(-60,60)
        base[y0:y0+h]=np.roll(base[y0:y0+h],s,axis=1)*rng.uniform(0.6,1.6)
    base+=rng.normal(0,14,(H,W,1))
    return Image.fromarray(np.clip(base,0,255).astype(np.uint8))
def fit(d,t,maxw,start):
    s=start
    while s>20:
        f=ImageFont.truetype(BLACK,s)
        if d.textlength(t,font=f)<=maxw: return f
        s-=4
def cover(im,dst,lines,accent,band=0.55,fill=(250,246,238)):
    g=np.zeros((H,),np.float32); n=int(H*band)
    g[H-n:]=np.clip(np.linspace(0,1,n)*1.6,0,1)**1.2*0.9
    sc=Image.fromarray((g[:,None].repeat(W,1)*255).astype(np.uint8))
    im=Image.composite(Image.new('RGB',(W,H),(6,6,10)),im,sc)
    d=ImageDraw.Draw(im); M=70; maxw=W-2*M
    fonts=[fit(d,t.upper(),maxw,sz) for t,sz in lines]
    hs=[f.getbbox('H')[3]-f.getbbox('H')[1] for f in fonts]; gap=28
    y=H-M-(sum(hs)+gap*(len(hs)-1))
    d.rectangle([M,y-78,M+140,y-60],fill=accent)
    for (t,_),f,h in zip(lines,fonts,hs):
        d.text((M-2,y-f.getbbox('H')[1]),t.upper(),font=f,fill=fill); y+=h+gap
    im.save(OUT+dst,quality=94)
    im.resize((64,64),Image.LANCZOS).resize((256,256),Image.NEAREST).save('/tmp/cov/prev_'+dst.replace('.jpg','.png'))
cover(holy_bg(),'holy_larp_cover.jpg',[('Holy',300),('Larp',300)],accent=(250,214,120))
cover(sin_bg(),'sinister_larp_cover.jpg',[('Sinister',300),('Larp',300)],accent=(225,30,40))
