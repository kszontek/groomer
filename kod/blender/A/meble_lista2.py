# Meble 4+ : praca, magazyn, klienci, zwierzeta, ozdoby, swiatlo. Przod = +X, szerokosc = Y.
m('teddy_k','teddy',(1.0,.92,.80),r=1.,s=3.0,nor=1.1); m('teddy_z','teddy',(.20,.34,.30),r=1.,s=3.0,nor=1.1); m('len_s','len',(.62,.60,.56),r=1.,s=1.6); m('len_m','len',(.78,.42,.24),r=1.,s=1.6); m('len_g','len',(.16,.26,.33),r=1.,s=1.6); m('skora_b','skora',(1.05,.92,.80),r=1.,s=.8)
m('lisc_f',None,(.045,.13,.035),r=.32); m('szklo',None,(.30,.36,.36),r=.05,p=.93); m('woda',None,(.02,.12,.13),r=.05,p=.78); m('swieci_c',None,(1,1,1),r=.5); m('swieci_z',None,(1,1,1),r=.5); m('piasek',None,(.52,.42,.28),r=.95); m('kamien',None,(.22,.22,.21),r=.85); m('sznur','len',(.70,.52,.30),r=1.,s=6.,nor=1.6); m('ryba',None,(.85,.25,.03),r=.3); m('lisc_m',None,(.030,.115,.040),r=.30); m('lisc_w',None,(.10,.28,.05),r=.4); m('ceramika',None,(.74,.71,.66),r=.18); m('ceram_z',None,(.10,.20,.17),r=.2); m('obrazy','obrazy',r=.55,arm=False,nor=0,uv='wlasne'); m('stal_s','stal',(.50,.52,.55),r=1.,me=.85,s=1.4); m('grafit_m',None,(.05,.054,.058),r=.42); m('kremowy_m',None,(.72,.68,.60),r=.38)
def miek(a,b,mt,r=.05,pu=.02,seed=1,T=None,fala=.0,n=10):
    """miekka bryla (poduszka): zaokraglona, wybrzuszona"""
    a,b=np.minimum(a,b),np.maximum(a,b); s=b-a; c=(a+b)/2; bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); 
    for v in bm.verts: v.co=Vector(np.array(v.co)*s)
    bmesh.ops.bevel(bm,geom=bm.edges[:],offset=min(r,min(s)*.49),segments=5,profile=.5,affect='EDGES'); 
    for _ in range(3):
        e=[q for q in bm.edges if q.calc_length()>max(.05,max(s)/n)]
        if e: bmesh.ops.subdivide_edges(bm,edges=e,cuts=1,use_grid_fill=True)
    g=np.random.default_rng(seed); p1,p2,p3=g.uniform(0,6.3,3)
    for v in bm.verts:
        q=np.array(v.co)/(s/2); w=[max(0,1-abs(x)**2.4) for x in q]
        for i in range(3):
            j,k=[x for x in range(3) if x!=i]; f=pu*w[j]*w[k]*(1 if abs(q[i])>.5 else 0)*math.copysign(1,q[i]); v.co[i]+=f+fala*math.sin(v.co[j]*31+p1+i)*math.sin(v.co[k]*27+p2)*(abs(q[i])>.6)
    bm.transform((T or Matrix.Identity(4))@Matrix.Translation(c)); return zbm('mk',bm,mt,'m',gl=True)
def noga(x,y,z,mt='orzech',r0=.018,r1=.011,dx=0,dy=0): rur([(x,y,z),(x+dx,y+dy,.004)],[r0,r1],mt,seg=14); toc([(0,0),(r1*1.02,0),(r1*1.02,.005),(0,.005)],'guma',(x+dx,y+dy,0),seg=12)
def uchwyt(x,y,z,L=.12,pion=True,mt='mosiadz'):
    d=(0,0,L/2) if pion else (0,L/2,0); q=lambda s,e:(x+e,y+d[1]*s,z+d[2]*s); rur([q(-1,0),q(-1,.024),q(1,.024),q(1,0)],.0045,mt,seg=10)
class cz:
    def __init__(s,n): s.n=n
    def __enter__(s): s.st={g:len(l) for g,l in GR.items()}
    def __exit__(s,*a):
        for g,l in GR.items():
            for o in l[s.st.get(g,0):]: o['cz']=s.n
# ============ MAGAZYN / PRACA
with Meb('szafka',.90,.44,.88,'Oak cabinet','Szafka dębowa','Two doors, space for spares inside and on top.','Dwoje drzwiczek, zapas w środku i na blacie.',290,32,'Magazyn') as q:
    w,g=.45,.22
    P((-g,-w,.84),(g,w,.88),'dab_j',f=.005,obr=0); [P((-g,y*w-(y>0)*.02,.10),(g-.024,y*w+(y<0)*.02,.84),'dab_j',f=.003,obr=1) for y in(-1,1)]
    P((-g,-w+.02,.10),(g-.024,w-.02,.12),'dab_j',f=.002); P((-g,-w+.02,.10),(-g+.008,w-.02,.84),'dab_j',f=0); P((-g+.01,-w+.02,.47),(g-.04,w-.02,.488),'dab_j',f=.002); P((-g+.02,-.009,.12),(g-.03,.009,.84),'dab_j',f=.002,obr=1)
    P((-g+.03,-w+.03,.03),(g-.05,w-.03,.10),'czern_mat',f=.003); [noga(x*(g-.06),y*(w-.06),.05,'czern_mat',.016,.016) for x in(-1,1) for y in(-1,1)]
    for i,y in enumerate((-1,1)):
        with cz('d%d'%i):
            P((g-.022,min(y*(w-.002),y*.002),.104),(g-.002,max(y*(w-.002),y*.002),.836),'dab_j',f=.003,obr=1); uchwyt(g-.002,y*.05,.55,.16)
    q.dod['osie']={'d0':gd((g-.02,-w+.004,0)),'d1':gd((g-.02,w-.004,0))}; q.rzad(.04,.88,-.40,.40,5); q.rzad(-.10,.88,-.40,.40,5)
    for z in(.12,.488): q.rzad(.02,z,-.41,-.03,3); q.rzad(.02,z,.03,.41,3)
    q.k((-g,-w,.0),(g-.024,w,.12)); q.k((-g,-w,.84),(g,w,.88)); q.k((-g,-w,.1),(-g+.02,w,.84)); q.k((-g,-w,.1),(g,-w+.02,.84)); q.k((-g,w-.02,.1),(g,w,.84)); q.k((-g+.02,-w,.47),(g-.04,w,.488))
    q.o((0,-.30,.22),(0,.30,.22),.18); q.o((0,-.30,.62),(0,.30,.62),.19)
with Meb('wozek',.46,.36,.90,'Tool trolley','Wózek na przybory','Three trays on wheels, eight places.','Trzy tace na kółkach, osiem miejsc.',160,14,'Praca') as q:
    w,g=.23,.18
    for x in(-1,1):
        for y in(-1,1): rur([(x*(g-.014),y*(w-.014),.075),(x*(g-.014),y*(w-.014),.88)],.009,'kremowy_m',seg=12); toc([(0,-.012),(.030,-.012),(.034,-.006),(.034,.006),(.030,.012),(0,.012)],'guma',T=Matrix.Translation((x*(g-.014),y*(w-.014),.035))@Matrix.Rotation(math.pi/2,4,'X'),seg=24); P((x*(g-.014)-.012,y*(w-.014)-.017,.05),(x*(g-.014)+.012,y*(w-.014)+.017,.080),'stal_s',f=.004)
    for z in(.20,.50,.80):
        P((-g+.012,-w+.012,z-.004),(g-.012,w-.012,z),'kremowy_m',f=.001)
        for a,b in(((-g+.010,-w+.010),(g-.010,-w+.014)),((-g+.010,w-.014),(g-.010,w-.010)),((-g+.010,-w+.010),(-g+.014,w-.010)),((g-.014,-w+.010),(g-.010,w-.010))): P((*a,z-.004),(*b,z+.045),'kremowy_m',f=.0015)
        q.k((-g+.01,-w+.01,z-.004),(g-.01,w-.01,z)); q.rzad(.065 if z<.7 else 0,z,-.19,.19,4 if z<.7 else 0); 
        if z<.7: q.rzad(-.07,z,-.19,.19,0)
    rur([(-g+.014,-w+.014,.86),(-g-.0,-w+.014,.89),(-g,w-.014,.89),(-g+.014,w-.014,.86)],.010,'dab_j',seg=12); q.k((-g,-w,0),(-g+.02,w,.9)); q.o((0,-.08,.35),(0,.08,.35),.15)
