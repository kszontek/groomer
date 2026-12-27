# Furgonetka kurierska i kontener -> dane/salon/kurier.json/.bin (format jak meble).  blender -b --factory-startup -P kurier.py [-- podglad]
# Uklad furgonetki: srodek na jezdni, przod = +X, dl. 5.4, szer. 2.0, wys. 2.48. Czesci: drzwiL drzwiP (os Z), kolo0..3 (os Y)
KOD=open('D:/gra/groomer_prace/A/blender/meble.py',encoding='utf8').read(); exec(KOD[:KOD.index("exec(open(A_+'meble_lista.py'")]); _l=open(A_+'meble_lista2.py',encoding='utf8').read(); exec(_l[_l.index('def miek('):_l.index('# ============ MAGAZYN / PRACA')])
m('lakier_b',None,(.60,.605,.60),r=.22); m('plastik',None,(.030,.031,.033),r=.62); m('szyba_a',None,(.012,.015,.017),r=.04); m('guma_o',None,(.018,.018,.019),r=.85); m('felga',None,(.42,.43,.44),r=.35,me=.6); m('wnetrze',None,(.42,.42,.41),r=.7); m('sklejka','oak',(.95,.85,.70),r=.8,s=.8,arm=False); m('reflektor',None,(.16,.17,.18),r=.05); m('soczewka',None,(.85,.88,.90),r=.08); m('cofania',None,(.70,.70,.68),r=.1); m('lampa_t',None,(.30,.008,.007),r=.10); m('kierunek',None,(.62,.20,.01),r=.12); m('tablica',None,(.80,.79,.72),r=.4); m('logo','u_logo',(.60,.605,.60),r=.22,arm=False,nor=0,uv='wlasne'); m('znaczek',None,(.60,.61,.62),r=.2); m('spod',None,(.02,.02,.02),r=.9); m('kont_z',None,(.035,.105,.055),r=.48); m('kont_c',None,(.022,.055,.032),r=.55); m('ocynk_k',None,(.40,.41,.42),r=.4,me=.6); m('nalep','u_logo',(1,1,1),r=.5,arm=False,nor=0,uv='wlasne'); m('tektura_k',None,(.50,.36,.22),r=.9); m('tasma_k',None,(.62,.47,.26),r=.35)
# tekstura u_logo: kurier_tex.py
NOWE=NOWE+('u_logo',)
def bmat_(n,_b=bmat):
    if M[n]['tex']=='u_logo' and n not in bpy.data.materials:
        a=bpy.data.materials.new(n); a.use_nodes=True; t=a.node_tree.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(A_+'tex/u_logo_kolor.png',check_existing=True); a.node_tree.links.new(t.outputs[0],a.node_tree.nodes['Principled BSDF'].inputs['Base Color']); return a
    return _b(n)
bmat=bmat_
# ---------------- bryla: przekroje wzdluz X
from numpy import interp
_X=np.linspace(-2.68,2.72,900)
def gl_(xs,ys,s): y=interp(_X,xs,ys); k=np.exp(-.5*(np.arange(-60,61)*(_X[1]-_X[0])/s)**2); k/=k.sum(); return np.convolve(np.pad(y,60,mode='edge'),k,'valid')
_H=gl_([-2.68,-2.60,-2.45,.85,1.12,2.00,2.10,2.52,2.63,2.70,2.72],[2.36,2.42,2.45,2.46,2.38,1.42,1.33,1.13,1.00,.70,.55],.030); _W=gl_([-2.68,-2.5,1.85,2.30,2.58,2.72],[.965,.99,.99,.955,.88,.74],.05); _R=gl_([-2.68,.9,1.3,2.0,2.72],[.17,.17,.09,.09,.13],.08)
Hx=lambda x:interp(x,_X,_H); Wx=lambda x:interp(x,_X,_W); Rx=lambda x:interp(x,_X,_R)
FZ=lambda z:interp(z,[.25,.45,.62,1.18,1.26,2.46],[.965,.985,1.,1.,.992,.895])
KX=(1.76,-1.62); KR_=.40; KZ=.345
def zb(x):
    z=.30+.05*max(0,(x-2.2)/.5)
    for k in KX:
        if abs(x-k)<KR_: z=max(z,KZ+math.sqrt(KR_**2-(x-k)**2))
    return z
