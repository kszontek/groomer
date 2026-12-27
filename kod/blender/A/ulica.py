# Ulica za oknem: numpy -> dane/salon/ulica.json/.bin + tekstury tex/u_*.webp   (wspolrzedne Blendera, zapis w Godota)
import numpy as np,json,math; from PIL import Image,ImageFilter,ImageDraw
A='D:/gra/groomer_prace/A/'; W=A+'dane/salon/'; R=np.random.default_rng(7); S={}
def imp(n,al=False): open(W+'tex/'+n+'.import','w').write('[remap]\nimporter="texture"\ntype="CompressedTexture2D"\n[deps]\nsource_file="res://dane/salon/tex/%s"\n[params]\ncompress/mode=2\ncompress/high_quality=true\nmipmaps/generate=true\ndetect_3d/compress_to=0\nprocess/fix_alpha_border=true\n'%n)
def zap(im,n): im.save(W+'tex/'+n,quality=92,method=5); imp(n)
B=Image.open(A+'agy/main_street_buildings_elevation_1798214595722.jpg').convert('RGB'); U=Image.open('D:/gra/groomer/agy/ulica.jpg').convert('RGB')
def ostr(im,k): im=im.resize((im.width*k,im.height*k),3).filter(ImageFilter.UnsharpMask(1.6,90,1)); a=np.asarray(im,np.float32); a=a+R.normal(size=a.shape[:2])[...,None]*3.0; return Image.fromarray(np.clip(a,0,255).astype(np.uint8))
# atlas 2688x2048: gora fasada B (2x), dol: wycinki A
at=Image.new('RGB',(2688,2048),(150,150,150)); at.paste(ostr(B,2).crop((0,0,2688,1512)).resize((2688,1240),3).crop((0,0,2688,1240)),(0,0)); UA=ostr(U.crop((437,118,934,500)),2); at.paste(UA,(0,1260)); zap(at,'u_fasady_kolor.webp'); AW,AH=2688,2048
def dod(m,P,uv,k=(1,1,1),n=None,dwu=False):
    """wielokat czworokatny P[4x3], uv[4x2] w [0,1] (v w dol)"""
    P=np.array(P,float); n=np.cross(P[1]-P[0],P[3]-P[0]) if n is None else np.array(n,float); n=n/np.linalg.norm(n); S.setdefault(m,[]).append((P,np.repeat(n[None],4,0),np.array(uv,float),np.repeat(np.array([[*k,1.]]),4,0)))
def czw(m,a,b,c,d,s=1.,k=(1,1,1)):   # kafelkowana tekstura po metrach
    P=np.array((a,b,c,d),float); n=np.abs(np.cross(P[1]-P[0],P[3]-P[0])); ax=int(np.argmax(n)); q=np.delete(P,ax,1); dod(m,P,np.stack([q[:,0]*s,-q[:,1]*s],1),k)
def klo(m,a,b,k=(1,1,1),s=1.,bez=()):
    (x0,y0,z0),(x1,y1,z1)=a,b
    F=dict(xm=((x0,y1,z0),(x0,y0,z0),(x0,y0,z1),(x0,y1,z1)),xp=((x1,y0,z0),(x1,y1,z0),(x1,y1,z1),(x1,y0,z1)),ym=((x0,y0,z0),(x1,y0,z0),(x1,y0,z1),(x0,y0,z1)),yp=((x1,y1,z0),(x0,y1,z0),(x0,y1,z1),(x1,y1,z1)),zp=((x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)))
    for q,f in F.items():
        if q not in bez: czw(m,*f,s=s,k=k)
