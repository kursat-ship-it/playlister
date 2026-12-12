import numpy as np, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
OUT='/mnt/project-files/playlister/covers/'
BLACK='/usr/share/fonts/opentype/inter/Inter-Black.otf'
W=H=1200; rng=np.random.default_rng(7)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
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

def smoke(scale,seed):
    r=np.random.default_rng(seed); n=np.zeros((H,W),np.float32)
    for s,a in [(8,1),(16,0.5),(32,0.25),(64,0.12)]:
        small=r.random((s,s)).astype(np.float32)
        n+=np.array(Image.fromarray((small*255).astype(np.uint8)).resize((W,H),Image.BICUBIC),np.float32)/255*a
    return n/1.87
def rap_bg():
    r=np.hypot(xx-W*0.72,yy-H*0.22)/W
    lamp=np.exp(-r*3.0)
    sm=smoke(0,3)
    base=np.stack([14+200*lamp+40*sm*lamp*3,12+130*lamp+50*sm,10+40*lamp+30*sm],-1)
    # wet street reflection streak
    refl=np.exp(-((xx-W*0.72)/60)**2)*np.clip((yy-H*0.55)/H,0,1)*160
    base+=refl[...,None]*np.array([1,0.65,0.25])
    base+=rng.normal(0,7,(H,W,1))
    return Image.fromarray(np.clip(base,0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.5))
def witch_bg():
    r=np.hypot(xx-W*0.3,yy-H*0.45)/W
    fire=np.exp(-r*3.4)
    base=np.stack([18+210*fire,26+110*fire,52+20*fire],-1)
    base[...,2]+=np.clip(1-yy/H,0,1)*40
    im=Image.fromarray(np.clip(base+rng.normal(0,5,(H,W,1)),0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2))
    d=ImageDraw.Draw(im); rr=np.random.default_rng(5)
    for _ in range(420):
        x,y=rr.integers(0,W),rr.integers(0,H); s=rr.uniform(1,4.5)
        d.ellipse([x-s,y-s,x+s,y+s],fill=(235,240,255))
    return im.filter(ImageFilter.GaussianBlur(0.8))
def indo_bg():
    t=yy/H
    base=np.stack([60+170*(1-t)*np.clip(xx/W+0.2,0,1),40+60*(1-t)+90*t*(1-xx/W),110+90*t],-1)
    for y0 in range(0,H,6): base[y0:y0+2]*=0.85
    for _ in range(14):
        y0=rng.integers(0,H); h=rng.integers(2,10); s=rng.integers(-40,40)
        base[y0:y0+h]=np.roll(base[y0:y0+h],s,axis=1)*rng.uniform(0.8,1.3)
    base+=rng.normal(0,10,(H,W,1))
    return Image.fromarray(np.clip(base,0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6))
cover(rap_bg(),'just_walking_no_worries_cover.jpg',[('Just Walking',300),('No Worries',300)],accent=(240,170,60))
cover(witch_bg(),'witchs_winter_cottage_cover.jpg',[("Witch's Winter",300),('Cottage',300)],accent=(120,200,240))
cover(indo_bg(),'mesin_waktu_2000an_cover.jpg',[('Mesin Waktu',300),('2000an',300)],accent=(255,90,160))