def bok(x,z,s,off=0.): return Vector((x,s*(Wx(x)*FZ(z)+off),z))
def dach(x,y,off=0.): h=Hx(x); return Vector((x,y,h+.022*(1-(y/1.0)**2)+off))
def przekroj(x):
    h,r=Hx(x),Rx(x); z0=zb(x); zt=max(z0+.01,h-r); P_=[]
    zs=np.unique(np.concatenate([np.linspace(z0,zt,22)])); P_=[(Wx(x)*FZ(z),z) for z in zs]; w=Wx(x)*FZ(zt)
    for a in np.linspace(0,math.pi/2,9)[1:]: P_.append((w-r+r*math.cos(a),zt+(h+.022*(1-(w-r)**2)-zt)*math.sin(a)))
    P_+=[((w-r)*(1-t),h+.022*(1-((w-r)*(1-t))**2)) for t in np.linspace(0,1,8)[1:]]; return P_
def powl(P,mt,gl=True,uv=None,kat=None,kier=None):
    """siatka punktow PxQ"""
    bm=bmesh.new(); V=[[bm.verts.new(p) for p in r] for r in P]; u=bm.loops.layers.uv.new('UV') if uv is not None else None
    for i in range(len(P)-1):
        for j in range(len(P[0])-1):
            try: f=bm.faces.new([V[i][j],V[i+1][j],V[i+1][j+1],V[i][j+1]])
            except ValueError: continue
            if u:
                for l,(a,b) in zip(f.loops,((i,j),(i+1,j),(i+1,j+1),(i,j+1))): l[u].uv=uv[a][b]
    if kier is not None:
        bm.normal_update(); s=sum((f.normal*f.calc_area() for f in bm.faces),Vector())
        if s.dot(Vector(kier))<0: bmesh.ops.reverse_faces(bm,faces=bm.faces[:])
    return bm if mt is None else zbm('po',bm,mt,'m',gl=gl,kat=kat)
def tocb(pr,mt,T,seg=48):
    bm=bmesh.new(); W=[[bm.verts.new(T@Vector((r*math.cos(a),r*math.sin(a),z))) for a in np.arange(seg)*2*math.pi/seg] for r,z in pr]; [bm.faces.new([a[i],a[(i+1)%seg],b[(i+1)%seg],b[i]]) for a,b in zip(W,W[1:]) for i in range(seg)]; zbm('tb',bm,mt,'m',kat=35)
def odwroc(P): return [r[::-1] for r in P]
def lata(q,mt,s,off=.004,n=12,k=8,uv=None):
    """czworobok w (x,z) naniesiony na bok nadwozia: q = LD,PD,PG,LG"""
    q=[np.array(p,float) for p in q]; P=[[bok(*((q[0]*(1-a)+q[1]*a)*(1-b)+(q[3]*(1-a)+q[2]*a)*b),s,off) for b in np.linspace(0,1,k+1)] for a in np.linspace(0,1,n+1)]; U=None
    if uv: u0,v0,u1,v1=uv; U=[[((u0+(u1-u0)*a) if s<0 else (u1-(u1-u0)*a),v0+(v1-v0)*b) for b in np.linspace(0,1,k+1)] for a in np.linspace(0,1,n+1)]
    if s>0: P,U=odwroc(P),(odwroc(U) if U else None)
    return powl(P,mt,uv=U,kier=(0,s,0))
def spoina(pts,s,w=.006,off=.0025,mt='spod'):
    L=[np.array(p,float) for p in pts]
    for a,b in zip(L,L[1:]):
        d=(b-a)/np.linalg.norm(b-a); n=np.array([-d[1],d[0]])*w/2; k=max(2,int(np.linalg.norm(b-a)/.08)); P=[[bok(*(a+(b-a)*t+n*e),s,off) for e in(-1,1)] for t in np.linspace(0,1,k+1)]; powl(P,mt,kier=(0,s,0))