# ---- jezdnia i chodniki
Y0,Y1=-46.,50.; 
for y in np.arange(Y0,Y1,8.):
    y1=y+8; czw('chodnik',(8.73,y,-.004),(12.05,y,-.004),(12.05,y1,-.004),(8.73,y1,-.004),.42,(1.25,1.2,1.1)); czw('beton',(12.05,y,-.004),(12.25,y,-.004),(12.25,y1,-.004),(12.05,y1,-.004),.5,(.50,.485,.455)); czw('beton',(12.25,y1,-.14),(12.25,y,-.14),(12.25,y,-.004),(12.25,y1,-.004),.5,(.36,.35,.33))
    czw('asfalt',(12.25,y,-.14),(20.1,y,-.14),(20.1,y1,-.14),(12.25,y1,-.14),.36,(.80,.88,.98)); czw('beton',(20.1,y,-.14),(20.1,y1,-.14),(20.1,y1,-.004),(20.1,y,-.004),.5,(.46,.45,.425)); czw('beton',(20.1,y,-.004),(20.3,y,-.004),(20.3,y1,-.004),(20.1,y1,-.004),.5,(.52,.505,.475)); czw('chodnik',(20.3,y,-.004),(24.4,y,-.004),(24.4,y1,-.004),(20.3,y1,-.004),.42,(1.2,1.16,1.08))
for y in np.arange(Y0,Y1,3.1): klo('beton',(15.14,y,-.145),(15.26,y+1.6,-.136),(.82,.70,.32))
for y in np.arange(Y0,Y1,6.1): klo('beton',(18.0,y,-.145),(20.1,y+.09,-.1365),(.85,.84,.80))
# ---- fasady: (x0,x1,ydach,ybaza) w pikselach atlasu; wys[m]; markiza/gzyms: prostokaty pikseli
kB=1240/1512; b=lambda x,y:(x*2,y*2*kB); a_=lambda x,y:((x-437)*2,1260+(y-118)*2)
FA=dict(
 B1=dict(p=(b(2,190),b(354,748)),h=9.6,w=6.4,gz=[(b(2,190),b(354,262),.45)],wy=[(b(2,498),b(354,520),.18)],kol=(.62,.61,.58)),
 B2=dict(p=(b(357,240),b(692,748)),h=8.6,w=6.0,gz=[(b(357,240),b(692,292),.35)],wy=[],mk=(b(357,536),b(677,608),1.25),kol=(.40,.24,.20)),
 B3=dict(p=(b(698,262),b(1011,748)),h=8.2,w=5.7,gz=[(b(698,262),b(1011,300),.35)],wy=[(b(698,512),b(1011,545),.20)],kol=(.80,.72,.50)),
 B4=dict(p=(b(1013,212),b(1342,748)),h=9.0,w=5.9,gz=[(b(1013,212),b(1342,266),.40)],wy=[(b(1034,508),b(1318,528),.15)],kol=(.60,.50,.38)),
 A3=dict(p=(a_(438,150),a_(668,494)),h=8.8,w=6.2,gz=[(a_(438,150),a_(668,185),.20)],wy=[(a_(438,346),a_(657,390),.16)],kol=(.60,.45,.33)),
 A4=dict(p=(a_(672,172),a_(931,494)),h=8.4,w=6.9,gz=[(a_(672,172),a_(931,208),.38)],wy=[],mk=(a_(682,343),a_(931,396),1.5),kol=(.60,.45,.33)))
