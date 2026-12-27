# Narzedzia groomera, miotla, gniazdko i drzwiczki klatek.
#   blender -b --factory-startup -P narzedzia.py  -> web/dane/rekw.json + rekw.bin
# Uklad narzedzia = uklad chwytu dloni: poczatek w srodku chwytu, +X do przodu, +Z grzbiet dloni (strona robocza -Z).
# Narzedzia pistoletowe (suszarka, szampon, spray) maja os uchwytu wzdluz Y (+Y = strona kciuka = gora).
import bpy,bmesh,math,json,numpy as np
from mathutils import Vector,Matrix
from mathutils.bvhtree import BVHTree
W='D:/gra/groomer/web/dane/'; rng=np.random.default_rng(5); pi=math.pi
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
# ---------- materialy: kolor liniowy, chropowatosc, metal, przezroczystosc (p), tekstura
MAT=dict(
 drewno=dict(k=(1.75,1.62,1.45),r=.40,tex='oak',s=5.),stal=dict(k=(.72,.72,.72),r=.22,m=1),stal_m=dict(k=(.52,.52,.53),r=.36,m=1),chrom=dict(k=(.80,.80,.80),r=.09,m=1),
 czarny=dict(k=(.016,.0165,.018),r=.34),czarny_m=dict(k=(.014,.014,.015),r=.62),guma=dict(k=(.022,.022,.024),r=.72),szary=dict(k=(.13,.135,.14),r=.42),poducha=dict(k=(.33,.33,.32),r=.75),
 granat=dict(k=(.012,.028,.085),r=.27),fiolet=dict(k=(.062,.011,.125),r=.13),fiolet_c=dict(k=(.05,.012,.10),r=.3),niebieski=dict(k=(.010,.095,.42),r=.20),blekit=dict(k=(.02,.20,.62),r=.48),biel=dict(k=(.80,.80,.78),r=.30),
 plyn=dict(k=(.10,.52,.86),r=.08,p=.80),turkus=dict(k=(.03,.36,.40),r=.35),wlosie=dict(k=(.05,.22,.25),r=.8),druty=dict(k=(.075,.075,.08),r=.38,m=.7,sw=.35),krem=dict(k=(.66,.63,.56),r=.42,sw=.35),biel_s=dict(k=(.78,.77,.73),r=.35,sw=.3),czern_s=dict(k=(.02,.02,.022),r=.5,sw=.3),napis=dict(k=(.55,.56,.58),r=.5))
CZ={}                                                    # (narzedzie, czesc) -> lista obiektow
def ob(me,n,cz,mt,kat=40,bev=0,sub=0,seg=2):
    for x in me.polygons: x.use_smooth=True
    o=bpy.data.objects.new(n+cz,me); bpy.context.collection.objects.link(o)
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=seg; b.limit_method='ANGLE'; b.angle_limit=math.radians(35)
    if sub: s=o.modifiers.new('s','SUBSURF'); s.levels=sub
    dg=bpy.context.evaluated_depsgraph_get(); m2=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); bpy.data.objects.remove(o)
    for x in m2.polygons: x.use_smooth=True
    m2.set_sharp_from_angle(angle=math.radians(kat)); CZ.setdefault((n,cz),[]).append((m2,mt)); return m2
def siatka(V,F,n,cz,mt,**k):
    me=bpy.data.meshes.new('x'); me.from_pydata([tuple(map(float,v)) for v in V],[],[tuple(map(int,f)) for f in F]); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-7); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free(); return ob(me,n,cz,mt,**k)
def wst(t,xs,ys):                                        # gladka interpolacja (PCHIP uproszczony)
    xs,ys=np.array(xs,float),np.array(ys,float); i=np.clip(np.searchsorted(xs,t)-1,0,len(xs)-2); h=np.diff(xs); d=np.diff(ys)/h; m=np.concatenate([[d[0]],np.where(d[:-1]*d[1:]>0,2*d[:-1]*d[1:]/np.where(np.abs(d[:-1]+d[1:])<1e-12,1,d[:-1]+d[1:]),0),[d[-1]]]); s=(t-xs[i])/h[i]; return (2*s**3-3*s**2+1)*ys[i]+(s**3-2*s**2+s)*h[i]*m[i]+(-2*s**3+3*s**2)*ys[i+1]+(s**3-s**2)*h[i]*m[i+1]
def ciag(P,ra,rb,n,cz,mt,up=(0,0,1),e=2.,seg=28,czapy=True,zam=False,kat=45,**k):
    """przekroj superelipsa (ra w bok, rb wzdluz 'up') po krzywej P"""
    P=np.array(P,float); N=len(P); ra=np.broadcast_to(ra,N); rb=np.broadcast_to(rb,N); e_=np.broadcast_to(e,N); V=[];F=[]; u=np.array(up,float)
    for i in range(N):
        t=(P[(i+1)%N]-P[i-1]) if zam else P[min(i+1,N-1)]-P[max(i-1,0)]; t/=np.linalg.norm(t); z=u-t*(u@t); z/=np.linalg.norm(z); x=np.cross(z,t)
        for j in range(seg):
            a=(j+.5)*2*pi/seg; c,s=math.cos(a),math.sin(a); q=2/e_[i]; V.append(P[i]+x*ra[i]*math.copysign(abs(c)**q,c)+z*rb[i]*math.copysign(abs(s)**q,s))
        if up is None or N>60: u=z
    for i in range(N if zam else N-1):
        for j in range(seg): a,b=i*seg+j,i*seg+(j+1)%seg; c,d=((i+1)%N)*seg+j,((i+1)%N)*seg+(j+1)%seg; F.append((a,b,d,c))
    if czapy and not zam: F.append(range(seg)); F.append(range((N-1)*seg,N*seg))
    return siatka(V,F,n,cz,mt,kat=kat,**k)
