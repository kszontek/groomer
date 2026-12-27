import numpy as np,math; from PIL import Image,ImageDraw,ImageFont,ImageFilter; from scipy import ndimage as nd
A='D:/gra/groomer_prace/A/'; F=lambda n,s:ImageFont.truetype('C:/Windows/Fonts/'+n,s); H,W=1024,768; R=np.random.default_rng(2)
def papier(k): 
    n=nd.gaussian_filter(R.normal(size=(H,W)),1.2)*6+nd.gaussian_filter(R.normal(size=(H,W)),40)*160; return np.clip(np.array(k,float)[None,None]+n[...,None],0,255)
def olej(a,r=5,q=18):  # Kuwahara - plamy jak pedzlem
    a=a.astype(float); L=a.mean(2); b=None; m=None
    for dy in(-r,0) :
        for dx in(-r,0):
            o=(-(dy+r//2+ (r%2)),-(dx+r//2+(r%2))); k=2*0+r+1; mu=nd.uniform_filter(L,k); v=nd.uniform_filter(L*L,k)-mu*mu; s=(int(dy+r/2),int(dx+r/2)); v=np.roll(v,s,(0,1)); c=np.roll(np.stack([nd.uniform_filter(a[...,i],k) for i in range(3)],2),s,(0,1))
            if b is None: b,m=c.copy(),v.copy()
            else: w=v<m; b[w]=c[w]; m[w]=v[w]
    return b
# 1. portret doodla
s=Image.open('D:/gra/groomer/blender/wzor.png').convert('RGB').crop((490,170,690,370)).resize((900,900),3); mk=Image.new('L',(200,200),0); d=ImageDraw.Draw(mk); P=[(24,45),(38,28),(62,18),(85,14),(108,20),(130,34),(146,56),(158,82),(163,105),(158,128),(164,150),(170,175),(168,200),(62,200),(63,170),(60,150),(46,143),(40,130),(26,120),(20,102),(25,80),(20,64)]; d.polygon(P,fill=255); mk=mk.resize((900,900),3).filter(ImageFilter.GaussianBlur(14))
m=np.asarray(mk,float)/255; sz=nd.gaussian_filter(R.normal(size=m.shape),9); sz/=sz.std(); m=np.clip((m-.5+sz*.13)*5+.5,0,1); Y=np.linspace(0,1,900)[:,None]; m*=np.clip((.90+.05*sz-Y)*7,0,1)
o=olej(np.asarray(s,float),9); o=olej(o,5); o=np.clip((o-128)*1.12+138,0,255); t=papier((240,232,215)); pl=nd.gaussian_filter(R.normal(size=(H,W)),50); pl/=pl.std(); yy,xx=np.mgrid[0:H,0:W]; e=np.clip(1.25-np.hypot((xx-384)/360,(yy-470)/400)+pl*.18,0,1)[...,None]; t=t*(1-e*.55)+np.array([176,200,196.])*e*.55
y0,x0=100,-60; a=np.zeros((H,W,1)); c=np.zeros((H,W,3)); xs=slice(max(0,x0),min(W,x0+900)); a[y0:y0+900,xs]=m[:,xs.start-x0:xs.stop-x0,None]; c[y0:y0+900,xs]=o[:,xs.start-x0:xs.stop-x0]; im1=Image.fromarray(np.clip(t*(1-a)+c*a,0,255).astype(np.uint8)); ImageDraw.Draw(im1).text((384,955),'Charlie',font=F('georgiai.ttf',54),fill=(96,78,58),anchor='mm')
# 2. lapa
im2=Image.fromarray(papier((150,168,146)).astype(np.uint8)); k=Image.new('L',(W*2,H*2),0); d=ImageDraw.Draw(k)
for cx,cy,rx,ry,an in((384,560,150,122,0),(200,400,62,88,-24),(318,300,66,96,-8),(450,300,66,96,8),(568,400,62,88,24)):
    e=Image.new('L',(W*2,H*2),0); ImageDraw.Draw(e).ellipse([(cx-rx)*2,(cy-ry)*2,(cx+rx)*2,(cy+ry)*2],fill=255); k.paste(255,mask=e.rotate(-an,center=(cx*2,cy*2)))
k=k.resize((W,H),3); im2.paste((244,238,224),mask=k); d=ImageDraw.Draw(im2); d.text((384,800),'GROOMER',font=F('georgia.ttf',84),fill=(244,238,224),anchor='mm'); d.text((384,872),'mycie  ·  strzyżenie  ·  spokój',font=F('georgiai.ttf',33),fill=(236,230,214),anchor='mm')
# 3. narzedzia
ik=np.asarray(Image.open('D:/gra/groomer/agy/ikony.jpg').convert('RGB'),float); df=np.abs(ik-32).max(2); al=nd.gaussian_filter(nd.binary_fill_holes(nd.binary_closing(df>16,iterations=3)).astype(float),1.0); im3=Image.fromarray(papier((226,206,184)).astype(np.uint8)); X=[(60,206),(240,400),(410,570),(590,750),(790,900),(960,1080),(1110,1290)]
for n,(px,py) in zip((0,2,1,6),((215,270),(553,270),(215,640),(553,640))):
    x0,x1=X[n]; rgba=Image.fromarray(np.dstack([ik[270:485,x0:x1],al[270:485,x0:x1]*255]).astype(np.uint8),'RGBA'); z=300/215; rgba=rgba.resize((int(rgba.width*z),300),3); q=Image.new('L',(W,H),0); q.paste(rgba.split()[3],(px-rgba.width//2+8,py-150+12)); im3.paste((150,130,112),mask=q.filter(ImageFilter.GaussianBlur(9)).point(lambda v:v*.5)); im3.paste(rgba,(px-rgba.width//2,py-150),rgba)
ImageDraw.Draw(im3).text((384,905),'dobre narzędzia, dobre ręce',font=F('georgiai.ttf',40),fill=(92,70,52),anchor='mm')
o=Image.new('RGB',(W*3,H)); [o.paste(i,(W*n,0)) for n,i in enumerate((im1,im2,im3))]; o.save(A+'blender/tex/obrazy_kolor.png'); o.save(A+'dane/salon/tex/obrazy_kolor.webp',quality=92)
# kartka: lewa polowa = OPEN, prawa = CLOSED
k=Image.new('RGB',(1024,316))
for i,(t,p,tlo,fg) in enumerate((('OPEN','zapraszamy · welcome',(38,92,84),(246,238,220)),('CLOSED','wracamy jutro · see you soon',(126,46,36),(246,238,220)))):
    q=Image.new('RGB',(1024,632),tlo); d=ImageDraw.Draw(q); d.rounded_rectangle([28,28,996,604],30,outline=fg,width=9); d.text((512,275),t,font=F('georgiab.ttf',230 if i==0 else 190),fill=fg,anchor='mm'); d.text((512,470),p,font=F('georgiai.ttf',60),fill=fg,anchor='mm'); k.paste(q.resize((512,316),3),(512*i,0))
k.save(A+'dane/salon/tex/kartka_kolor.webp',quality=94); k.save(A+'pod/kartka.png'); o.resize((1152,512)).save(A+'pod/obr.png')
for n in('obrazy_kolor.webp','kartka_kolor.webp'): open(A+'dane/salon/tex/%s.import'%n,'w').write(open(A+'dane/salon/tex/u_dal_kolor.webp.import').read().replace('u_dal_kolor.webp',n) if 0 else '[remap]\nimporter="texture"\ntype="CompressedTexture2D"\n[deps]\nsource_file="res://dane/salon/tex/%s"\n[params]\ncompress/mode=2\ncompress/high_quality=true\nmipmaps/generate=true\ndetect_3d/compress_to=0\n'%n)