with Meb('wieszak_recz',.70,.40,1.32,'Towel stand','Wieszak na ręczniki','Oak and steel stand for six folded or hung towels.','Stojak z dębu i stali na sześć ręczników.',120,8,'Praca') as q:
    w,g=.35,.20
    for y in(-1,1):
        P((-g,y*w-.012*(y+1),.0),(g,y*w-.012*(y-1),.03),'dab_j',f=.004); P((-.016,y*w-.012*(y+1),.03),(.016,y*w-.012*(y-1),1.30),'dab_j',f=.004,obr=1)
    for i,(z,x) in enumerate(((1.27,0),(1.05,.09),(.83,.16))): rur([(x,-w+.012,z),(x,w-.012,z)],.009,'stal_s',seg=14); [rur([(0,y*(w-.012),z),(x,y*(w-.012),z)],.008,'stal_s',seg=10) for y in(-1,1) if x]
    for i,(z,x,y,k_) in enumerate(((1.27,0,-.14,'rec_niebieski'),(1.05,.09,.12,'rec_szary'),(.83,.16,-.10,'rec_krem'))):
        bm=bmesh.new(); n=22; L=[.30,.26,.28][i]; prof=[(x-.013,z-L)]+[(x-.013,z-.02)]+[(x+.013*math.sin(t),z+.012*math.cos(t)) for t in np.linspace(-math.pi/2,math.pi/2,9)]+[(x+.013,z-.02),(x+.013,z-L*.5),(x+.014,z-L*.93)]; prof=[prof[0]]+[(prof[0][0],prof[0][1]+(prof[1][1]-prof[0][1])*t) for t in(.33,.66)]+prof[1:]
        V_=[[bm.verts.new((px_+.004*math.sin(j*.9+i)*min(1,(z-pz_)*8 if pz_<z else 0),y-.13+.26*j/n,pz_)) for px_,pz_ in prof] for j in range(n+1)]
        for j in range(n):
            for k in range(len(prof)-1): bm.faces.new([V_[j][k],V_[j][k+1],V_[j+1][k+1],V_[j+1][k]])
        bm2=bm.copy(); [f.normal_flip() for f in bm2.faces]; bm.normal_update()
        for v in bm.verts: v.co+=v.normal*.0035
        zbm('rc',bm,k_,'m',gl=True); zbm('rc',bm2,k_,'m',gl=True)
    P((-.17,-w+.024,.26),(.17,w-.024,.28),'dab_j',f=.004,obr=0); q.k((-.17,-w,.26),(.17,w,.28)); [q.sloty.append((0,y,.28,(.30,.28,.30),'reczniki')) for y in(-.165,.165)]; q.k((-g,-w,0),(g,-w+.024,1.3)); q.k((-g,w-.024,0),(g,w,1.3)); q.k((-.01,-w,1.26),(.01,w,1.28)); q.o((.05,-.25,.9),(.05,.25,.9),.13); q.o((0,-.25,.15),(0,.25,.15),.12)
def ramie(y,h0,h1,wys_=.0):
    rur([(-.24,y,h0-.10),(-.24,y,h1-.08)]+[(-.24+.08-.08*math.cos(t),y,h1-.08+.08*math.sin(t)) for t in np.linspace(0,math.pi/2,7)[1:]]+[(.10,y,h1)],.011,'chrom',seg=14); P((-.265,y-.022,h0-.06),(-.215,y+.022,h0-.01),'czern_mat',f=.005); rur([(-.215,y,h0-.035),(-.185,y,h0-.035)],.006,'chrom',seg=8); toc([(0,0),(.016,0),(.018,.006),(.016,.012),(0,.012)],'czern_mat',T=Matrix.Translation((-.185,y,h0-.035))@Matrix.Rotation(math.pi/2,4,'Y'),seg=16)
    n=22; pts=[(.085+.030*math.sin(t),y+.002,h1-.17-.055*(1-math.cos(t))) for t in np.linspace(0,2*math.pi,n+1)[:-1]]; rur([(.085,y,h1-.01),(.085,y,h1-.17)],.0035,'pl_turkus',seg=8); rur(pts,.0035,'pl_turkus',seg=8,zam=True); toc([(0,-.008),(.007,-.008),(.007,.008),(0,.008)],'chrom',(.085,y,h1-.165),seg=12)
with Meb('stol2',1.10,.62,1.62,'Second grooming table','Drugi stół do strzyżenia','Electric lift, ribbed mat and an arm with a loop.','Elektryczny podnośnik, ryflowana mata i ramię z pętlą.',980,62,'Praca',obs=.55) as q:
    w,g=.55,.30; z=.82
    plyta(-g,-w,g,w,z-.030,z-.006,.05,'grafit_m','m',.004); plyta(-g+.012,-w+.012,g-.012,w-.012,z-.006,z,.045,'mata','m',.002); rur([(x,y,z-.016) for x,y in((-g-.002,-w+.05),(-g-.002,w-.05))],.007,'stal_s',seg=10)
    for y in(-1,1):   # nozyce podnosnika
        P((-.23,y*.17-.014,.115),(.23,y*.17+.014,.155),'grafit_m',f=.003)
        for s in(-1,1):
            T=Matrix.Translation((0,y*(.17-.030*(s>0))+0,.455))@Matrix.Rotation(0,4,'X'); a=np.array([0,y*(.20 if s>0 else .165),.14]); 
    for s,yy in((1,.20),(-1,.165)):
        for y in(-1,1):
            p0=np.array([-.0,y*yy,.14]); rur([(0,y*yy-s*.0,.14+0),(0,y*yy,.14)],.001,'grafit_m',seg=4) if 0 else None
            L=.40; rur([(s*-.0+0,y*yy,.14),(0,y*yy,.141)],.001,'grafit_m',seg=4) if 0 else None
            rur([(-.20*s,y*yy,.150),(.20*s,y*yy,.765)],0,'stal_s',plask=(.006,.022),up=(0,1,0))
    for y in(-1,1): toc([(0,-.03),(.013,-.03),(.013,.03),(0,.03)],'czern_mat',T=Matrix.Translation((0,y*.18,.4575))@Matrix.Rotation(math.pi/2,4,'X'),seg=16); P((-.24,y*.18-.022,.755),(.24,y*.18+.022,.79),'grafit_m',f=.003)
    P((-.27,-.44,.03),(.27,.44,.07),'grafit_m',f=.012,seg=4); P((-.12,-.13,.07),(.12,.13,.135),'grafit_m',f=.012,seg=4); rur([(0,0,.12),(0,0,.45)],.030,'grafit_m',seg=24); rur([(0,0,.44),(0,0,.77)],.021,'chrom',seg=24)
    for x in(-1,1):
        for y in(-1,1): toc([(0,0),(.022,0),(.024,.006),(.010,.012),(.010,.032),(0,.032)],'guma',(x*.23,y*.40,0),seg=18)
    P((.30,-.12,.004),(.44,.12,.030),'czern_mat',f=.008,seg=3) if 0 else None; ramie(0,z,1.60); ramie_=0
    P((g-.004,.30,z-.060),(g+.004,.44,z-.032),'czern_mat',f=.003); [toc([(0,0),(.007,0),(.006,.003),(0,.003)],k_,T=Matrix.Translation((g+.004,yy,z-.046))@Matrix.Rotation(math.pi/2,4,'Y'),seg=14) for yy,k_ in((.34,'pl_zielen'),(.40,'pl_czerwien'))]
    q.k((-g,-w,z-.03),(g,w,z)); q.k((-.27,-.44,.03),(.27,.44,.135)); q.k((-.24,-.22,.13),(.24,.22,.79)); q.k((-.26,-.02,z),(-.22,.02,1.6)); q.o((0,-.40,z-.02),(0,.40,z-.02),.20); q.o((0,-.35,.10),(0,.35,.10),.16)
    q.dod['punkty']={'blat':[*gd((0,0,z)),0],'ja':[*gd((g+.42,0,0)),180],'petla':[*gd((.085,0,1.40)),0]}