def bryla(x0,x1,ks,n,cz,mt,os='x',N=40,e=2.5,zaok=.004,**k):
    """korpus z przekrojami ks=[(x,cy,cz,ry,rz)], konce zaokraglone promieniem zaok"""
    a=np.array(ks,float); t=np.unique(np.concatenate([x0+zaok*(1-np.cos(np.linspace(0,pi/2,6))),np.linspace(x0+zaok,x1-zaok,N),x1-zaok*(1-np.cos(np.linspace(0,pi/2,6)))])); C=[wst(t,a[:,0],a[:,i]) for i in range(1,5)]
    dk=np.minimum(t-x0,x1-t); zm=zaok-np.sqrt(np.maximum(0,zaok**2-np.maximum(0,zaok-dk)**2)); P=np.stack([t,C[0],C[1]],1); up=(0,0,1)
    if os=='y': P=np.stack([C[0],t,C[1]],1)              # os Y: cy=x srodka, ry=polosie po X
    return ciag(P,np.maximum(C[2]-zm,1e-4),np.maximum(C[3]-zm,1e-4),n,cz,mt,up=up,e=e,**k)
def tocz(pr,n,cz,mt,T=None,seg=36,kat=35,**k):          # os Z, profil [(r,z)]
    V=[];F=[]; T=T or Matrix(); 
    for r,z in pr:
        for j in range(seg): a=j*2*pi/seg; V.append(T@Vector((max(r,1e-5)*math.cos(a),max(r,1e-5)*math.sin(a),z)))
    for i in range(len(pr)-1):
        for j in range(seg): F.append((i*seg+j,i*seg+(j+1)%seg,(i+1)*seg+(j+1)%seg,(i+1)*seg+j))
    F+=[range(seg),range((len(pr)-1)*seg,len(pr)*seg)]; return siatka(V,F,n,cz,mt,kat=kat,**k)
def zao(pr,r=.003,n=4):
    o=[pr[0]]
    for i in range(1,len(pr)-1):
        a,b,c=map(np.array,(pr[i-1],pr[i],pr[i+1])); u,v=a-b,c-b; lu,lv=np.linalg.norm(u),np.linalg.norm(v); q=min(r,lu*.48,lv*.48); p0,p1=b+u/lu*q,b+v/lv*q
        for k in range(n+1): t=k/n; o.append(tuple((1-t)**2*p0+2*t*(1-t)*b+t*t*p1))
    return o+[pr[-1]]
def plyta(poly,z0,z1,n,cz,mt,bev=.001,T=None,seg=3,**k):   # wielokat XY wyciagniety po Z
    m=len(poly); T=T or Matrix(); V=[T@Vector((*p,z)) for z in(z0,z1) for p in poly]; F=[tuple(range(m))[::-1],tuple(range(m,2*m))]+[(i,(i+1)%m,m+(i+1)%m,m+i) for i in range(m)]; return siatka(V,F,n,cz,mt,bev=bev,seg=seg,**k)
def prost(cx,cy,a,b,r,m=6): return [(cx+sx*(a-r)+r*math.cos(q),cy+sy*(b-r)+r*math.sin(q)) for sx,sy,q0 in((1,1,0),(-1,1,pi/2),(-1,-1,pi),(1,-1,1.5*pi)) for q in q0+np.linspace(0,pi/2,m)]
def pud(a,b,n,cz,mt,bev=.001,T=None,seg=2): c=[(a[0],a[1]),(b[0],a[1]),(b[0],b[1]),(a[0],b[1])]; return plyta(c,a[2],b[2],n,cz,mt,bev,T,seg)
def krz(P,n=24):                                          # Catmull-Rom
    P=np.array(P,float); P=np.concatenate([[2*P[0]-P[1]],P,[2*P[-1]-P[-2]]]); o=[]
    for t in np.linspace(0,len(P)-3-1e-9,n): i=int(t); f=t-i; a,b,c,d=P[i:i+4]; o.append(.5*(2*b+(c-a)*f+(2*a-5*b+4*c-d)*f*f+(3*b-a-3*c+d)*f**3))
    return np.array(o)
def napis(tx,h,poz,n,cz,mt,rzut,rot=0,osy='z'):          # napis przylozony do powierzchni (rzut wzdluz -osy)
    c=bpy.data.curves.new('t','FONT'); c.body=tx; c.size=h; c.align_x='CENTER'; c.align_y='CENTER'; c.resolution_u=4; o=bpy.data.objects.new('t',c); bpy.context.collection.objects.link(o); dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); bpy.data.objects.remove(o); przyl(me,poz,rot,rzut,n,cz,mt,osy)