with Meb('_furgon',2.0,5.4,2.48,'Courier van','Furgonetka','','',0,1900,'Ozdoba') as q:
    xs=np.unique(np.concatenate([np.linspace(-2.66,2.72,130),np.linspace(2.45,2.72,26)]+[k+KR_*np.cos(np.linspace(0,math.pi,40)) for k in KX])); PR=[przekroj(x) for x in xs]
    for s in(-1,1): PP=[[Vector((x,s*y,z)) for y,z in r] for x,r in zip(xs,PR)]; powl(PP if s<0 else odwroc(PP),'lakier_b',kat=50,kier=(0,s,.3))
    # tylna rama i wnetrze ladowni
    r=przekroj(-2.66); wn=lambda y,z:(min(y,.86),min(max(z,.60),2.20)); 
    for s in(-1,1): PP=[[Vector((-2.66,s*y,z)) for y,z in r],[Vector((-2.655,s*wn(y,z)[0],wn(y,z)[1])) for y,z in r]]; powl(PP,'lakier_b',gl=False,kier=(-1,0,0))
    P((-2.66,-.90,.42),(-2.60,.90,.60),'lakier_b',f=.003)
    for a,b,c,d,mt in(((-2.655,-.86,.6),(.35,-.86,.6),(.35,-.86,2.2),(-2.655,-.86,2.2),'sklejka'),((.35,.86,.6),(-2.655,.86,.6),(-2.655,.86,2.2),(.35,.86,2.2),'sklejka'),((-2.655,.86,2.2),(.35,.86,2.2),(.35,-.86,2.2),(-2.655,-.86,2.2),'wnetrze'),((.35,-.86,.6),(.35,.86,.6),(.35,.86,2.2),(.35,-.86,2.2),'wnetrze'),((-2.655,-.86,.6),(-2.655,.86,.6),(.35,.86,.6),(.35,-.86,.6),'sklejka')):
        bm=bmesh.new(); f=bm.faces.new([bm.verts.new(v) for v in(a,b,c,d)]); f.normal_update(); ku=Vector((-1.1,0,1.4))-f.calc_center_median(); (f.normal_flip() if f.normal.dot(ku)<0 else None); zbm('wn',bm,mt,'m')
    for z in(1.0,1.55): [P((-2.60,s*.86-.012,z-.03),(.30,s*.86+.012,z+.03),'wnetrze',f=.004) for s in(-1,1)]
    for x in(-2.2,-1.4,-.6): [P((x-.02,s*.858-.015,.62),(x+.02,s*.858+.015,2.19),'wnetrze',f=.003) for s in(-1,1)]; P((x-.02,-.85,2.17),(x+.02,.85,2.20),'wnetrze',f=.003)
    P((-2.655,-.86,.598),(-2.60,.86,.612),'ocynk_k',f=.002)
    # kartony w glebi
    rr=np.random.default_rng(5)
    for x,y,z,a,b,h in((-.10,-.50,.60,.55,.62,.45),(-.10,.30,.60,.60,.70,.55),(-.06,-.48,1.05,.45,.50,.40),(-.10,.25,1.15,.50,.55,.42),(-.75,-.56,.60,.52,.48,.38),(-.72,.52,.60,.48,.56,.50),(-.74,-.54,.98,.42,.44,.36)):
        T=Matrix.Translation((x,y,z+h/2))@Matrix.Rotation(rr.normal()*.05,4,'Z'); P((-a/2,-b/2,-h/2),(a/2,b/2,h/2),'tektura_k',f=.006,T=T); P((-a/2-.001,-.03,-h/2+.02),(a/2+.001,.03,h/2+.001),'tasma_k',f=0,T=T); P((-a/2-.0015,b*.12,-.02),(-a/2,b*.40,.10),'papier',f=0,T=T)
    # szyby, uszczelki
    P_=[[dach(x,y*(Wx(x)*FZ(Hx(x)-Rx(x))-Rx(x)-.012),.004) for y in np.linspace(-1,1,17)] for x in np.linspace(1.20,1.985,14)]; powl(odwroc(P_) if (P_[1][0]-P_[0][0]).cross(P_[0][1]-P_[0][0]).z<0 else P_,'szyba_a')
    for s in(-1,1):
        o=[(.66,1.36),(1.80,1.36),(1.195,2.07),(.66,2.07)]; lata(o,'plastik',s,.0035); lata([(.70,1.395),(1.715,1.395),(1.185,2.035),(.70,2.035)],'szyba_a',s,.007)
        spoina([(.60,.44),(.60,2.12),(1.17,2.12),(1.90,1.30),(1.90,1.02)],s); spoina([(-.58,2.14),(-.58,.44)],s); spoina([(-.58,2.14),(.60,2.12)],s); spoina([(-.58,.44),(.60,.44)],s); spoina([(.60,.44),(1.32,.44)],s); lata([(-1.95,1.225),(-.60,1.225),(-.60,1.262),(-1.95,1.262)],'plastik',s,.006)
        lata([(-1.19,.33),(1.33,.33),(1.33,.50),(-1.19,.50)],'plastik',s,.010); lata([(-2.63,.40),(-2.06,.40),(-2.06,.50),(-2.63,.50)],'plastik',s,.010); lata([(-1.15,.70),(1.30,.70),(1.30,.755),(-1.15,.755)],'plastik',s,.012)
        lata([(-2.55,.86),(.42,.86),(.42,1.99),(-2.55,1.99)],'logo',s,.0045,24,14,uv=(0,.5,1,1))
        for x,z in((.74,1.18),(.44,1.18)): p=bok(x,z,s); P((x-.075,p.y-.012,z-.016),(x+.075,p.y+s*.026+.012*0,z+.016) if s>0 else (x+.075,p.y+.012,z+.016),'plastik',f=.007,seg=3) if s>0 else P((x-.075,p.y-.026,z-.016),(x+.075,p.y+.012,z+.016),'plastik',f=.007,seg=3)
        # nadkola i oslona
        for k in KX:
            A_r=[(k+KR_*math.cos(a),KZ+KR_*math.sin(a)) for a in np.linspace(-.1,math.pi+.1,30)]; rur([tuple(bok(x,max(z,.31),s,.004)) for x,z in A_r],.016,'plastik',seg=8); PP=[[Vector((x,s*(Wx(x)*FZ(z)-d),z)) for d in(-.0,.36)] for x,z in A_r]; powl(PP if s>0 else odwroc(PP),'spod',gl=True); P0=[[Vector((x,s*(Wx(k)-.36),max(.3,z*0+zz))) for zz in(KZ-.02,z)] for x,z in A_r]; powl(P0 if s>0 else odwroc(P0),'spod')
        # lusterka
        p=bok(1.60,1.44,s); rur([tuple(p),(1.60,s*1.09,1.45)],.022,'plastik',seg=10); miek((1.50,s*1.10-.085,1.36),(1.63,s*1.10+.085,1.66),'plastik',.045,.008,3); P((1.496,s*1.10-.068,1.395),(1.500,s*1.10+.068,1.63),'szyba_a',f=.001)
        # reflektory, kierunkowskazy, lampy tylne
        T=Matrix.Translation((2.565,s*.715,.865))@Matrix.Rotation(s*.40,4,'Z')@Matrix.Rotation(-.16,4,'Y'); miek((-.17,-.165,-.125),(.112,.165,.120),'plastik',.045,.0,4,T); miek((-.15,-.150,-.110),(.122,.150,.105),'reflektor',.040,.006,4,T); P((.0,-.135,-.094),(.126,.135,-.078),'znaczek',f=.003,T=T); tocb([(.070,0),(.070,.016),(.056,.018),(.054,.0)],'znaczek',T@Matrix.Translation((.118,-s*.050,.012))@Matrix.Rotation(math.pi/2,4,'Y'),28); toc([(0,0),(.056,0),(.052,.012),(0,.020)],'soczewka',T=T@Matrix.Translation((.118,-s*.050,.012))@Matrix.Rotation(math.pi/2,4,'Y'),seg=24); T2=T@Matrix.Translation((.02,s*.12,-.02)); P((.0,-.022,-.06),(.108,.026,.085),'kierunek',f=.015,seg=3,T=T2)
        for z0,z1,mt in((.98,1.26,'lampa_t'),(1.262,1.36,'kierunek'),(1.362,1.46,'cofania'),(1.462,1.62,'lampa_t')): y1=Wx(-2.66)*FZ(z0)+.006; P((-2.685,min(s*(y1-.115),s*y1),z0),(-2.575,max(s*(y1-.115),s*y1),z1),mt,f=.012,seg=3)
    # przod: zderzak, grill, znaczek, tablica
    miek((2.36,-.89,.27),(2.765,.89,.62),'plastik',.09,.02,5); P((2.60,-.56,.70),(2.722,.56,.925),'plastik',f=.03,seg=4); [P((2.70,-.52,z),(2.732,.52,z+.018),'znaczek',f=.005) for z in(.735,.79,.845)]; toc([(0,0),(.062,0),(.066,.008),(.060,.018),(0,.020)],'znaczek',T=Matrix.Translation((2.715,0,.955))@Matrix.Rotation(math.pi/2-.35,4,'Y'),seg=32); P((2.755,-.42,.335),(2.775,.42,.43),'spod',f=.01); [(tocb([(.066,0),(.066,.012),(.050,.014),(.048,.0)],'spod',Matrix.Translation((2.742,s*.66,.43))@Matrix.Rotation(math.pi/2,4,'Y'),24),toc([(0,0),(.049,0),(.045,.008),(0,.013)],'soczewka',T=Matrix.Translation((2.742,s*.66,.43))@Matrix.Rotation(math.pi/2,4,'Y'),seg=24)) for s in(-1,1)]; miek((2.40,-.875,.585),(2.735,.875,.665),'lakier_b',.03,.0,3); [powl([[dach(x,s*(y+e),.0028) for e in(-.0035,.0035)] for x,y in zip(np.linspace(2.06,2.60,24),.70-.10*np.linspace(0,1,24)**2)],'spod',kier=(0,0,1)) for s in(-1,1)]; powl([[dach(x,y,.0028) for y in np.linspace(-.60,.60,15)] for x in(2.597,2.604)],'spod',kier=(1,0,1))
    def tabl(x,s,z,y=0):
        bm=bmesh.new(); u=bm.loops.layers.uv.new('UV'); W_=.26; f=bm.faces.new([bm.verts.new((x,y+a*W_*s,z+b)) for a,b in((-1,-.057),(1,-.057),(1,.057),(-1,.057))]); [setattr(l[u],'uv',t_) for l,t_ in zip(f.loops,((.5,.375),(1,.375),(1,.5),(.5,.5)))]; zbm('tb',bm,'nalep','m'); P((x-s*.012 if s>0 else x+.001,y-W_-.008,z-.065),(x-.001 if s>0 else x+.012,y+W_+.008,z+.065),'plastik',f=.002)
    tabl(2.790,1,.50); [rur([(2.02,s*.10,1.425),(1.90,s*.45,1.56),(1.86,s*.62,1.61)],.006,'plastik',seg=6) for s in(1,)]; rur([(2.03,-.55,1.42),(1.87,-.22,1.60),(1.84,-.05,1.63)],.006,'plastik',seg=6); lataM=[[dach(x,y,.003) for y in np.linspace(-.80,.80,9)] for x in(2.005,2.035)]; powl(odwroc(lataM) if (lataM[1][0]-lataM[0][0]).cross(lataM[0][1]-lataM[0][0]).z<0 else lataM,'spod')
    # tylny zderzak ze stopniem, podwozie
    P((-2.79,-.93,.36),(-2.56,.93,.52),'plastik',f=.025,seg=4); [P((-2.775,y,.518),(-2.70,y+.10,.524),'spod',f=.002) for y in np.arange(-.80,.75,.135)]; P((-2.5,-.80,.26),(2.45,.80,.40),'spod',f=.02); [rur([(k,-.80,KZ),(k,.80,KZ)],.05,'spod',seg=10) for k in KX]; rur([(-2.70,.52,.30),(-2.3,.52,.29)],.028,'ocynk_k',seg=14)
    # drzwi tylne: skrzydla z profilem jak nadwozie
    for nz,s in(('drzwiL',1),('drzwiP',-1)):
        with cz(nz):
            zs=np.linspace(.565,2.265,14); wy=lambda z:Wx(-2.66)*FZ(z)-.052; X=-2.712
            PP=[[Vector((X-.010*math.sin(math.pi*t),s*(.006+(wy(z)-.006)*t),z)) for t in np.linspace(0,1,9)] for z in zs]; powl(PP,'lakier_b',kier=(-1,0,0))
            P2=[[Vector((X+.045,s*(.006+(wy(z)-.006)*t),z)) for t in np.linspace(0,1,5)] for z in zs]; powl(P2,'lakier_b',kier=(1,0,0))
            kr=[[ (0,z) for z in zs],[(1,z) for z in zs]]
            for t in(0,1): R_=[[Vector((x,s*(.006+(wy(z)-.006)*t),z)) for x in(X,X+.045)] for z in zs]; powl(R_,'lakier_b',gl=False,kier=(0,-s if t==0 else s,0))
            for z in(zs[0],zs[-1]): R_=[[Vector((x,s*(.006+(wy(z)-.006)*t),z)) for x in(X,X+.045)] for t in(0,.5,1)]; powl(R_,'lakier_b',gl=False,kier=(0,0,-1 if z==zs[0] else 1))
            y0,y1=.10,.74; P((X+.044,min(s*y0,s*y1),.70),(X+.056,max(s*y0,s*y1),1.32),'sklejka',f=.003); P((X+.044,min(s*y0,s*y1),1.42),(X+.056,max(s*y0,s*y1),2.10),'sklejka',f=.003)
            bm=bmesh.new(); u=bm.loops.layers.uv.new('UV'); yy=[s*.10,s*.80]; yy=yy if s<0 else yy[::-1]; ua=(0,.5); 
            f=bm.faces.new([bm.verts.new((X-.0128,a,b)) for a,b in((max(yy),1.30),(min(yy),1.30),(min(yy),2.0),(max(yy),2.0))]); [setattr(l[u],'uv',t_) for l,t_ in zip(f.loops,((0,0),(.5,0),(.5,.5),(0,.5)))]; zbm('lg',bm,'logo','m')
            for z in(.80,1.42,2.04): rur([(X+.004,s*(wy(z)+.012),z-.045),(X+.004,s*(wy(z)+.012),z+.045)],.014,'lakier_b',seg=12); 
            if s<0: P((X-.040,-.15,1.02),(X-.008,-.03,1.09),'plastik',f=.010,seg=3)
            rur([(X-.004,s*.035,.62),(X-.018,s*.035,.70),(X-.018,s*.035,2.12),(X-.004,s*.035,2.20)],.007,'ocynk_k',seg=8)
            if s>0: tabl(X-.012,-1,.86,.42)
        q.dod.setdefault('osie',{})[nz]=gd((-2.700,s*(Wx(-2.66)*FZ(1.2)-.040),0))
    # kola
    for i,(k,s) in enumerate((a,b) for a in KX for b in(1,-1)):
        with cz('kolo%d'%i):
            T=Matrix.Translation((k,s*.855,KZ))@Matrix.Rotation(-s*math.pi/2,4,'X'); toc([(.205,-.10),(.29,-.108),(.328,-.098),(.343,-.075),(.345,0),(.343,.075),(.328,.098),(.29,.108),(.232,.100),(.215,-.02),(0,-.02)],'guma_o',T=T,seg=56); tocb([(.236,.090),(.236,.106),(.222,.108),(.212,.095),(.206,.045),(.203,.02)],'felga',T); toc([(.205,.03),(.203,.012),(0,.012)],'spod',T=T,seg=40); toc([(0,.05),(.05,.052),(.062,.045),(.066,.02),(0,.02)],'felga',T=T,seg=28)
            for a in np.arange(10)*math.pi/5: c,sn=math.cos(a),math.sin(a); P((.060,-.020,.018),(.205,.020,.052),'felga',f=.008,T=T@Matrix.Rotation(a,4,'Z')); toc([(0,.0),(.0065,0),(.0065,.012),(0,.013)],'ocynk_k',T=T@Matrix.Translation((c*.040,sn*.040,.051)),seg=8) if a<3.2 or 1 else 0
            [P((.3445,-.004,-.085+j*.0425),(.3465,.004,-.045+j*.0425),'spod',f=0,T=T@Matrix.Rotation(b,4,'Z')) for b in np.arange(36)*math.pi/18 for j in range(4)]
        q.dod['osie']['kolo%d'%i]=gd((k,s*.855,KZ))
    q.k((-2.66,-.99,.30),(2.68,.99,.60)); q.k((.35,-.97,.6),(1.95,.97,2.42)); q.k((1.95,-.95,.6),(2.70,.95,1.30)); q.k((-2.66,-.99,.6),(.4,-.86,2.42)); q.k((-2.66,.86,.6),(.4,.99,2.42)); q.k((-2.66,-.95,2.20),(.4,.95,2.45)); q.k((-.45,-.86,.6),(.35,.86,1.6))
    q.dod['przy_scianie']=0; q.dod['punkty']={'karton':[*gd((-2.28,0,.612)),180],'stoi':[*gd((-3.42,0,0)),0],'kierowca':[*gd((1.10,1.45,0)),-90]}