with Meb('wanna2',1.45,.72,1.42,'Second dog tub','Druga wanna','Steel tub with a side door and a shower hose.','Stalowa wanna z drzwiczkami i wężem prysznicowym.',1450,78,'Praca',wymaga='lazienka',obs=.55) as q:
    w,g=.725,.36; z0,z1=.42,.90; t=.018
    def misa(r_,z,): return [(-g+r_[0],-w+r_[0]),(g-r_[0],-w+r_[0]),(g-r_[0],w-r_[0]),(-g+r_[0],w-r_[0])]
    P((-g+.02,-w+.02,z0-.02),(g-.02,w-.02,z0),'stal_s',f=.004); 
    for a,b in(((-g,-w),(g,-w+t)),((-g,w-t),(g,w)),((-g,-w),(-g+t,w)),((g-t,-w),(g,w))): P((*a,z0-.03),(*b,z1),'stal_s',f=.006,seg=3)
    rur([(-g+.009,-w+.009,z1),(g-.009,-w+.009,z1),(g-.009,w-.009,z1),(-g+.009,w-.009,z1)],.016,'chrom',seg=14,zam=True); P((-g+t,-w+t,z0),(g-t,w-t,z0+.006),'mata',f=.002)
    P((g-.001,-.62,z0+.02),(g+.010,-.16,z1-.03),'stal_s',f=.005); [rur([(g+.012,y,z0+.06),(g+.012,y,z0+.14)],.008,'chrom',seg=10) for y in(-.615,)]; rur([(g+.012,-.615,z1-.16),(g+.012,-.615,z1-.08)],.008,'chrom',seg=10); P((g+.008,-.20,.66),(g+.026,-.13,.69),'chrom',f=.004)
    toc([(0,z0+.0065),(.035,z0+.0065),(.038,z0+.009),(.030,z0+.0095),(0,z0+.008)],'chrom',(0,.45,0),seg=24)
    for x in(-1,1):
        for y in(-1,1): rur([(x*(g-.04),y*(w-.06),z0-.02),(x*(g-.04),y*(w-.06),.03)],.019,'stal_s',seg=16); toc([(0,0),(.026,0),(.026,.012),(.018,.03),(0,.03)],'guma',(x*(g-.04),y*(w-.06),0),seg=18)
        rur([(x*(g-.04),-w+.06,.16),(x*(g-.04),w-.06,.16)],.011,'stal_s',seg=12)
    for y in np.linspace(-w+.10,w-.10,9): rur([(-g+.04,y,.16),(g-.04,y,.16)],.006,'stal_s',seg=8)
    P((-g+.0,-w-.0,z1-.02),(-g+.012,w,1.36),'stal_s',f=.004); X=-g+.012; P((X,.10,1.05),(X+.035,.40,1.09),'chrom',f=.012,seg=4)
    for y,k_ in((.10,'pl_czerwien'),(.40,'pl_granat' if 'pl_granat' in M else 'pl_blekit')): toc([(0,0),(.022,0),(.026,.01),(.024,.035),(0,.038)],'chrom',T=Matrix.Translation((X+.03,y,1.07))@Matrix.Rotation(math.pi/2,4,'Y'),seg=22); toc([(0,.0385),(.008,.0385),(0,.040)],k_,T=Matrix.Translation((X+.03,y,1.07))@Matrix.Rotation(math.pi/2,4,'Y'),seg=14)
    waz=[(X+.03,.25,1.05)]+[(X+.05+.05*math.sin(a*.5),.25-a*.085,1.02-.42*math.sin(a/6.0*math.pi)**.8*.72) for a in np.linspace(.3,6.,20)]+[(X+.045,-.30,1.16),(X+.045,-.30,1.20)]; rur(waz,.0085,'chrom',seg=10); P((X,-.335,1.16),(X+.04,-.265,1.20),'chrom',f=.006); rur([(X+.045,-.30,1.19),(X+.050,-.30,1.27),(X+.075,-.30,1.325)],[.011,.013,.014],'czern_mat',seg=14); toc([(0,-.010),(.034,-.010),(.038,0),(.022,.022),(0,.026)],'chrom',T=Matrix.Translation((X+.09,-.30,1.335))@Matrix.Rotation(-2.2,4,'Y'),seg=24)
    q.k((-g,-w,z0-.02),(g,w,z0+.006)); q.k((-g,-w,z0),(g,-w+t,z1)); q.k((-g,w-t,z0),(g,w,z1)); q.k((-g,-w,z0),(-g+t,w,1.36)); q.k((g-t,-w,z0),(g,w,z1)); q.o((0,-.45,.62),(0,.45,.62),.28)
    P((-g+.012,.47,1.10),(-g+.13,.70,1.112),'stal_s',f=.002); rur([(-g+.012,.47,1.15),(-g+.13,.47,1.15),(-g+.13,.70,1.15),(-g+.012,.70,1.15)],.004,'chrom',seg=8); q.k((-g,.47,1.10),(-g+.13,.70,1.112)); q.sloty+=[(-g+.07,y,1.112,(.10,.10,.24),None) for y in(.53,.64)]
    q.dod['punkty']={'wanna':[*gd((0,0,z0+.006)),90],'ja':[*gd((g+.42,0,0)),180],'prysznic':[*gd((X+.09,-.30,1.335)),0],'odplyw':[*gd((0,.45,z0+.008)),0]}
with Meb('suszarka_st',.52,.52,1.42,'Stand dryer','Suszarka stojąca','Strong warm air on an adjustable arm, hands stay free.','Mocny ciepły nawiew na ramieniu, ręce zostają wolne.',540,16,'Praca') as q:
    for i in range(5):
        a=i*2*math.pi/5+.3; c,s=math.cos(a),math.sin(a); rur([(0,0,.10),(c*.10,s*.10,.095),(c*.235,s*.235,.062)],[.020,.016,.011],'grafit_m',seg=12); toc([(0,-.011),(.024,-.011),(.026,-.005),(.026,.005),(.024,.011),(0,.011)],'guma',T=Matrix.Translation((c*.235,s*.235,.027))@Matrix.Rotation(a,4,'Z')@Matrix.Rotation(math.pi/2,4,'X'),seg=20)
    rur([(0,0,.08),(0,0,.72)],.017,'chrom',seg=18); rur([(0,0,.70),(0,0,1.10)],.0125,'chrom',seg=16); toc([(0,0),(.026,0),(.028,.01),(.026,.045),(.019,.05),(0,.05)],'czern_mat',(0,0,.69),seg=20); rur([(.02,0,.715),(.055,0,.715)],.007,'czern_mat',seg=10)
    T=Matrix.Translation((-.02,0,1.22))@Matrix.Rotation(math.radians(78),4,'Y'); toc(zaokr([(0,-.15),(.075,-.15),(.112,-.12),(.118,-.02),(.112,.06),(.080,.12),(.052,.15),(.050,.24),(.046,.24),(.045,.15),(0,.13)],.012,3),'ceram_z',T=T,seg=40); toc([(.0505,.235),(.054,.235),(.054,.262),(.047,.262),(.047,.235)],'czern_mat',T=T,seg=32)
    for r_ in(.018,.036,.054,.068): toc([(r_,-.153),(r_+.006,-.153),(r_+.006,-.1495),(r_,-.1495)],'czern_mat',T=T,seg=30)
    toc([(0,.20),(.044,.20)],'czern_mat',T=T,seg=20); rur([(0,-.10,1.12),(0,-.128,1.19),(0,-.122,1.23)],.008,'chrom',seg=10); rur([(0,.10,1.12),(0,.128,1.19),(0,.122,1.23)],.008,'chrom',seg=10); rur([(0,-.10,1.12),(0,.10,1.12)],.009,'chrom',seg=10); P((-.075,-.03,1.325),(.02,.03,1.345),'czern_mat',f=.006); [toc([(0,0),(.010,0),(.009,.010),(0,.011)],k_,(-.05+i*.045,0,1.344),seg=14) for i,k_ in enumerate(('kremowy_m','pl_czerwien'))]
    rur([(-.10,.0,1.16),(-.16,.02,1.0),(-.12,.05,.6),(-.05,.05,.2),(-.18,.10,.02),(-.24,.16,.008)],.004,'guma',seg=8)
    q.k((-.2,-.2,.0),(.2,.2,.10)); q.k((-.02,-.02,.1),(.02,.02,1.1)); q.k((-.20,-.13,1.10),(.24,.13,1.35)); q.o((-.08,0,.05),(.08,0,.05),.16); q.o((0,0,.4),(0,0,1.0),.03); q.o((-.08,0,1.21),(.08,0,1.22),.11); q.dod['punkty']={'wylot':[*gd((.235,0,1.165)),0]}; q.dod['przy_scianie']=0