def przyl(me,poz,rot,rzut,n,cz,mt,osy):
    bv=BVHTree.FromPolygons([v.co for v in rzut.vertices],[p.vertices for p in rzut.polygons]); M={'z':Matrix(),'x':Matrix(((0,0,1),(0,1,0),(-1,0,0))),'-x':Matrix(((0,0,-1),(0,1,0),(1,0,0)))}[osy]; M=M.to_4x4(); d=(M@Vector((0,0,1,0))).xyz
    for v in me.vertices:
        p=Matrix.Translation(poz)@M@Matrix.Rotation(rot,4,'Z')@v.co; h=bv.ray_cast(p+d*.2,-d); v.co=(h[0]+d*.00018) if h[0] else p
    ob(me,n,cz,mt,kat=60)
def lapka(s,poz,n,cz,mt,rzut,osy):
    V=[];F=[]
    for cx,cy,rx,ry,a in((0,-.25,.42,.34,0),(-.62,.18,.17,.25,.35),(-.24,.55,.18,.27,.1),(.24,.55,.18,.27,-.1),(.62,.18,.17,.25,-.35)):
        b=len(V); V.append((cx*s,cy*s,0))
        for r_ in(.5,1):
            for j in range(24): q=j*pi/12; x,y=math.cos(q)*rx*r_,math.sin(q)*ry*r_; V.append(((cx+x*math.cos(a)-y*math.sin(a))*s,(cy+x*math.sin(a)+y*math.cos(a)+(.13*abs(x) if cx==0 and y<0 else 0)*-1)*s,0))
        for j in range(24): F.append((b,b+1+j,b+1+(j+1)%24)); F.append((b+1+j,b+25+j,b+25+(j+1)%24,b+1+(j+1)%24))
    me=bpy.data.meshes.new('l'); me.from_pydata(V,[],F); przyl(me,poz,0,rzut,n,cz,mt,osy)
RX=Matrix.Rotation(pi/2,4,'Y')                            # os Z -> X
RY=Matrix.Rotation(-pi/2,4,'X')                           # os Z -> Y
Tm=Matrix.Translation; PIW={}; CZUB={}; KAB={}
# ================= 1 SZCZOTKA =================
n='narz1'; hx=.112
bryla(-.066,.090,[(-.066,0,0,.0105,.0085),(-.045,0,0,.0150,.0118),(-.01,0,.001,.0128,.0108),(.025,0,.001,.0100,.0090),(.050,0,0,.0100,.0082),(.068,0,0,.0125,.0076),(.090,0,0,.0200,.0070)],n,'k','drewno',e=2.15,zaok=.006,N=50)
tocz([(.0032,-.001),(.0032,.026)],n,'k','czarny_m',Tm((-.052,0,-.013)),seg=20)
plyta(prost(hx,0,.0345,.0535,.011,8),-.0085,.0085,n,'k','drewno',bev=.005,seg=5)
plyta(prost(hx,0,.0275,.0465,.006,6),-.0105,-.0080,n,'k','stal_m',bev=.0008); plyta(prost(hx,0,.0255,.0445,.005,6),-.0118,-.0095,n,'k','poducha',bev=.0012)
V=[];F=[]
for i in range(16):
    for j in range(27):
        x=hx-.0232+i*.0031+(j%2)*.0015; y=-.0418+j*.00322; b=len(V); w=.00032
        for k,(dx,z) in enumerate(((0,-.0112),(0,-.0195),(-.0022,-.0262))): r=w*(1,1,.55)[k]; V+=[(x+dx+r,y,z),(x+dx,y+r,z),(x+dx-r,y,z),(x+dx,y-r,z)]
        for k in range(2):
            for q in range(4): a,c=b+k*4+q,b+k*4+(q+1)%4; F.append((a,c,c+4,a+4))
        F.append((b+8,b+9,b+10,b+11))
siatka(V,F,n,'k','stal',kat=80); CZUB[n]=(hx,0,-.024)
# ================= 2 MASZYNKA =================
n='narz2'
kor=bryla(-.088,.060,[(-.088,0,-.0010,.0165,.0135),(-.070,0,0,.0200,.0165),(-.030,0,.0010,.0196,.0165),(.010,0,.0016,.0198,.0160),(.035,0,.0005,.0222,.0158),(.050,0,-.0015,.0232,.0145),(.060,0,-.003,.0228,.0120)],n,'k','czarny',e=2.7,zaok=.006,N=54,seg=44)
ciag([(x,0,wst(x,[-.088,-.03,.01,.05,.06],[-.001,.001,.0016,-.0015,-.003])) for x in(.0378,.0384,.0396,.0402)],[.0222,.0229,.0229,.0222],[.0154,.0161,.0161,.0154],n,'k','stal_m',e=2.7,seg=44)
for s in(-1,1):                                           # gumowe boki z karbami
    for i in range(11): x=-.050+i*.0058; bryla(x-.0016,x+.0016,[(x-.002,s*.0192,-.001,.0014,.0085),(x+.002,s*.0192,-.001,.0014,.0085)],n,'k','guma',e=2.4,zaok=.0010,N=3,seg=16)