with Meb('_kontener',1.36,1.06,1.42,'Waste container','Kontener','','',0,60,'Ozdoba') as q:
    w0,w1,g0,g1=.56,.64,.38,.47; z0,z1=.22,1.14
    def kor(z): t=(z-z0)/(z1-z0); return g0+(g1-g0)*t,w0+(w1-w0)*t
    zs=np.linspace(z0,z1,8)
    def rog(z,d=0.,n=7,r=.07): g,w=kor(z); g-=d; w-=d; return [(sx*(g-r)+r*math.cos(a),sy*(w-r)+r*math.sin(a),z) for sx,sy,a0 in((1,1,0),(-1,1,math.pi/2),(-1,-1,math.pi),(1,-1,1.5*math.pi)) for a in np.linspace(a0,a0+math.pi/2,n)]
    for d,odw in((0,0),(.02,1)): PP=[[Vector(p) for p in rog(z,d)+rog(z,d)[:1]] for z in zs]; powl(odwroc(PP) if not odw else PP,'kont_z',kat=50)
    bm=bmesh.new(); bm.faces.new([bm.verts.new(p) for p in rog(z0)][::-1]); zbm('dn',bm,'kont_z','m'); bm=bmesh.new(); bm.faces.new([bm.verts.new((x,y,z0+.02)) for x,y,z in rog(z0,.02)]); zbm('dn',bm,'kont_c','m'); rur([(*p[:2],z1) for p in rog(z1,-.012)],.020,'kont_z',seg=10,zam=True); rur([(*p[:2],z1-.06) for p in rog(z1,-.004)],.012,'kont_z',seg=8,zam=True)
    for s in(-1,1):
        for y in(-.36,-.12,.12,.36): P_=[[Vector((s*(kor(z)[0]+.012*(1 if 0<i<7 else 0)),y+e,z)) for e in(-.030,.030)] for i,z in enumerate(np.linspace(z0+.08,z1-.10,8))]; powl(P_ if s<0 else odwroc(P_),'kont_z',gl=False); [powl([[Vector((s*kor(z)[0],y+e,z)),Vector((s*(kor(z)[0]+.012*(1 if 0<i<7 else 0)),y+e,z))] for i,z in enumerate(np.linspace(z0+.08,z1-.10,8))] if (s*e>0) else odwroc([[Vector((s*kor(z)[0],y+e,z)),Vector((s*(kor(z)[0]+.012*(1 if 0<i<7 else 0)),y+e,z))] for i,z in enumerate(np.linspace(z0+.08,z1-.10,8))]),'kont_z',gl=False) for e in(-.030,.030)]
        y=s*(w1-.012); P((-.10,min(y,y+s*.05),z1-.20),(.10,max(y,y+s*.05),z1-.16),'kont_c',f=.01); rur([(0,s*(w1-.02),z1-.10),(0,s*(w1+.10),z1-.10)],.022,'ocynk_k',seg=14); toc([(0,0),(.030,0),(.030,.012),(0,.012)],'ocynk_k',T=Matrix.Translation((0,s*(w1+.10),z1-.10))@Matrix.Rotation(-s*math.pi/2,4,'X'),seg=18)
        for x in(-1,1):
            T=Matrix.Translation((x*(g0-.09),s*(w0-.10),.085))@Matrix.Rotation(math.pi/2,4,'X'); toc([(0,-.020),(.070,-.022),(.084,-.016),(.085,.016),(.070,.022),(0,.020)],'guma_o',T=T,seg=30); toc([(0,-.024),(.05,-.024),(.05,.024),(0,.024)],'ocynk_k',T=T,seg=20); [P((x*(g0-.09)-.022,s*(w0-.10)+e-.003,.07),(x*(g0-.09)+.022,s*(w0-.10)+e+.003,.20),'ocynk_k',f=.001) for e in(-.030,.030)]; P((x*(g0-.09)-.05,s*(w0-.10)-.05,.195),(x*(g0-.09)+.05,s*(w0-.10)+.05,.222),'ocynk_k',f=.004)
    rur([(g1+.012,-.42,z1-.05),(g1+.055,-.40,z1-.05),(g1+.055,.40,z1-.05),(g1+.012,.42,z1-.05)],.014,'kont_c',seg=10)
    bm=bmesh.new(); u=bm.loops.layers.uv.new('UV'); f=bm.faces.new([bm.verts.new((kor(z)[0]+.0165,y,z)) for y,z in((-.26,.52),(.26,.52),(.26,.86),(-.26,.86))]); [setattr(l[u],'uv',t_) for l,t_ in zip(f.loops,((.5,0),(1,0),(1,.375),(.5,.375)))]; zbm('na',bm,'nalep','m'); P((g0+.02,-.27,.51),(kor(.52)[0]+.012,.27,.87),'kont_c',f=.004)
    with cz('klapa'):
        P_=[[Vector((x,y,z1+.032+.20*math.sin(math.pi*min(1,max(0,(x+g1+.03)/(2*g1+.06))))**.55*(1-.10*(abs(y)/w1)**6))) for y in np.linspace(-w1-.03,w1+.03,25)] for x in np.linspace(-g1-.03,g1+.03,25)]; powl(odwroc(P_) if (P_[1][0]-P_[0][0]).cross(P_[0][1]-P_[0][0]).z<0 else P_,'kont_c'); P3=[[p-Vector((0,0,.014)) for p in r_] for r_ in P_]; powl(odwroc(P3) if (P3[1][0]-P3[0][0]).cross(P3[0][1]-P3[0][0]).z>0 else P3,'kont_c')
        for y in(-1,1): Q=[[P_[i][0 if y<0 else -1],Vector((P_[i][0].x,y*(w1+.03),z1+.005))] for i in range(25)]; powl(Q if y>0 else odwroc(Q),'kont_c',gl=False); Q=[[p+Vector((0,-y*.012,0)) for p in r_] for r_ in Q]; powl(odwroc(Q) if y>0 else Q,'kont_c',gl=False)
        [rur([(x*(g1+.03),-w1-.03,z1+.022),(x*(g1+.03),w1+.03,z1+.022)],.018,'kont_c',seg=10) for x in(-1,1)]; rur([(g1+.045,-.22,z1+.045),(g1+.095,-.20,z1+.05),(g1+.095,.20,z1+.05),(g1+.045,.22,z1+.045)],.012,'kont_c',seg=10); [P((-.17,y-.02,z1+.212),(.17,y+.02,z1+.243),'kont_c',f=.01) for y in(-.3,.3)]
    q.dod['osie']={'klapa':gd((-g1-.03,0,z1+.02))}; q.k((-g1,-w1,.10),(g1,-w1+.05,z1)); q.k((-g1,w1-.05,.1),(g1,w1,z1)); q.k((-g1,-w1,.1),(-g1+.05,w1,z1)); q.k((g1-.05,-w1,.1),(g1,w1,z1)); q.k((-g1,-w1,0),(g1,w1,.24)); q.dod['punkty']={'wrzut':[*gd((0,0,1.0)),0],'ja':[*gd((g1+.55,0,0)),180]}; q.dod['przy_scianie']=1