FX=24.0
def fasada(n,y,t=(1,1,1)):
    d=FA[n]; (u0,v0),(u1,v1)=d['p']; w,h=d['w'],d['h']; Y=lambda u:y+w-(u-u0)/(u1-u0)*w; Z=lambda v:(v1-v)/(v1-v0)*h; q=lambda u,v:(u/AW,v/AH)      # patrzac z salonu (+x) lewo = +y
    def pl(x,ua,va,ub,vb,k=1.,xg=None): xg=x if xg is None else xg; dod('fasady',[(x,Y(ua),Z(vb)),(x,Y(ub),Z(vb)),(xg,Y(ub),Z(va)),(xg,Y(ua),Z(va))],[q(ua,vb),q(ub,vb),q(ub,va),q(ua,va)],[c*k for c in t],n=(-1,0,.0 if xg==x else .8))
    pl(FX,u0,v0,u1,v1); kk=[c*z for c,z in zip(d['kol'],t)]; klo('beton',(FX+.01,y,0),(FX+9,y+w,h),[c*.42 for c in kk],bez=('xm','xp'))
    for (ua,va),(ub,vb),g in d['gz']+d['wy']:
        pl(FX-g,ua,va,ub,vb,1.04); y0,y1=Y(ub),Y(ua); z0,z1=Z(vb),Z(va); klo('beton',(FX-g,y0,z0),(FX,y1,z1),kk,bez=('xm','xp')); dod('beton',[(FX,y0,z0),(FX-g,y0,z0),(FX-g,y1,z0),(FX,y1,z0)],[(0,0)]*4,[c*.35 for c in kk],n=(0,0,-1)); dod('cien',[(FX-.012,y1,z0-g*1.1),(FX-.012,y0,z0-g*1.1),(FX-.012,y0,z0),(FX-.012,y1,z0)],[(0,1),(1,1),(1,0),(0,0)],n=(-1,0,0))
    if 'mk' in d:
        (ua,va),(ub,vb),g=d['mk']; vm=va+(vb-va)*.80; y0,y1=Y(ub),Y(ua); z0,z1=Z(vm),Z(va); pl(FX-g,ua,va,ub,vm,1.05,xg=FX-.03); pl(FX-g,ua,vm,ub,vb,.92)
        for yy in(y0,y1): dod('fasady',[(FX,yy,z0),(FX-g,yy,z0),(FX-g,yy,z0),(FX-.03,yy,z1)],[q(ua+30,vm-8)]*4,[c*.62 for c in t],n=(0,1 if yy==y1 else -1,0))
        dod('beton',[(FX,y0,z0),(FX-g,y0,z0),(FX-g,y1,z0),(FX,y1,z0)],[(0,0)]*4,(.05,.06,.06),n=(0,0,-1)); dod('cien',[(FX-.012,y1,z0-1.6),(FX-.012,y0,z0-1.6),(FX-.012,y0,z0+.1),(FX-.012,y1,z0+.1)],[(0,1),(1,1),(1,0),(0,0)],n=(-1,0,0))
    return y+w+.03
# markiza turkusowa ma byc widoczna w kadrze wzoru (lewa gora okna): A4 zaczyna sie przy y=YM
YM=7.0; y=YM
for n,t in(('A4',(1,1,1)),('B1',(1,1,1)),('B4',(1.05,.98,.92)),('B2',(1,1,1)),('A3',(1.02,1,1)),('B3',(1,1,1)),('B1',(.95,.9,.85))): y=fasada(n,y,t)
y=YM
for n,t in(('B3',(1,1,1)),('B2',(1,1,1)),('A3',(1,1,1)),('B4',(1,1,1)),('B1',(1,1,1)),('A4',(.98,.92,.95)),('B3',(1.0,.93,1.02)),('B2',(1.1,1,.95)),('B4',(1,1,1)),('A3',(1,1,1))): y-=FA[n]['w']+.03; fasada(n,y,t)
# strona salonu: te same domy obrocone o 180 stopni (lico x=8.80), za modelami z fasada.py
_s=S; S={}; y=-12.98
for n,t in(('B4',(1.02,1,.96)),('B1',(1,1,1)),('A3',(1,1,1)),('B3',(1,1,1)),('B1',(.95,.92,.9)),('B2',(1,1,1))): w=FA[n]['w']; fasada(n,y-w,t); y-=w+.03
y=17.63
for n,t in(('B3',(1,1,1)),('A4',(1,1,1)),('B1',(1,1,1)),('B4',(1,1,1)),('B2',(1,1,1))): y=fasada(n,y,t)
for m_,l_ in S.items():
    for P,N,T,C_ in l_: _s.setdefault(m_,[]).append((np.stack([32.8-P[:,0],-P[:,1],P[:,2]],1),N*np.array([-1,-1,1]),T,C_))