plyta(prost(-.006,0,.0225,.0088,.0088,10),.0145,.0178,n,'k','szary',bev=.0010); plyta(prost(-.006,0,.0165,.0055,.0055,8),.0170,.0181,n,'k','czarny_m',bev=.0004)
plyta(prost(.0,0,.0062,.0050,.002,5),.0176,.0212,n,'wlacznik','stal_m',bev=.0012)
for i in range(4): x=-.0037+i*.0025; pud((x-.0005,-.0044,.0208),(x+.0005,.0044,.0218),n,'wlacznik','szary',.0003)
napis('GROOMER PRO',.0052,(-.050,0,.02),n,'k','napis',kor,rot=0); napis('6000',.0042,(.0265,0,.02),n,'k','napis',kor,rot=0)
T=Tm((.060,0,-.0055))@Matrix.Rotation(.14,4,'Y')         # zespol ostrzy
pud((-.006,-.0215,-.0055),(.004,.0215,.0080),n,'k','czarny_m',.0015,T)
def grzebien(z0,z1,x0,x1,dl,il,pw,sz,cz,mt):
    P=[(x0,-sz),(x1,-sz)]; kr=2*sz/il
    for i in range(il): y=-sz+i*kr; P+=[(x1+dl*.86,y+kr*.12),(x1+dl,y+kr*.32),(x1+dl*.86,y+kr*(.12+pw*.75)),(x1,y+kr*(pw+.10)),(x1,y+kr*.97)]
    P+=[(x1,sz),(x0,sz)]
    m=len(P); V=[T@Vector((x,y,z if x<=x1+1e-6 else z*.35+z0*.65 if z==z1 else z)) for z in(z0,z1) for x,y in P]; siatka(V,[tuple(range(m))[::-1],tuple(range(m,2*m))]+[(i,(i+1)%m,m+(i+1)%m,m+i) for i in range(m)],n,cz,mt,kat=25)
grzebien(-.0062,-.0030,-.002,.0165,.0085,25,.55,.0232,'k','stal'); pud((-.001,-.0225,-.0032),(.0135,.0225,-.0018),n,'k','stal_m',.0004,T)
grzebien(-.0017,.0012,.003,.0150,.0062,16,.55,.0195,'ostrze','stal'); pud((.004,-.0165,.0010),(.0115,.0165,.0036),n,'ostrze','stal_m',.0008,T)
for s in(-1,1): tocz([(0,.0036),(.0026,.0036),(.0026,.0050),(.0020,.0056),(0,.0056)],n,'k','chrom',T@Tm((.0015,s*.0185,.0005)),seg=20)
for i in range(7): tocz(zao([(0,0),(.0062-.0004*i,0),(.0062-.0004*i,.0026),(0,.0026)],.0007,2),n,'k','guma',Tm((-.0885-.0036*i,0,-.001))@Matrix.Rotation(-pi/2,4,'Y'),seg=20)
tocz([(.0032,0),(.0028,.030)],n,'k','guma',Tm((-.086,0,-.001))@Matrix.Rotation(-pi/2,4,'Y'),seg=14); CZUB[n]=(.085,0,-.010); KAB[n]=(-.114,0,-.001)
# ================= 3 NOZYCZKI =================
n='narz3'; PX=.058
for s,cz in((1,'a'),(-1,'b')):
    z=.0013*s
    # ostrze: soczewkowy przekroj, krawedz tnaca przy osi
    t=np.linspace(0,1,26); x=PX-.006+t*.098; sz=.0062*(1-t**2.6)*(.86+.14*(1-t))+.0004; yo=-s*(.0010-.0012*t)+s*sz*.72*(-1)
    ciag(np.stack([x,yo,np.full(26,z)],1),sz,.00115*(1-.55*t),n,cz,'stal',e=1.55,seg=20,kat=30)
    # ramie do ucha
    y1=.0165*s; P=krz([(PX+.004,-s*.0035,z),(PX-.008,-s*.0012,z),(PX-.022,s*.0040,z*.8),(PX-.036,s*.0082,z*.5),(.0145,s*.0105,0)],26); ciag(P,np.linspace(.0062,.0030,26),np.linspace(.0015,.0025,26),n,cz,'stal',e=2.3,seg=20)
    R=[(-.0015+.0165*math.cos(q),y1+.0128*math.sin(q),0) for q in np.linspace(0,2*pi,49)[:-1]]; ciag(R,.0024,.0030,n,cz,'chrom',zam=True,e=2.2,seg=16); R=[(-.0015+.0142*math.cos(q),y1+.0105*math.sin(q),0) for q in np.linspace(0,2*pi,49)[:-1]]; ciag(R,.0012,.0032,n,cz,'czarny_m',zam=True,e=2.4,seg=12)