# ============ ZWIERZETA
with Meb('klatka_d',.98,.72,1.40,'Double kennel','Klatka piętrowa','Two roomy kennels with a wire door and a soft mat.','Dwa przestronne boksy z drzwiczkami i miękką matą.',620,46,'Zwierzeta',obs=.6) as q:
    w,g=.49,.36
    for z in(.06,.725,1.375): P((-g,-w,z-.0),(g,w,z+.022),'dab_j',f=.004,obr=0)
    for y in(-1,1): P((-g,y*w-.022*(y>0),.06),(g,y*w+.022*(y<0),1.397),'dab_j',f=.004,obr=1)
    P((-g,-w+.02,.06),(-g+.012,w-.02,1.39),'dab_j',f=0,obr=1); P((-g+.04,-w+.03,0),(g-.04,w-.03,.06),'czern_mat',f=.003)
    for i,z in enumerate((.082,.747)):
        miek((-g+.035,-w+.045,z),(g-.05,w-.045,z+.065),'teddy_k' if i else 'teddy_z',.032,.012,i+3); h=.63; X=g-.012
        with cz('d%d'%i):
            rur([(X,-w+.032,z+.012),(X,w-.032,z+.012),(X,w-.032,z+h-.012),(X,-w+.032,z+h-.012)],.0055,'czern_mat',seg=8,zam=True); [rur([(X,y,z+.012),(X,y,z+h-.012)],.0024,'czern_mat',seg=6,czapy=False) for y in np.linspace(-w+.032,w-.032,27)[1:-1]]; [rur([(X+.002,-w+.032,zz),(X+.002,w-.032,zz)],.003,'czern_mat',seg=6,czapy=False) for zz in(z+.22,z+.42)]; P((X-.004,w-.085,z+.29),(X+.014,w-.030,z+.345),'mosiadz',f=.004)
        q.k((-g,-w,z-.022),(g,w,z)); 
    q.k((-g,-w,1.375),(g,w,1.397)); q.k((-g,-w,0),(g,-w+.022,1.39)); q.k((-g,w-.022,0),(g,w,1.39)); q.k((-g,-w,0),(-g+.012,w,1.39))
    q.dod['osie']={'d0':gd((g-.012,-w+.032,0)),'d1':gd((g-.012,-w+.032,0))}; q.dod['punkty']={'boks0':[*gd((0,0,.147)),0],'boks1':[*gd((0,0,.812)),0],'ja':[*gd((g+.5,0,0)),180]}; q.rzad(0,1.397,-.40,.40,4,(.16,.16,.35)); q.o((0,-.30,.32),(0,.30,.32),.30); q.o((0,-.30,1.02),(0,.30,1.02),.30)
with Meb('legowisko',.86,.66,.24,'Dog bed','Legowisko','Round boucle bed for guests waiting their turn.','Miękkie legowisko dla czekających gości.',75,4,'Zwierzeta',pod=0) as q:
    pts=[(math.cos(t)*.255,math.sin(t)*.355,.105+.012*math.sin(3*t)) for t in np.linspace(0,2*math.pi,49)[:-1]]; rur(pts,.082,'teddy_k',seg=20,zam=True); bm=bmesh.new(); N=20; V_=[[bm.verts.new((math.cos(a)*.24*r/N,math.sin(a)*.34*r/N,.075+.030*math.cos(r/N*1.5)+.006*math.sin(a*5+r))) for a in np.linspace(0,2*math.pi,41)[:-1]] for r in range(1,N+1)]; c=bm.verts.new((0,0,.107)); 
    for i in range(40):
        bm.faces.new([c,V_[0][i],V_[0][(i+1)%40]])
        for r in range(N-1): bm.faces.new([V_[r][i],V_[r+1][i],V_[r+1][(i+1)%40],V_[r][(i+1)%40]])
    zbm('leg',bm,'teddy_z','m',gl=True); q.k((-.24,-.34,0),(.24,.34,.08)); [q.k(a,b) for a,b in(((-.33,-.43,0),(-.20,.43,.18)),((.20,-.43,0),(.33,.43,.15)),((-.33,-.43,0),(.33,-.30,.18)),((-.33,.30,0),(.33,.43,.18)))]; q.o((0,-.18,.05),(0,.18,.05),.20); q.dod['przy_scianie']=0
with Meb('drapak',.62,.52,1.52,'Cat tree','Drapak','Rope posts, a cave and a lookout for cats.','Słupki ze sznurka, domek i punkt widokowy dla kotów.',190,18,'Zwierzeta') as q:
    P((-.26,-.31,0),(.26,.31,.045),'teddy_k',f=.015,seg=3)
    def slup(x,y,z0,z1,r=.045):
        rur([(x,y,z0),(x,y,z1)],r-.004,'sznur',seg=20); n=int((z1-z0)/.0125); [toc([(r-.005,-.0055),(r,-.003),(r+.001,0),(r,.003),(r-.005,.0055)],'sznur',(x,y,z0+.008+i*.0125),seg=20) for i in range(0,n)]
    slup(-.12,.18,.045,1.02); slup(.12,-.18,.36,.68); slup(-.14,-.16,.70,1.40)
    P((-.23,-.30,.045),(.21,.05,.36),'teddy_z',f=.04,seg=5); toc([(0,0),(.085,0),(.09,.004),(0,.004)],'czarny',T=Matrix.Translation((.2095,-.125,.21))@Matrix.Rotation(math.pi/2,4,'Y'),seg=30); toc([(.082,.0),(.100,.0),(.100,.012),(.082,.012)],'teddy_k',T=Matrix.Translation((.208,-.125,.21))@Matrix.Rotation(math.pi/2,4,'Y'),seg=34)
    P((-.25,-.29,.68),(.24,.06,.715),'teddy_k',f=.014,seg=3); P((-.24,.02,1.02),(.10,.31,1.055),'teddy_k',f=.014,seg=3); toc(zaokr([(0,1.40),(.165,1.40),(.19,1.42),(.19,1.50),(.165,1.515),(.150,1.50),(.145,1.445),(0,1.435)],.012),'teddy_z',(-.08,-.12,0),seg=36)
    rur([(.18,.04,.68),(.185,.04,.55)],.0015,'czarny',seg=5); toc([(0,-.026),(.018,-.018),(.026,0),(.018,.018),(0,.026)],'pl_roz',(.185,.04,.525),seg=18)
    q.k((-.26,-.31,0),(.26,.31,.045)); q.k((-.23,-.30,.045),(.21,.05,.36)); q.k((-.25,-.29,.68),(.24,.06,.715)); q.k((-.24,.02,1.02),(.10,.31,1.055)); q.k((-.26,-.30,1.40),(.10,.07,1.5)); q.k((-.16,.14,0),(-.08,.22,1.02)); q.k((-.18,-.20,.7),(-.10,-.12,1.4)); q.o((0,-.12,.2),(0,-.10,.2),.20); q.o((0,-.12,.69),(0,-.12,.69),.17); q.o((-.07,.17,1.03),(-.07,.17,1.03),.15); q.o((-.08,-.12,1.45),(-.08,-.12,1.45),.17); q.o((0,-.1,.02),(0,.1,.02),.2); q.dod['punkty']={'gora':[*gd((-.08,-.12,1.44)),0],'polka':[*gd((-.04,-.12,.715)),0]}
# ============ KLIENCI
with Meb('kanapa',1.72,.84,.80,'Sofa','Kanapa','Two-seater in soft green boucle with oak legs.','Dwuosobowa, zielone boucle i dębowe nogi.',640,42,'Klienci',obs=.5) as q:
    w,g=.86,.42; T_='teddy_z'
    miek((-g+.06,-w+.10,.17),(g-.03,w-.10,.30),T_,.03,.004,1); [miek((-g+.20,y0,.285),(g,y1,.455),T_,.055,.022,2+i) for i,(y0,y1) in enumerate(((-w+.155,-.002),(.002,w-.155)))]
    for i,(y0,y1) in enumerate(((-w+.155,-.004),(.004,w-.155))): miek((-.11,y0,-.0),(.10,y1,.43),T_,.075,.035,5+i,Matrix.Translation((-g+.20,0,.385))@Matrix.Rotation(-.20,4,'Y'))
    miek((-g,-w+.08,.17),(-g+.14,w-.08,.72),T_,.055,.006,8); [miek((-g+.02,y*w-(y>0)*.17,.16),(g-.015,y*w+(y<0)*.17,.60),T_,.07,.012,9+y) for y in(-1,1)]
    miek((-.055,-.19,-.19),(.055,.19,.19),'len_m',.05,.045,20,Matrix.Translation((.02,-.49,.64))@Matrix.Rotation(-.32,4,'Y')@Matrix.Rotation(.10,4,'X')); miek((-.05,-.17,-.17),(.05,.17,.17),'len_s',.045,.04,21,Matrix.Translation((.03,.52,.62))@Matrix.Rotation(-.38,4,'Y')@Matrix.Rotation(-.16,4,'X'))
    [noga(x*(g-.09),y*(w-.12),.18,'dab_j',.021,.013,x*.025,y*.025) for x in(-1,1) for y in(-1,1)]
    q.k((-g,-w,.16),(g,w,.44)); q.k((-g,-w,.44),(-g+.24,w,.78)); q.k((-g,-w,.44),(g,-w+.17,.60)); q.k((-g,w-.17,.44),(g,w,.60)); q.o((0,-.55,.28),(0,.55,.28),.27); q.o((-.22,-.55,.55),(-.22,.55,.55),.17); q.dod['punkty']={'siad0':[*gd((.10,-.36,.455)),0],'siad1':[*gd((.10,.36,.455)),0]}