S=_s
# koniec ulicy: panorama
D=Image.open(A+'agy/small_town_skyline_1798214587696.jpg').convert('RGB'); zap(D.resize((2048,1152),3),'u_dal_kolor.webp')
for yy,s in((Y1,1),(Y0,-1)): P=[(16.2-s*28,yy,-7.4),(16.2+s*28,yy,-7.4),(16.2+s*28,yy,24.1),(16.2-s*28,yy,24.1)]; dod('dal',P,[(0,1),(1,1),(1,0),(0,0)],n=(0,-s,0))
# ---- samochody
C=np.asarray(Image.open(A+'agy/parked_cars_side_view_green_screen_1798214585036.jpg').convert('RGB').resize((2688,1512),3),np.float32)/255; ex=C[...,1]-np.maximum(C[...,0],C[...,2]); al=np.clip(1-(ex-.10)/.25,0,1); C[...,1]=np.minimum(C[...,1],np.maximum(C[...,0],C[...,2])+.02); im=np.concatenate([C,al[...,None]],2)
im=Image.fromarray((im*255).astype(np.uint8)); BX=[(1388,664,1808,966),(1828,622,2230,966),(2254,662,2640,966)]; BX=[(int((x0-1344)*2),int(y0*1),int((x1-1344)*2),int(y1)) for x0,y0,x1,y1 in BX]
ys,xs=np.where(al>.5); cols=np.where((al>.5).sum(0)>4)[0]; gr=np.split(cols,np.where(np.diff(cols)>12)[0]+1); gr=[g for g in gr if len(g)>200]; print('auta',[(g[0],g[-1]) for g in gr]); at=Image.new('RGBA',(1024,1280)); auta=[]; yy_=10
for i,(g,L) in enumerate(zip(gr,(4.75,4.45,4.25))):
    x0,x1=g[0],g[-1]+1; r=np.where((al[:,x0:x1]>.5).sum(1)>6)[0]; y0,y1=r[0],r[-1]+1; c=im.crop((x0-4,y0-4,x1+4,y1+2)); h=int(1000*c.height/c.width); c=c.resize((1000,h),3); at.paste(c,(12,yy_)); auta.append(dict(L=L,H=L*h/1000,uv=[12/1024,yy_/1280,1012/1024,(yy_+h)/1280])); yy_+=h+28; assert yy_<1280
at.save(W+'tex/u_auta_kolor.webp',quality=92,method=5); imp('u_auta_kolor.webp')
# ---- drzewa: pien z galeziami + liscie w kepkach
def rura(P,r,m,k,seg=7):
    P=np.array(P,float); W_=[]
    for i in range(len(P)):
        t=P[min(i+1,len(P)-1)]-P[max(i-1,0)]; t/=np.linalg.norm(t); a=np.cross(t,[1,0,.01]); a/=np.linalg.norm(a); b_=np.cross(t,a); W_.append([(P[i]+(a*math.cos(q)+b_*math.sin(q))*r[i],a*math.cos(q)+b_*math.sin(q)) for q in np.arange(seg)*2*math.pi/seg])
    for i in range(len(P)-1):
        for j in range(seg): j2=(j+1)%seg; Q=[W_[i][j],W_[i][j2],W_[i+1][j2],W_[i+1][j]]; S.setdefault(m,[]).append((np.array([q[0] for q in Q]),np.array([q[1] for q in Q]),np.array([(j*.3,i*.8),(j*.3+.3,i*.8),(j*.3+.3,i*.8+.8),(j*.3,i*.8+.8)]),np.repeat(np.array([[*k,1.]]),4,0)))