ciag(krz([(-.016,-.0205,0),(-.024,-.026,0),(-.034,-.028,.0005),(-.041,-.024,.001)],16),np.linspace(.0030,.0020,16),np.linspace(.0026,.0018,16),n,'b','chrom',e=2.,seg=14); tocz([(0,0),(.0026,.0004),(.0026,.0022),(0,.003)],n,'b','czarny_m',Tm((-.041,-.024,.0)),seg=14)
tocz([(0,-.0036),(.0036,-.0036),(.0040,-.0028),(.0040,.0028),(.0036,.0036),(0,.0036)],n,'a','chrom',Tm((PX,0,0)),seg=26); pud((-.0030,-.0004,.0033),(.0030,.0004,.0038),n,'a','czarny_m',0,Tm((PX,0,0))); PIW[n+':a']=PIW[n+':b']=((PX,0,0),(0,0,1)); CZUB[n]=(.150,0,0)
# ================= 4 SUSZARKA =================
n='narz4'; by=.088; Q=Tm((.0,by,0))@RX
tocz(zao([(0,-.072),(.020,-.072),(.034,-.066),(.0425,-.045),(.0425,-.010),(.036,.040),(.0305,.085),(.0290,.092),(.0262,.092),(.0250,.060),(0,.060)],.010,5),n,'k','fiolet',Q,seg=56); tocz([(.0425,-.046),(.0436,-.0445),(.0436,-.0415),(.0425,-.040)],n,'k','chrom',Q,seg=56)
tocz(zao([(.0305,.078),(.0322,.080),(.0318,.100),(.0295,.108),(.0270,.108),(.0255,.092)],.0015,3),n,'k','czarny',Q,seg=48)
# koncentrator: przejscie kolo -> szczelina
V=[];F=[]; sg=40; PR=[(.100,.0290,.0290),(.112,.0285,.0270),(.126,.0305,.0165),(.142,.0330,.0085),(.152,.0335,.0072),(.152,.0312,.0052),(.130,.0280,.0120),(.110,.0250,.0230)]
for x,a,b in PR:
    for j in range(sg): q=(j+.5)*2*pi/sg; c,s=math.cos(q),math.sin(q); e=2/(2+1.2*min(1,max(0,(x-.105)/.03))); V.append((x,by+b*math.copysign(abs(s)**e,s),a*math.copysign(abs(c)**e,c)))
for i in range(len(PR)-1):
    for j in range(sg): F.append((i*sg+j,i*sg+(j+1)%sg,(i+1)*sg+(j+1)%sg,(i+1)*sg+j))
siatka(V,F,n,'k','czarny',kat=40)
tocz(zao([(0,-.0725),(.031,-.0725),(.036,-.064),(.030,-.064)],.002,3),n,'k','czarny_m',Q,seg=48)           # tylna kratka
for r in(.006,.0115,.017,.0225,.028): ciag([(-.0735,by+r*math.sin(q),r*math.cos(q)) for q in np.linspace(0,2*pi,41)[:-1]],.0009,.0012,n,'k','szary',up=(1,0,0),zam=True,seg=8)
for q in np.arange(6)*pi/3: ciag([(-.0735,by+.003*math.sin(q),.003*math.cos(q)),(-.0735,by+.030*math.sin(q),.030*math.cos(q))],.0010,.0010,n,'k','szary',up=(1,0,0),seg=8)
rac=bryla(-.078,.062,[(-.078,-.016,0,.0130,.0115),(-.055,-.0135,0,.0165,.0145),(-.01,-.009,0,.0178,.0158),(.03,-.005,0,.0180,.0165),(.062,.002,0,.0245,.0185)],n,'k','fiolet',os='y',e=2.3,zaok=.005,N=44,seg=40)
for i in range(6): y=-.050+i*.007; ciag([(wst(y,[-.055,-.01,.03],[-.0135,-.009,-.005])-.0166+.001*math.sin(0),y,z) for z in np.linspace(-.009,.009,8)],.0011,.0016,n,'k','fiolet_c',up=(1,0,0),seg=8)
for y,mt,cz in((.036,'niebieski','k'),(.018,'czarny','wlacznik'),(-.002,'czarny','k')):           # przyciski z przodu uchwytu
    xx=wst(y,[-.055,-.01,.03,.062],[.0030,.0088,.0130,.0265])
    if mt=='niebieski': tocz(zao([(0,-.003),(.0046,-.003),(.0046,.0016),(0,.0022)],.001,3),n,cz,mt,Tm((xx+.0002,y,0))@RX,seg=24)
    else: plyta(prost(0,0,.0052,.0078,.003,5),-.003,.0020,n,cz,mt,.0010,Tm((xx-.0003,y,0))@Matrix.Rotation(-.09,4,'Z')@RX); pud((-.0036,-.0006,.0018),(.0036,.0006,.0027),n,cz,'szary',.0002,Tm((xx-.0003,y,0))@Matrix.Rotation(-.09,4,'Z')@RX)
for i in range(6): tocz(zao([(0,0),(.0078-.0006*i,0),(.0078-.0006*i,.0030),(0,.0030)],.0008,2),n,'k','guma',Tm((-.0162-.0002*i,-.0772-.0041*i,0))@Matrix.Rotation(pi/2,4,'X'),seg=22)
tocz([(.0040,0),(.0032,.032)],n,'k','guma',Tm((-.0165,-.075,0))@Matrix.Rotation(pi/2,4,'X'),seg=14); CZUB[n]=(.160,by,0); KAB[n]=(-.0175,-.106,0)
# ================= 5 SZAMPON =================
n='narz5'
but=tocz(zao([(0,-.088),(.0325,-.088),(.0350,-.082),(.0350,.044),(.0300,.060),(.0150,.068),(.0145,.076),(0,.076)],.010,6),n,'k','niebieski',RY,seg=64); lapka(.0205,(0,-.022,0),n,'k','biel',but,'x'); lapka(.0205,(0,-.022,0),n,'k','biel',but,'-x')
tocz(zao([(.0150,.066),(.0185,.066),(.0185,.084),(.0130,.088),(.0085,.0885),(.0085,.098),(.0055,.098)],.0012,3),n,'k','biel',RY,seg=48)
for i in range(30): q=i*pi/15; pud((.0180,-.0005,.068),(.0190,.0005,.082),n,'k','biel',0,RY@Matrix.Rotation(q,4,'Z'))
tocz([(.0040,.080),(.0040,.112)],n,'pompka','biel',RY,seg=18); tocz(zao([(0,.110),(.0105,.110),(.0105,.119),(.0085,.1215),(0,.1215)],.0015,3),n,'pompka','biel',RY,seg=32); ciag(krz([(0,.1165,0),(.018,.1168,0),(.036,.1150,0),(.0425,.1095,0),(.0430,.1060,0)],18),np.linspace(.0062,.0034,18),np.linspace(.0050,.0034,18),n,'pompka','biel',up=(0,0,1),e=2.2,seg=20); CZUB[n]=(.043,.103,0)
# ================= 6 SPRAY =================
n='narz6'
def butla6(mt,sk,y1):
    bryla(-.100,y1,[(-.100,-.002,0,.0320*sk,.0220*sk),(-.080,-.002,0,.0335*sk,.0230*sk),(-.045,-.003,0,.0330*sk,.0225*sk),(-.018,-.007,0,.0250*sk,.0195*sk),(.010,-.007,0,.0205*sk,.0175*sk),(.028,-.004,0,.0215*sk,.0175*sk),(.046,-.001,0,.0150*sk,.0145*sk),(.060,0,0,.0125*sk,.0125*sk)],n,'k',mt,os='y',e=2.35,zaok=.006,N=56,seg=48)