with Meb('fotel',.82,.80,.80,'Armchair','Fotel','Deep armchair in cream boucle.','Głęboki fotel w kremowym boucle.',330,22,'Klienci',obs=.5) as q:
    w,g=.41,.40; T_='teddy_k'; miek((-g+.05,-w+.08,.17),(g-.03,w-.08,.29),T_,.03,.004,1); miek((-g+.18,-w+.135,.275),(g,w-.135,.45),T_,.06,.025,2); miek((-.10,-w+.14,0),(.09,w-.14,.42),T_,.075,.035,5,Matrix.Translation((-g+.19,0,.375))@Matrix.Rotation(-.22,4,'Y')); miek((-g,-w+.06,.17),(-g+.13,w-.06,.70),T_,.055,.006,8); [miek((-g+.02,y*w-(y>0)*.15,.16),(g-.015,y*w+(y<0)*.15,.58),T_,.065,.012,9+y) for y in(-1,1)]
    [noga(x*(g-.09),y*(w-.10),.18,'orzech',.020,.012,x*.025,y*.025) for x in(-1,1) for y in(-1,1)]
    q.k((-g,-w,.16),(g,w,.43)); q.k((-g,-w,.43),(-g+.23,w,.77)); q.k((-g,-w,.43),(g,-w+.15,.58)); q.k((-g,w-.15,.43),(g,w,.58)); q.o((0,-.12,.28),(0,.12,.28),.28); q.o((-.22,-.15,.55),(-.22,.15,.55),.17); q.dod['punkty']={'siad0':[*gd((.10,0,.45)),0]}
with Meb('lawka',1.20,.38,.46,'Bench','Ławka','Oak bench with a leather pad.','Dębowa ławka ze skórzanym siedziskiem.',180,15,'Klienci',obs=.45) as q:
    w,g=.60,.19; P((-g,-w,.375),(g,w,.405),'dab_j',f=.006,obr=0); miek((-g+.015,-w+.02,.405),(g-.015,w-.02,.46),'skora_b',.022,.008,3)
    for y in(-1,1): [rur([(x*(g-.035),y*(w-.14),.375),(x*(g-.015),y*(w-.10),.006)],0,'czern_mat',plask=(.009,.018),up=(0,1,0)) for x in(-1,1)]; P((-g+.03,y*(w-.14)-.012,.355),(g-.03,y*(w-.14)+.012,.375),'czern_mat',f=.002); rur([(-g+.022,y*(w-.105),.06),(g-.022,y*(w-.105),.06)],.006,'czern_mat',seg=8)
    q.k((-g,-w,.37),(g,w,.45)); q.o((0,-.45,.40),(0,.45,.40),.12); q.dod['punkty']={'siad0':[*gd((.02,-.30,.46)),0],'siad1':[*gd((.02,.30,.46)),0]}
with Meb('stolik',.92,.52,.42,'Coffee table','Stolik kawowy','Rounded oak top, magazines included.','Zaokrąglony dębowy blat, w zestawie gazety.',150,12,'Klienci') as q:
    w,g=.46,.26; plyta(-g,-w,g,w,.385,.415,.20,'dab_j','m',.008); plyta(-g+.06,-w+.08,g-.06,w-.08,.155,.170,.13,'dab_j','m',.004); [noga(x*(g-.10),y*(w-.13),.385,'dab_j',.018,.012,x*.05,y*.06) for x in(-1,1) for y in(-1,1)]
    for i,(c_,r_) in enumerate((('pl_mieta',.12),('papier',-.10),('pl_roz',.05))): T=Matrix.Translation((.02,-.20,.416+i*.006))@Matrix.Rotation(r_,4,'Z'); P((-.105,-.14,0),(.105,.14,.0055),'papier',f=.001,T=T); P((-.105,-.14,.0053),(.105,.14,.0060),c_,f=0,T=T); P((-.09,-.11,.0059),(-.045,.11,.0063),'papier' if c_!='papier' else 'pl_granat' if 'pl_granat' in M else 'pl_blekit',f=0,T=T)
    toc(zaokr([(0,.415),(.040,.415),(.048,.45),(.050,.50),(.046,.50),(.042,.455),(0,.43)],.006),'ceram_z',(.05,.24,0),seg=28); 
    for i in range(16): a=i*2.399; r_=.030*math.sqrt(i/16); rur([(.05+r_*.4*math.cos(a),.24+r_*.4*math.sin(a),.44),(.05+r_*1.5*math.cos(a),.24+r_*1.5*math.sin(a),.525+.018*math.cos(i))],[.0055,.0015],'lisc_w',seg=6)
    q.k((-g,-w,.385),(g,w,.415)); q.sloty+=[(-.10,.02,.415,(.10,.10,.25),None),(.12,.02,.415,(.10,.10,.25),None)]; q.o((0,-.25,.39),(0,.25,.39),.14); q.dod['przy_scianie']=0
def dywan_(w,g,pas): 
    P((-g,-w,0),(g,w,.012),pas[0],f=.005,seg=3)
    for d,k_ in pas[1]: P((-g+d,-w+d,.0118),(g-d,w-d,.0118+.0006*(1+d*10)),k_,f=0)
with Meb('dywan',2.10,1.40,.014,'Woven rug','Dywan tkany','Flat weave in cream with green borders.','Płaski splot, krem z zielonym obramowaniem.',170,9,'Ozdoba',pod=1) as q:
    m('dyw_k','len',(.86,.80,.68),r=1.,s=5.,nor=1.8); m('dyw_z','len',(.10,.22,.19),r=1.,s=5.,nor=1.8); m('dyw_r','len',(.72,.36,.20),r=1.,s=5.,nor=1.8); w,g=1.05,.70
    dywan_(w,g-.03,('dyw_z',((.07,'dyw_k'),(.10,'dyw_z'),(.115,'dyw_k'),(.17,'dyw_r'),(.178,'dyw_k'))))
    for y in np.arange(-.72,.73,.24):
        for x in np.arange(-.34,.35,.17): T=Matrix.Translation((x,y+(.06 if round((x+.34)/.17)%2 else -.06),.0152))@Matrix.Rotation(math.pi/4,4,'Z'); P((-.022,-.022,-.001),(.022,.022,.0002),'dyw_z' if round((x+.34)/.17)%2 else 'dyw_r',f=0,T=T)
    for y in np.arange(-w+.012,w,.022): [rur([(x*(g-.032),y,.006),(x*(g-.012),y+.002*math.sin(y*90),.004),(x*(g+.012),y+.004*math.sin(y*57),.002)],.0028,'dyw_k',seg=5) for x in(-1,1)]
    q.dod['przy_scianie']=0
with Meb('dywan_o',1.60,1.60,.030,'Round boucle rug','Dywan okrągły','Thick and fluffy, dogs will love it.','Gruby i puszysty, psy go pokochają.',210,11,'Ozdoba',pod=1) as q:
    bm=bmesh.new(); N=26; K_=96; V_=[]
    for r in range(1,N+1):
        rr=.795*r/N; V_.append([bm.verts.new((math.cos(a)*rr,math.sin(a)*rr,(.024+.003*math.sin(rr*40+3*math.sin(a*3)))*min(1,(N-r)/1.2+.02)**.5+.001)) for a in np.linspace(0,2*math.pi,K_+1)[:-1]])
    c=bm.verts.new((0,0,.025))
    for i in range(K_):
        bm.faces.new([c,V_[0][i],V_[0][(i+1)%K_]]); [bm.faces.new([V_[r][i],V_[r+1][i],V_[r+1][(i+1)%K_],V_[r][(i+1)%K_]]) for r in range(N-1)]
    zbm('dy',bm,'teddy_k','m',gl=True); q.dod['przy_scianie']=0