def drzewo(x,y,H=6.2,rk=1.75,n=46,z=0.,ile=62,k=(1,1,1)):
    rura([(x,y,z-.1),(x+.04,y+.03,z+1.1),(x-.03,y+.05,z+2.3),(x+.05,y,z+H*.55),(x,y,z+H*.86)],[.13,.10,.085,.06,.015],'kora',(.22,.17,.13)); cz=z+H*.66; c0=np.array([x,y,cz]); G=[]
    while len(G)<n:
        d=R.normal(size=3); d/=np.linalg.norm(d); q=c0+d*np.array([rk,rk,rk*1.12])*R.uniform(.45,1.)**.6
        if q[2]<z+H*.36: continue
        G.append(q)
    for q in G:
        rura([(x+R.normal()*.03,y+R.normal()*.03,z+H*R.uniform(.36,.62)),tuple((np.array([x,y,cz])+q)/2+np.array([0,0,-.15])),tuple(q)],[.03,.018,.006],'kora',(.22,.17,.13),4); s=R.uniform(.42,.72); jt=R.uniform(.78,1.2)
        for _ in range(ile):
            d=R.normal(size=3); d/=np.linalg.norm(d); p=q+d*s*R.uniform(.2,1.)**.5*np.array([1,1,.8]); a=R.normal(size=3); a[2]-=.6; a/=np.linalg.norm(a); b2=np.cross(a,R.normal(size=3)); b2/=np.linalg.norm(b2); l=R.uniform(.075,.12); nn=(p-c0)/rk*.8+d*.5+np.array([0,0,.35]); nn/=np.linalg.norm(nn); ao=np.clip(.45+.62*np.linalg.norm((p-c0)/np.array([rk,rk,rk]))-.1,.35,1.1)*jt; kk=np.array([.115,.20,.045])*np.array(k)*ao*R.uniform(.8,1.25)*np.array([R.uniform(.8,1.35),1,1])
            S.setdefault('lisc',[]).append((np.array([p-a*l,p+b2*l*.55,p+a*l,p-b2*l*.55]),np.repeat(nn[None],4,0),np.array([(0,0),(1,0),(1,1),(0,1)],float),np.repeat(np.array([[*kk,1.]]),4,0)))
for y,H,rk in((15.2,6.6,1.8),(2.6,6.4,1.7),(-7.5,6.8,1.9),(19.5,6.8,1.9),(31,6.5,1.9),(-18,6.5,1.8)): drzewo(21.5,y,H,rk)
drzewo(11.45,6.55,5.6,1.55,k=(1.1,1.05,.9)); drzewo(11.45,-6.8,5.8,1.6)
for x,y in((21.0,5.4),(21.0,-12.),(21.0,25.),(11.75,-3.6),(11.75,13.)):   # latarnie
    rura([(x,y,0),(x,y,.35),(x,y,.36),(x,y,3.4)],[.11,.10,.055,.045],'metal',(.05,.055,.055),20); rura([(x,y,3.4),(x,y,3.5),(x,y,3.62),(x,y,3.72),(x,y,3.81),(x,y,3.86)],[.07,.165,.20,.185,.11,.02],'klosz',(.92,.9,.84),28)
rura([(11.7,3.0,0),(11.7,3.0,.8)]+[(11.7,3.0+i*.36+.18-.18*math.cos(a),(.62 if i%2 else .80)+(-1 if i%2 else 1)*.18*math.sin(a)) for i in range(4) for a in np.linspace(0,math.pi,9)]+[(11.7,4.44,0)],[.024]*(2+36+1),'metal',(.06,.065,.065),8)
for x,y in((21.5,15.2),(21.5,2.6),(21.5,-7.5),(11.45,6.55),(11.45,-6.8)): czw('beton',(x-.55,y-.55,.002),(x+.55,y-.55,.002),(x+.55,y+.55,.002),(x-.55,y+.55,.002),1,(.13,.10,.08))
# ---- zapis
BIN=bytearray()
def dop(a): o=len(BIN); BIN.extend(np.ascontiguousarray(a).tobytes()); return [o,a.size,a.dtype.name]
sw=lambda a:np.stack([a[:,0],a[:,2],-a[:,1]],1).astype(np.float32); J=[]
for m,l in S.items():
    P,N,T,C_=[np.concatenate([q[i] for q in l]) for i in range(4)]; n=len(l); I=(np.arange(n)[:,None]*4+np.array([[0,1,2,0,2,3]])).ravel(); g=np.cross(P[1::4]-P[0::4],P[2::4]-P[0::4]); zle=(g*N[0::4]).sum(1)<0
    I=I.reshape(n,2,3); 
    if m!='lisc': I[zle]=I[zle][:,:,::-1]
    J.append(dict(cz='',m=m,p=dop(sw(P)),nr=dop(sw(N)),uv=dop(T.astype(np.float32)),kol=dop(C_.astype(np.float32)),i=dop(I.ravel().astype(np.int32))))
open(W+'ulica.bin','wb').write(BIN); json.dump(dict(siatki=J,auta=auta),open(W+'ulica.json','w')); print({j['m']:j['i'][1]//3 for j in J},len(BIN)/1e6)