butla6('plyn',1.,.058); bryla(-.062,-.060,[(-.062,-.002,0,.0338,.0233),(-.060,-.002,0,.0338,.0233)],n,'k','plyn',os='y',e=2.35,zaok=.0008,N=3,seg=48)
tocz(zao([(.012,.052),(.0165,.052),(.0165,.068),(.0135,.071),(0,.071)],.0012,3),n,'k','biel',RY,seg=44)
for i in range(26): pud((.0160,-.0005,.054),(.0170,.0005,.066),n,'k','biel',0,RY@Matrix.Rotation(i*2*pi/26,4,'Z'))
V=ciag(krz([(-.034,.093,0),(-.024,.096,0),(-.004,.0965,0),(.018,.0935,0),(.032,.0905,0)],26),[wst(t,[0,.12,.45,.8,1],[.0085,.0118,.0122,.0095,.0085]) for t in np.linspace(0,1,26)],[wst(t,[0,.12,.45,.8,1],[.0085,.0128,.0135,.0110,.0095]) for t in np.linspace(0,1,26)],n,'k','biel',up=(0,1,0),e=2.6,seg=30)
bryla(.066,.090,[(.066,-.002,0,.0125,.0105),(.078,-.002,0,.0120,.0100),(.090,-.003,0,.0150,.0105)],n,'k','biel',os='y',e=2.6,zaok=.002,N=12,seg=30)
plyta(prost(0,0,.0092,.0092,.0018,4),0,.010,n,'k','niebieski',.0010,Tm((.0305,.0905,0))@RX); tocz([(0,.0095),(.0030,.0095),(.0026,.0122),(0,.0122)],n,'k','biel',Tm((.0305,.0905,0))@RX,seg=18)
ciag(krz([(.012,.084,0),(.0265,.076,0),(.0275,.060,0),(.0235,.046,0),(.0275,.034,0)],24),np.linspace(.0062,.0052,24),np.linspace(.0028,.0022,24),n,'spust','biel',up=(1,.2,0),e=2.6,seg=20); PIW[n+':spust']=((.012,.086,0),(0,0,1)); ciag([(-.002,.05,0),(-.003,.0,0),(-.008,-.045,0),(-.016,-.092,0)],.0016,.0016,n,'k','biel',up=(0,0,1),seg=8); CZUB[n]=(.044,.0905,0)
# ================= 7 OBCINACZ =================
n='narz7'; PX=.052
for s,cz in((1,'a'),(-1,'b')):
    z=.0016*s
    P=krz([(PX-.004,-s*.006,0),(PX-.020,s*.0065,0),(PX-.045,s*.0165,0),(PX-.075,s*.0215,0),(PX-.105,s*.0205,0),(PX-.122,s*.0165,0)],40); w=[wst(t,[0,.12,.5,.85,1],[.0055,.0072,.0088,.0078,.0048]) for t in np.linspace(0,1,40)]; ciag(P,w,[wst(t,[0,.12,.5,.85,1],[.0035,.0055,.0072,.0066,.0040]) for t in np.linspace(0,1,40)],n,cz,'czarny_m',e=2.4,seg=28)
    ciag(P[9:37]+np.array([0,s*.0033,0]),np.array(w[9:37])*(.74*np.sin(np.linspace(.35,pi-.35,28))**.35),[.0077*(.80+.2*math.sin(t*pi)) for t in np.linspace(0,1,28)],n,cz,'blekit',e=2.3,seg=26)
    for i in range(5): j=16+i*3; ciag([P[j]+np.array([0,s*(w[j]+.0009),zz]) for zz in(-.0045,0,.0045)],.0011,.0010,n,cz,'czarny_m',up=(0,1,0),seg=8)
    # szczeki: hak z ostrzem
    H=[(-.012,-.010),(.006,-.0115),(.020,-.013),(.034,-.0115),(.044,-.006),(.0475,.0005),(.0455,.0035),(.0405,.0010),(.034,-.0028),(.026,-.0040),(.018,-.0022),(.011,.0040),(.002,.0085),(-.010,.0075)]
    H=[(PX+x,s*y) for x,y in H]; H=krz(H+[H[0]],44)[:-1,:2]; plyta([tuple(q) for q in(H if s<0 else H[::-1])],z-.0016,z+.0016,n,cz,'stal',bev=.0007)