_e=KOD[KOD.index('# ---------------- eksport'):].replace("'meble.bin'","'kurier.bin'").replace("'meble.json'","'kurier.json'").replace("'MEBLE'","'KURIER'").replace('Vector(n)*.004','Vector(n)*.024'); exec(_e)
if 'podglad' in sys.argv:
    sc=bpy.context.scene; sc.render.engine='CYCLES'; pr=bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type='OPTIX'; pr.get_devices(); [setattr(d,'use',d.type!='CPU') for d in pr.devices]; sc.cycles.device='GPU'; sc.cycles.samples=48; sc.cycles.use_denoising=True; sc.view_settings.view_transform='AgX'
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; e=w.node_tree.nodes.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load('D:/gra/groomer/assets_src/urban_street_01.hdr'); w.node_tree.links.new(e.outputs[0],w.node_tree.nodes['Background'].inputs[0]); w.node_tree.nodes['Background'].inputs[1].default_value=1.2
    for o in MB['_kontener'].ob: o.location=(-1.2,3.2,0)
    for o in MB['_furgon'].ob:
        if o['cz'] in('drzwiL','drzwiP'): p=Vector((-2.70,(1 if o['cz']=='drzwiL' else -1)*(Wx(-2.66)*FZ(1.2)-.040),0)); o.matrix_world=Matrix.Translation(p)@Matrix.Rotation((-1 if o['cz']=='drzwiL' else 1)*1.75,4,'Z')@Matrix.Translation(-p)
    bpy.ops.mesh.primitive_plane_add(size=60); c=bpy.data.objects.new('kam',bpy.data.cameras.new('kam')); sc.collection.objects.link(c); sc.camera=c; c.data.lens=30; sc.render.resolution_x=1200; sc.render.resolution_y=700
    for i,(p,k,po) in enumerate((((5.8,-3.9,1.6),147,-4),((-6.2,2.4,1.7),-20,-6),((-3.6,6.0,1.7),-75,-9))): c.location=p; c.rotation_euler=(math.radians(90+po),0,math.radians(k-90)); sc.render.filepath=A_+'../pod/kf%d.png'%i; bpy.ops.render.render(write_still=True)