with Meb('ekspres',.72,.54,1.40,'Coffee corner','Kącik kawowy','Espresso machine on an oak cabinet, clients wait happier.','Ekspres na dębowej szafce, klienci chętniej czekają.',690,45,'Klienci') as q:
    w,g=.36,.27; [P((-g,y*w-(y>0)*.02,.08),(g-.02,y*w+(y<0)*.02,.86),'orzech',f=.003,obr=1) for y in(-1,1)]; P((-g,-w,.86),(g,w,.90),'ceramika',f=.006); P((-g,-w+.02,.08),(g-.02,w-.02,.10),'orzech',f=0); P((-g,-w+.02,.08),(-g+.01,w-.02,.86),'orzech',f=0); P((-g+.03,-w+.03,0),(g-.05,w-.03,.08),'czern_mat',f=.002)
    P((-g+.02,-w+.02,.62),(g-.03,w-.02,.64),'orzech',f=0)
    for y0,y1 in((-w+.002,-.002),(.002,w-.002)): P((g-.018,y0,.084),(g,y1,.615),'orzech',f=.003,obr=1)
    P((g-.018,-w+.002,.622),(g,w-.002,.852),'orzech',f=.003,obr=0); uchwyt(g,-.045,.50); uchwyt(g,.045,.50); uchwyt(g,0,.735,.14,False)
    x0,x1,y0,y1=-.20,.17,-.29,.09; P((x0,y0,.92),(x1-.12,y1,1.30),'stal_s',f=.018,seg=4); P((x0,y0,.92),(x1,y1,.985),'stal_s',f=.012,seg=3); P((x0,y0,1.20),(x1-.02,y1,1.335),'stal_s',f=.018,seg=4); P((x1-.12,y0+.03,.984),(x1-.012,y1-.03,.989),'czern_mat',f=.002); [P((x1-.115,y,.989),(x1-.017,y+.008,.992),'chrom',f=0) for y in np.arange(y0+.04,y1-.04,.022)]
    toc([(0,0),(.034,0),(.034,.030),(.030,.034),(0,.034)],'chrom',(x1-.065,-.10,1.166),seg=26); toc([(0,0),(.031,0),(.031,.018),(0,.018)],'chrom',(x1-.065,-.10,1.146),seg=26); rur([(x1-.035,-.10,1.156),(x1+.075,-.10,1.150)],[.011,.013],'czern_mat',seg=14); rur([(x1-.03,.05,1.20),(x1-.005,.055,1.12),(x1-.012,.055,1.03)],.004,'chrom',seg=10)
    toc([(0,0),(.020,0),(.020,.004),(0,.004)],'ceramika',T=Matrix.Translation((x1-.019,-.10,1.27))@Matrix.Rotation(math.pi/2,4,'Y'),seg=26); rur([(x1-.014,-.10,1.27),(x1-.0135,-.092,1.284)],.0012,'pl_czerwien',seg=5); [toc([(0,0),(.013,0),(.012,.016),(0,.017)],'czern_mat',T=Matrix.Translation((x1-.021,y,1.27))@Matrix.Rotation(math.pi/2,4,'Y'),seg=20) for y in(-.21,.01)]; [noga(x,y,.925,'czern_mat',.012,.012) if 0 else toc([(0,.90),(.013,.90),(.013,.925),(0,.925)],'guma',(x,y,0),seg=14) for x in(x0+.03,x1-.03) for y in(y0+.03,y1-.03)]
    def kubek(x,y,z,mt='ceramika',r=.034): toc(zaokr([(0,z),(r*.62,z),(r,z+.045),(r*1.04,z+.062),(r*.96,z+.062),(r*.86,z+.03),(0,z+.012)],.005),mt,(x,y,0),seg=26); rur([(x,y+r*.9,z+.05),(x,y+r*1.55,z+.045),(x,y+r*1.45,z+.022),(x,y+r*.78,z+.02)],.0035,mt,seg=8)
    [kubek(-.10+i%2*.085,-.22+i//2*.085,1.336,'ceramika' if i%3 else 'ceram_z') for i in range(6)]; toc([(.030,.992),(.031,.992)],'ceramika',(x1-.065,-.10,0),seg=8) if 0 else kubek(x1-.065,-.10,.992); toc([(0,1.034),(.030,1.034)],'n_kawa',(x1-.065,-.10,0),seg=20)
    toc(zaokr([(0,.90),(.062,.90),(.068,.93),(.068,1.08),(.055,1.115),(.055,1.12),(0,1.12)],.01),'szklo',(-.05,.22,0),seg=30); toc([(0,.905),(.063,.905),(.064,.93),(.064,1.02),(0,1.03)],'n_kawa',(-.05,.22,0),seg=26); toc([(0,1.12),(.058,1.12),(.060,1.135),(.02,1.145),(.014,1.165),(0,1.17)],'dab_j',(-.05,.22,0),seg=26)
    q.k((-g,-w,0),(g,w,.90)); q.k((x0,y0,.9),(x1,y1,1.335)); q.o((0,-.15,.25),(0,.15,.25),.24); q.o((0,-.15,.66),(0,.15,.66),.24); q.o((-.03,-.17,1.12),(-.03,-.03,1.12),.16); q.sloty.append((.12,.22,.90,(.10,.10,.25),None)); q.dod['punkty']={'kubek':[*gd((x1-.065,-.10,.992)),0]}
with Meb('gablota',.92,.42,1.88,'Glass display case','Gablota','Lit glass shelves for 15 products to sell.','Podświetlone szklane półki na 15 kosmetyków.',470,52,'Klienci') as q:
    w,g=.46,.21; P((-g,-w,0),(g,w,.30),'orzech',f=.004,obr=0); P((-g,-w,1.80),(g,w,1.88),'orzech',f=.004,obr=0); P((-g,-w,.30),(-g+.014,w,1.80),'dab_j',f=0,obr=1); [P((x*g-.012*(x>0),y*w-.012*(y>0),.30),(x*g+.012*(x<0),y*w+.012*(y<0),1.80),'czern_mat',f=.001) for x in(-1,1) for y in(-1,1)]
    for z in(.72,1.10,1.48): P((-g+.016,-w+.014,z-.008),(g-.022,w-.014,z),'szklo',f=.001); P((g-.0225,-w+.014,z-.008),(g-.0215,w-.014,z),'pl_mieta',f=0); [P((-g+.014,y*(w-.016)-.004,z-.022),(g-.03,y*(w-.016)+.004,z-.008),'czern_mat',f=.001) for y in(-1,1)]
    for z in(.302,): q.rzad(0,z,-.41,.41,0)
    for z in(.72,1.10,1.48): q.rzad(0,z,-.42,.42,5)
    for y in(-1,1): P((-g+.014,y*(w-.004)-.003,.31),(g-.012,y*(w-.004)+.003,1.795),'szklo',f=0)
    for y0,y1 in((-w+.014,.006),(-.006,w-.014)): P((g-.009 if y0<-.1 else g-.004,y0,.31),(g-.004 if y0<-.1 else g+.001,y1,1.795),'szklo',f=0)
    P((g-.002,.030,1.02),(g+.012,.042,1.14),'mosiadz',f=.003); P((-g+.03,-w+.03,1.792),(-g+.045,w-.03,1.80),'swieci_c',f=0); P((g-.045,-w+.03,1.792),(g-.030,w-.03,1.80),'swieci_c',f=0)
    q.k((-g,-w,0),(g,w,.30)); q.k((-g,-w,.3),(-g+.014,w,1.88)); q.k((-g,-w,.3),(g,-w+.01,1.88)); q.k((-g,w-.01,.3),(g,w,1.88)); [q.k((-g,-w,z-.008),(g-.02,w,z)) for z in(.72,1.10,1.48)]; q.k((-g,-w,1.8),(g,w,1.88)); q.o((0,-.28,.15),(0,.28,.15),.18); q.dod['swiatla']=[[*gd((.02,0,1.60)),1,.86,.68,.55,1.5]]
# ============ OZDOBY
with Meb('akwarium',1.02,.42,1.32,'Aquarium','Akwarium','Planted tank with six goldfish; cats stare for hours.','Zarośnięte akwarium z sześcioma rybkami, koty patrzą godzinami.',520,95,'Ozdoba') as q:
    w,g=.51,.21; P((-g,-w,.06),(g,w,.72),'orzech',f=.004,obr=0); P((-g+.02,-w+.02,0),(g-.03,w-.02,.06),'czern_mat',f=.002); [P((g-.001,y0,.075),(g+.016,y1,.705),'orzech',f=.003,obr=1) for y0,y1 in((-w+.003,-.002),(.002,w-.003))]; uchwyt(g+.016,-.045,.42); uchwyt(g+.016,.045,.42)
    P((-g,-w,.72),(g,w,.735),'czern_mat',f=.002); z0,z1=.735,1.245; [P(a,b,'szklo',f=0) for a,b in(((-g+.002,-w+.004,z0),(-g+.010,w-.004,z1)),((g-.010,-w+.004,z0),(g-.002,w-.004,z1)),((-g+.01,-w+.004,z0),(g-.01,-w+.012,z1)),((-g+.01,w-.012,z0),(g-.01,w-.004,z1)))]
    P((-g+.011,-w+.013,z0+.02),(g-.011,w-.013,z1-.045),'woda',f=0); bm=bmesh.new(); n=26; H_=lambda y,x:z0+.040+.022*math.sin(y*6+1)+.010*math.sin(x*19+y*13); V_=[[bm.verts.new((-g+.012+(2*g-.024)*i/8,-w+.014+(2*w-.028)*j/n,H_(-w+2*w*j/n,-g+2*g*i/8))) for i in range(9)] for j in range(n+1)]; [bm.faces.new([V_[j][i],V_[j][i+1],V_[j+1][i+1],V_[j+1][i]]) for j in range(n) for i in range(8)]; zbm('ps',bm,'piasek','m',gl=True)
    P((-g+.012,-w+.014,z0),(g-.012,w-.014,z0+.02),'piasek',f=0)
    for y,x,s_ in((-.28,-.03,1.),(-.20,.05,.6),(.30,.0,.8),(.17,.06,.45)): bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=3,radius=.07*s_); rr=np.random.default_rng(int(100*(y+1))); ph=rr.uniform(0,6,3); [setattr(v,'co',Vector((v.co.x*(1+.25*math.sin(v.co.y*50+ph[0])),v.co.y*1.3*(1+.2*math.sin(v.co.z*45+ph[1])),v.co.z*.95*(1+.25*math.sin(v.co.x*40+ph[2]))))+Vector((x,y,z0+.06*s_+.03))) for v in bm.verts]; zbm('ka',bm,'kamien','m',gl=True)
    rr=np.random.default_rng(4)
    for y,x,h_,n_ in((-.40,-.06,.36,9),(-.10,-.09,.30,8),(.02,-.05,.38,9),(.40,-.05,.33,10),(.24,-.11,.40,7)):
        bm=bmesh.new()
        for i in range(n_):
            a=rr.uniform(0,6.3); L=h_*rr.uniform(.6,1); dx,dy=math.cos(a)*.035,math.sin(a)*.05; p0=np.array([x+dx*.3,y+dy*.3,z0+.035]); sd=np.array([-math.sin(a),math.cos(a),0])*.0075; pr=None
            for k in range(9):
                t=k/8; c_=p0+np.array([dx*t+.012*math.sin(t*7+i),dy*t+.012*math.cos(t*6+i),L*t]); wd=sd*(math.sin(math.pi*min(1,t*.9+.12))+.05); e=[bm.verts.new(c_-wd),bm.verts.new(c_+wd)]
                if pr: bm.faces.new([pr[0],pr[1],e[1],e[0]])
                pr=e
        zbm('li',bm,'lisc_w','m',gl=True)
    for i in range(6):
        with cz('ryba%d'%i):
            c_=np.array([rr.uniform(-.06,.10),-.38+.15*i,z0+.17+.23*rr.random()]); k_=1 if i%2 else -1; pts=[c_+np.array([0,k_*t,0]) for t in(-.030,-.022,-.008,.008,.020,.030)]; rur(pts,[.004,.010,.0135,.011,.006,.003],'ryba',seg=10); bm=bmesh.new(); p=lambda a,b:bm.verts.new(c_+np.array([0,k_*a,b])); f=[p(-.028+0*0,0)]
            tt=.030; f=[p(tt-.004,0),p(tt+.022,.016),p(tt+.014,0),p(tt+.022,-.016)]; bm.faces.new(f); f2=[p(-.010,.011),p(.004,.024),p(.012,.010)]; bm.faces.new(f2); b2=bm.copy(); [q_.normal_flip() for q_ in b2.faces]; zbm('og',bm,'ryba','m'); zbm('og',b2,'ryba','m'); q.dod.setdefault('osie',{})['ryba%d'%i]=gd(c_)
    P((-g-.002,-w-.002,z1),(g+.002,w+.002,1.32),'czern_mat',f=.005,seg=3); P((-.05,-w+.06,z1-.004),(.05,w-.06,z1+.001),'swieci_c',f=0); q.k((-g,-w,0),(g,w,1.32)); q.o((0,-.33,.20),(0,.33,.20),.19); q.o((0,-.33,.60),(0,.33,.60),.19); q.dod['swiatla']=[[*gd((.12,0,1.10)),.70,.92,1,.45,1.7]]
def monstera(px_,py_,pz_,n=13,s=1.):
    rr=np.random.default_rng(n)
    for i in range(n):
        a=i*2.399+rr.normal()*.25; L=rr.uniform(.45,.95)*s; na=rr.uniform(.35,.95); d=np.array([math.cos(a),math.sin(a),0]); pts=[np.array([px_,py_,pz_])+d*(.03+na*L*.75*t**1.4)+np.array([0,0,L*(t-.22*na*t**3)*1.05]) for t in np.linspace(0,1,8)]; rur(pts,[.007*s*(1-.5*t) for t in np.linspace(0,1,8)],'lodyga',seg=7)
        o=pts[-1]; R_=rr.uniform(.13,.21)*s; f=d*math.cos(.55)-np.array([0,0,1])*math.sin(.55)*rr.uniform(.6,1.2); f/=np.linalg.norm(f); sd=np.cross([0,0,1],d); sd/=np.linalg.norm(sd); up_=np.cross(f,sd); bm=bmesh.new(); K_=44; sr=[]; br=[]
        for j in range(K_+1):
            t=-math.pi+2*math.pi*j/K_; r=R_*(1.05-.35*abs(math.sin(t/2))**6+.25*(math.cos(t/2)**8)); wc=.0
            u=abs(t)
            if .5<u<2.6 and (j%5 in(0,)): wc=.52
            r*=1-wc; x=r*math.cos(t)+R_*.55; y=r*math.sin(t)*.95; z=-.35*(y*y)/R_-.18*x*x/R_
            br.append(bm.verts.new(o+f*(x-R_*.30)+sd*y+up_*z))
        for k in range(9): x=R_*(1.75*k/8-.28); sr.append(bm.verts.new(o+f*(x+R_*.0)+up_*(-.18*max(0,x)**2/R_-.004)))
        def naj(v): return min(range(9),key=lambda k:(sr[k].co-v.co).length)
        for j in range(K_):
            a0,b0=br[j],br[j+1]; k0,k1=naj(a0),naj(b0)
            try:
                if k0==k1: bm.faces.new([a0,b0,sr[k0]])
                else: bm.faces.new([a0,b0,sr[k1],sr[k0]])
            except ValueError: pass
        bm.normal_update(); [fc.normal_flip() for fc in bm.faces if fc.normal.dot(Vector(up_))<0]; zbm('mo',bm,'lisc_m','m',gl=True)
def donica_(x,y,r,h,mt): toc(zaokr([(0,.02),(r*.80,.02),(r,h*.35),(r,h*.96),(r*.97,h),(r*.90,h),(r*.88,h*.88),(0,h*.88)],.02),mt,(x,y,0),seg=44); toc([(0,h*.885),(r*.88,h*.885)],'ziemia',(x,y,0),seg=24); toc([(0,0),(r*.7,0),(r*.7,.022),(0,.022)],'czern_mat',(x,y,0),seg=28)
with Meb('monstera',.80,.80,1.25,'Monstera','Monstera','Big leaves in a ceramic pot.','Wielkie liście w ceramicznej donicy.',85,14,'Ozdoba') as q: donica_(0,0,.18,.34,'ceramika'); monstera(0,0,.30,15,.92); q.k((-.17,-.17,0),(.17,.17,.34)); q.o((0,0,.16),(0,0,.18),.17); q.o((0,0,.75),(0,0,.80),.24); q.dod['przy_scianie']=0
with Meb('fikus',.70,.70,1.65,'Ficus tree','Fikus','A small tree in a woven basket.','Małe drzewko w plecionym koszu.',95,13,'Ozdoba') as q:
    donica_(0,0,.17,.30,'wiklina'); [toc([(.170,z),(.176,z+.006),(.170,z+.012)],'wiklina',(0,0,0),seg=36) for z in np.arange(.10,.28,.018)]; fikus(0,0,.26,1.30,230); q.k((-.16,-.16,0),(.16,.16,.30)); q.o((0,0,.14),(0,0,.16),.16); q.o((0,0,1.0),(0,0,1.25),.26); q.dod['przy_scianie']=0
with Meb('kaktusy',.62,.20,.42,'Succulent shelf','Półka z sukulentami','Three little pots on an oak wall shelf.','Trzy małe doniczki na dębowej półce.',60,4,'Ozdoba',sciana=1,z0=1.45) as q:
    z0=1.45; P((-.10,-.31,z0),(.10,.31,z0+.022),'dab_j',f=.004,obr=0); [P((-.10,y-.010,z0-.09),(-.094,y+.010,z0),'mosiadz',f=.001) for y in(-.22,.22)]; [rur([(-.095,y,z0-.08),(.05,y,z0-.004)],.004,'mosiadz',seg=8) for y in(-.22,.22)]
    for i,(y,mt) in enumerate(((-.20,'ceramika'),(0,'ceram_z'),(.20,'donica'))): r=.052; toc(zaokr([(0,0),(r*.75,0),(r,.08),(r*.9,.08),(r*.88,.07),(0,.07)],.005),mt,(0,y,z0+.022),seg=28); toc([(0,.071),(r*.88,.071)],'ziemia',(0,y,z0+.022),seg=20)
    toc([(0,0),(.022,.004),(.034,.03),(.034,.09),(.024,.13),(0,.145)],'lisc_w',(0,-.20,z0+.09),seg=16); 
    for i in range(34): a=i*2.399; r_=.055*math.sqrt(i/34); rur([(r_*.35*math.cos(a),r_*.35*math.sin(a),z0+.095),(r_*1.2*math.cos(a),r_*1.2*math.sin(a),z0+.150-.75*r_)],[.008,.002],'lisc_w',seg=6)
    for i in range(12): a=i*2.399; L=.13+.03*math.sin(i*3); rur([(0,.20,z0+.09),(.02*math.cos(a),.20+.02*math.sin(a),z0+.09+L*.6),(.055*math.cos(a),.20+.055*math.sin(a),z0+.09+L)],[.007,.006,.001],'lisc_m',seg=6)
    q.k((-.10,-.31,z0),(.10,.31,z0+.10)); q.o((0,-.2,z0+.06),(0,.2,z0+.06),.05)
for i,(en,pl) in enumerate((('Print: Poodle','Plakat: pudel'),('Print: Scissors','Plakat: nożyczki'),('Print: Terrier','Plakat: terier'))):
    with Meb('obraz%d'%(i+1),.60,.032,.78,en,pl,'Framed print in oak.','Grafika w dębowej ramie.',45,2,'Ozdoba',sciana=1,z0=1.22) as q:
        w,g,z0,z1=.30,.016,1.22,2.0; 
        for a,b in(((-g,-w,z0),(g,-w+.022,z1)),((-g,w-.022,z0),(g,w,z1)),((-g,-w,z0),(g,w,z0+.022)),((-g,-w,z1-.022),(g,w,z1))): P(a,b,'dab_c' if i!=1 else 'czern_mat',f=.003)
        P((-g,-w+.02,z0+.02),(.002,w-.02,z1-.02),'papier',f=0); bm=bmesh.new(); u=bm.loops.layers.uv.new('UV'); a,b=w-.065,(z1-z0)/2-.075; zc=(z0+z1)/2; f=bm.faces.new([bm.verts.new((.0026,s_*a,zc+t_*b)) for s_,t_ in((-1,-1),(1,-1),(1,1),(-1,1))])
        for l,(s_,t_) in zip(f.loops,((0,0),(1,0),(1,1),(0,1))): l[u].uv=((i+.02+.96*s_)/3,t_)
        zbm('ob',bm,'obrazy','m'); q.k((-g,-w,z0),(g,w,z1))
with Meb('zegar',.36,.05,.36,'Wall clock','Zegar ścienny','Oak ring, brass hands.','Dębowy pierścień i mosiężne wskazówki.',50,2,'Ozdoba',sciana=1,z0=1.85) as q:
    T=Matrix.Translation((-.025,0,2.03))@Matrix.Rotation(math.pi/2,4,'Y'); toc(zaokr([(0,0),(.178,0),(.180,.036),(.160,.044),(.158,.020),(0,.020)],.005),'dab_j',T=T,seg=56); toc([(0,.0205),(.158,.0205)],'biel_mat',T=T,seg=48)
    for i in range(12): a=i*math.pi/6; P((-.0035 if i%3 else -.005,.128 if i%3 else .118,.0),(.0035 if i%3 else .005,.146,.002),'czern_mat',f=0,T=T@Matrix.Translation((0,0,.0205))@Matrix.Rotation(a,4,'Z'))
    for n_,L,b_ in(('godz',.085,.006),('min',.125,.004)):
        with cz(n_): P((-.001,-b_,2.03-.02),(.001,b_,2.03+L),'mosiadz',f=0,T=Matrix.Translation((.0005 if n_=='godz' else .0035,0,0)))
        q.dod.setdefault('osie',{})[n_]=gd((0,0,2.03))
    toc([(0,.020),(.010,.020),(.008,.032),(0,.034)],'mosiadz',T=T,seg=18); q.k((-.025,-.18,1.85),(.02,.18,2.21))
# ============ SWIATLO
with Meb('lampa_st',.44,.44,1.62,'Floor lamp','Lampa stojąca','Linen shade, warm light for the evening.','Lniany klosz, ciepłe światło na wieczór.',130,7,'Swiatlo') as q:
    m('swieci_k','len',(1.0,.86,.66),r=1.,s=2.5); toc(zaokr([(0,0),(.145,0),(.150,.012),(.140,.022),(.02,.030),(0,.030)],.004),'czern_mat',seg=40); rur([(0,0,.02),(0,0,1.50)],.010,'mosiadz',seg=14); toc([(0,1.42),(.018,1.42),(.018,1.47),(0,1.47)],'czern_mat',seg=16)
    toc([(.215,1.24),(.165,1.60)],'swieci_k',seg=48); toc([(.163,1.60),(.213,1.24)],'swieci_z',seg=48); [toc([(r_-.003,z-.004),(r_+.002,z-.004),(r_+.002,z+.004),(r_-.003,z+.004)],'mosiadz',seg=48) for r_,z in((.215,1.242),(.165,1.598))]; toc([(0,1.47),(.02,1.475),(.032,1.505),(.024,1.535),(0,1.545)],'swieci_z',seg=20); [rur([(0,0,1.59),(.163*math.cos(a),.163*math.sin(a),1.598)],.002,'mosiadz',seg=6) for a in(0,2.09,4.19)]; rur([(0,0,1.54),(0,0,1.595)],.003,'mosiadz',seg=8)
    q.k((-.14,-.14,0),(.14,.14,.03)); q.k((-.012,-.012,0),(.012,.012,1.5)); q.k((-.19,-.19,1.24),(.19,.19,1.6)); q.o((0,0,.0),(0,0,.01),.12); q.dod['przy_scianie']=0; q.dod['swiatla']=[[*gd((0,0,1.36)),1,.74,.46,1.5,3.6]]
with Meb('kinkiet',.18,.24,.30,'Wall lamp','Kinkiet','Brass arm with an opal globe.','Mosiężne ramię i mleczna kula.',85,2,'Swiatlo',sciana=1,z0=1.62) as q:
    T=Matrix.Translation((-.12,0,1.72))@Matrix.Rotation(math.pi/2,4,'Y'); toc(zaokr([(0,0),(.050,0),(.050,.012),(0,.018)],.004),'mosiadz',T=T,seg=32); rur([(-.11,0,1.72),(-.03,0,1.715),(.03,0,1.70),(.035,0,1.72),(.035,0,1.745)],.0065,'mosiadz',seg=12); toc([(0,1.742),(.030,1.742),(.034,1.758),(0,1.76)],'mosiadz',(.035,0,0),seg=24); toc([(0,1.755),(.035,1.757),(.062,1.785),(.074,1.83),(.062,1.875),(.035,1.898),(0,1.904)],'swieci_z',(.035,0,0),seg=32); q.k((-.12,-.075,1.65),(.11,.075,1.905)); q.dod['swiatla']=[[*gd((.06,0,1.83)),1,.76,.50,1.0,3.0]]