tocz(zao([(0,-.0050),(.0052,-.0050),(.0056,-.004),(.0056,.004),(.0052,.0050),(0,.0050)],.0006,2),n,'a','chrom',Tm((PX,0,0)),seg=30); pud((-.0042,-.0005,.0046),(.0042,.0005,.0052),n,'a','czarny_m',0,Tm((PX,0,0)))
ciag([(PX-.034+.0030*math.cos(q),-.0085+.017*q/(2*pi*6.5),.0030*math.sin(q)) for q in np.linspace(0,2*pi*6.5,120)],.0005,.0005,n,'k','stal_m',up=(1,0,0),seg=6); PIW[n+':a']=PIW[n+':b']=((PX,0,0),(0,0,1)); CZUB[n]=(PX+.036,0,0)
# ================= MIOTLA =================
n='miotla'
ciag([(x,0,0) for x in(-.38,-.375,.3,.90)],[.009,.0118,.0118,.0118],[.009,.0118,.0118,.0118],n,'k','turkus',seg=22); tocz(zao([(0,-.02),(.0145,-.02),(.0145,.10),(0,.10)],.004,3),n,'k','czarny_m',Tm((-.375,0,0))@RX,seg=22); tocz(zao([(.012,.86),(.017,.86),(.020,.90),(.022,.925),(0,.925)],.003,3),n,'k','czarny_m',RX,seg=24)
bryla(-.165,.165,[(-.165,.935,0,.017,.016),(-.1,.935,0,.019,.019),(.1,.935,0,.019,.019),(.165,.935,0,.017,.016)],n,'k','turkus',os='y',e=3.,zaok=.006,N=10,seg=30)
V=[];F=[]
for i in range(1500):
    y=rng.uniform(-.158,.158); z=rng.uniform(-.013,.013); L_=rng.uniform(.085,.100); sy,sz=y*.20+rng.normal()*.004,z*.9+rng.normal()*.004+.008; w=.0009; a=rng.uniform(0,6.28); d=np.array([0,math.cos(a),math.sin(a)])*w; b=len(V)
    for t in(0,.5,1): c=np.array([.948+L_*t,y+sy*t,z+sz*t*t]); e_=np.array([0,-d[2],d[1]]); V+=[c+d,c-d*.5+e_*.87,c-d*.5-e_*.87]
    for k in(0,3): F+=[(b+k+q,b+k+(q+1)%3,b+k+3+(q+1)%3,b+k+3+q) for q in range(3)]
    F.append((b+6,b+7,b+8))
siatka(V,F,n,'k','wlosie',kat=80); CZUB[n]=(1.04,0,0)
# ================= GNIAZDKO (na scianie Y=5.6; uklad wlasny: +Z od sciany) =================
n='gniazdo'
plyta(prost(0,0,.038,.058,.006,5),0,.0055,n,'k','biel_s',.0022)
for y in(-.020,.020): plyta(prost(0,y,.0165,.0145,.008,8),.004,.0068,n,'k','biel_s',.0008)
tocz([(0,.0055),(.003,.0055),(.0026,.0066),(0,.0066)],n,'k','stal_m',seg=16)
for y in(-.020,.020): plyta(prost(0,y,.0125,.0125,.006,6),.0068,.030,n,'k','czern_s',.003); tocz([(.0065,0),(.0050,.018)],n,'k','czern_s',Tm((0,y,.029)),seg=14)
# ================= DRZWICZKI KLATEK (uklad swiata, os obrotu Z) =================
def dk(n,x0,y0,y1,h,z0=.03,zaw=1):
    X=x0-.004; za,zb=z0,h-.012; ya,yb=y0+.008,y1-.008; ln=lambda a,b,r=.0021: ciag([a,b],r,r,n,'k','druty',up=(1,0,0) if a[0]==b[0] else (0,0,1),seg=6)
    R=[(X,y,z) for y,z in prost((ya+yb)/2,(za+zb)/2,(yb-ya)/2,(zb-za)/2,.02,5)]; ciag(R,.0032,.0032,n,'k','druty',up=(1,0,0),zam=True,seg=8)
    m=int((yb-ya)/.032)
    for i in range(1,m): y=ya+(yb-ya)*i/m; ln((X-.002,y,za),(X-.002,y,zb))
    for i in range(1,5): z=za+(zb-za)*i/5; ln((X+.002,ya,z),(X+.002,yb,z),.0028)
    yz=yb if zaw>0 else ya; yo=ya if zaw>0 else yb                                                   # zawiasy i zasuwka
    for z in(za+(zb-za)*.2,za+(zb-za)*.8): tocz([(.006,-.012),(.006,.012)],n,'k','druty',Tm((X,yz,z)),seg=12)
    zz=(za+zb)/2+.03; s=1 if zaw>0 else -1; pud((X-.010,min(yo,yo+s*.07),zz-.012),(X-.004,max(yo,yo+s*.07),zz+.012),n,'k','druty',.001); ciag([(X-.012,yo-s*.022,zz),(X-.012,yo+s*.055,zz)],.0038,.0038,n,'k','druty',up=(1,0,0),seg=10); ciag(krz([(X-.012,yo+s*.04,zz),(X-.024,yo+s*.042,zz-.004),(X-.028,yo+s*.043,zz-.022)],8),.0034,.0034,n,'k','druty',up=(0,1,0),seg=10)
    PIW[n+':k']=((X,yz,0),(0,0,1.*zaw))
dk('klatka0',7.48,3.02,3.78,.60); dk('klatka2',7.40,.72,1.50,.62); dk('klatka3',7.34,-.42,.56,.62)
n='klatka1'; X=7.503; Y0,Y1=1.925,2.395; R=[(X,2.16+y,z) for y,z in((-.228,.065),(-.232,.30),(-.200,.485),(-.150,.532),(.150,.532),(.200,.485),(.232,.30),(.228,.065))]; ciag(krz(R+[R[0]],60)[:-1],.0050,.0055,n,'k','krem',up=(1,0,0),zam=True,e=2.6,seg=12)
for i in range(1,13): y=-.228+i*.456/13; zt=.532 if abs(y)<.15 else .532-(abs(y)-.15)*1.0; ciag([(X-.002,2.16+y,.066),(X-.002,2.16+y,zt)],.0021,.0021,n,'k','druty',up=(1,0,0),seg=6)
for i in range(1,6): z=.065+i*.078; ciag([(X+.002,2.16-.231,z),(X+.002,2.16+.231,z)],.0024,.0024,n,'k','druty',up=(1,0,0),seg=6)
plyta(prost(-.185,.31,.030,.045,.010,5),0,.014,n,'k','krem',.003,Tm((X-.004,2.16,0))@Matrix(((0,0,-1),(1,0,0),(0,1,0))).to_4x4()); PIW[n+':k']=((X,2.392,0),(0,0,1))
# ================= AO + ZAPIS =================
BIN=bytearray(); SP=dict(mat=MAT,siatki=[],piwoty=PIW,czubek=CZUB,kabel=KAB)
def dop(a): a=np.ascontiguousarray(a); o=len(BIN); BIN.extend(a.tobytes()); BIN.extend(b'\0'*(-len(BIN)%4)); return [o,a.size,a.dtype.name]
K=np.array([(math.sqrt(1-((i+.5)/40))*math.cos(i*2.39996),math.sqrt(1-((i+.5)/40))*math.sin(i*2.39996),math.sqrt((i+.5)/40)) for i in range(40)])
for n in dict.fromkeys(k[0] for k in CZ):
    V=[];F=[]
    for (a,_),l in CZ.items():
        if a==n:
            for me,_m in l: b=len(V); V+=[v.co.copy() for v in me.vertices]; F+=[[b+i for i in p.vertices] for p in me.polygons]
    bv=BVHTree.FromPolygons(V,F); zas=.05 if n[:4] in('narz','gnia') else .02; gdr=0
    for (a,cz),l in CZ.items():
        if a!=n: continue
        G={}
        for me,mt in l:
            me.calc_loop_triangles(); vi=np.empty(len(me.loops),int); me.loops.foreach_get('vertex_index',vi); co=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',co); co=co.reshape(-1,3)[vi]; no=np.empty(len(vi)*3); me.corner_normals.foreach_get('vector',no); no=no.reshape(-1,3); t=np.empty(len(me.loop_triangles)*3,int); me.loop_triangles.foreach_get('loops',t); c,q=co[t],no[t]; G.setdefault(mt,[]).append((c,q))
        for mt,x in G.items():
            c=np.concatenate([y[0] for y in x]); q=np.concatenate([y[1] for y in x]); _,i,inv=np.unique(np.concatenate([np.round(c,6),np.round(q*60)/60],1),axis=0,return_index=True,return_inverse=True); c,q=c[i],q[i]; q/=np.maximum(np.linalg.norm(q,axis=1,keepdims=True),1e-9); ao=np.ones(len(c))
            if len(c)<60000 and mt not in('druty','wlosie','stal' if n=='narz1' else ''):
                for j in range(len(c)):
                    N=Vector(q[j]); u=N.orthogonal().normalized(); w=N.cross(u); p=Vector(c[j])+N*.0004; s=0
                    for k in K:
                        h=bv.ray_cast(p,u*k[0]+w*k[1]+N*k[2],zas)
                        if h[0] is not None: s+=1-h[3]/zas*.8
                    ao[j]=1-s/40
            if n=='narz1' and mt=='stal': ao=np.clip((-.0112-c[:,2])/.010,0,1)*.65+.35
            if mt=='wlosie': ao=np.clip((c[:,0]-.95)/.08,0,1)*.7+.3
            e=dict(n=n,cz=cz,m=mt,p=dop(c.astype(np.float32)),nr=dop((q*32767).astype(np.int16)),ao=dop((np.clip(ao,0,1)*255).astype(np.uint8)),i=dop(inv.ravel().astype(np.uint32)))
            if 'tex' in MAT[mt]: e['uv']=dop((np.stack([c[:,1]*1.1+c[:,2]*.6,c[:,0]*.35],1)*MAT[mt]['s']).astype(np.float32))
            SP['siatki'].append(e); gdr+=len(inv)//3
    print('REKW',n,gdr)
open(W+'rekw.bin','wb').write(BIN); json.dump(SP,open(W+'rekw.json','w')); print('ZAPIS',len(BIN)/1e6)
