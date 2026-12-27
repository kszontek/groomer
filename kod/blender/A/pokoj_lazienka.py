R=(-6.10,1.55,-2.46,5.60); H=2.85; x0,y0,x1,y1=R; KAM=[((-2.75,4.6,1.65),205,-10),((-5.7,2.0,1.65),40,-10)]
pla((x0,y0,0),(x1,y0,0),(x1,y1,0),(x0,y1,0),'podl_lupek',(-4,3,1)); pla((x0,y0,H),(x1,y0,H),(x1,y1,H),(x0,y1,H),'sufit',(-4,3,1))
OK=(1.25,2.80,1.72,2.38); sc4=(((x0,y0),(x0,y1),(1,0),[OK]),((x0,y0),(x1,y0),(0,1),[]),((x0,y1),(x1,y1),(0,-1),[]),((x1,y0),(x1,y1),(-1,0),[(2.60,3.60,0,2.12)]))
HK=2.02                                               # glazura: pionowe kafle, pas turkusowy, polka z listwy
for a,b,n,o in sc4:
    sciana_(a,b,n,H,'scia_tynk',o); L=(b[0]-a[0])+(b[1]-a[1])
    odc=[]; t=0
    for q in [w for w in o if w[2]<.1]: odc.append((t,q[0]-.085)); t=q[1]+.085
    odc.append((t,L))
    for t0,t1 in odc:
        for z0,z1,mt,g_ in((0,1.18,'kafel',.012),(1.18,1.30,'turkus_k',.0125),(1.30,HK,'kafel',.012)):
            kaw=[(t0,t1,z0,z1)]
            for w in o:
                if w[2]>.1 and w[3]>z0 and w[2]<z1:
                    nk=[]
                    for (p,q,r_,s_) in kaw: nk+=[(p,w[0]-.03,r_,s_),(w[1]+.03,q,r_,s_),(w[0]-.03,w[1]+.03,r_,w[2]-.03)]
                    kaw=[k for k in nk if k[1]-k[0]>.01 and k[3]-k[2]>.01]
            for p,q,r_,s_ in kaw:
                A3=np.array([a[0]+(b[0]>a[0])*p,a[1]+(b[1]>a[1])*p,r_]); B3=np.array([a[0]+(b[0]>a[0])*q+n[0]*g_,a[1]+(b[1]>a[1])*q+n[1]*g_,s_]); P(np.minimum(A3,B3),np.maximum(A3,B3),mt,f=.002,seg=1)
        A3=np.array([a[0]+(b[0]>a[0])*t0,a[1]+(b[1]>a[1])*t0,HK]); B3=np.array([a[0]+(b[0]>a[0])*t1+n[0]*.018,a[1]+(b[1]>a[1])*t1+n[1]*.018,HK+.012]); w=[q for q in o if q[2]>.1]
        for p,q in([(t0,w[0][0]-.03),(w[0][1]+.03,t1)] if w else [(t0,t1)]):
            A3=np.array([a[0]+(b[0]>a[0])*p,a[1]+(b[1]>a[1])*p,HK]); B3=np.array([a[0]+(b[0]>a[0])*q+n[0]*.018,a[1]+(b[1]>a[1])*q+n[1]*.018,HK+.012]); P(np.minimum(A3,B3),np.maximum(A3,B3),'chrom',f=.002)
okno_male(x0,y0+OK[0],y0+OK[1],OK[2],OK[3])
rama_otw(0,(-2.46,-2.30),4.15,5.15,2.12,.085,.026,.026,'bialy'); P((-2.47,4.17,-.004),(-2.28,5.13,.006),'stal_c',f=.002)
for y in(2.75,4.45): oprawa(-4.25,y,H,1.24,.13)
for x,y in((-5.55,2.1),(-5.55,5.05),(-2.95,2.1)): toc([(.055,H-.004),(.062,H-.006),(.062,H),(.055,H)],'chrom',(x,y,0),seg=28); toc([(0,H-.0035),(.055,H-.0035)],'lampa',(x,y,0),seg=24)
# grzejnik drabinkowy (sciana polnocna)
gx=-3.35; Y=y1-.075
for s in(-1,1): rur([(gx+s*.25,Y,.55),(gx+s*.25,Y,1.72)],.016,'chrom',seg=14); [rur([(gx+s*.25,Y,z),(gx+s*.25,y1-.012,z)],.009,'chrom',seg=10) for z in(.68,1.60)]
for i in range(15):
    if i in(5,10): continue
    rur([(gx-.25,Y-.004,.60+i*.077),(gx+.25,Y-.004,.60+i*.077)],.0105,'chrom',seg=12)
rur([(gx+.25,Y,.56),(gx+.25,Y,.44),(gx+.25,Y+.03,.40),(gx+.25,y1-.012,.40)],.009,'chrom',seg=10); toc([(0,-.028),(.020,-.026),(.022,.02),(0,.026)],'bialy',T=Matrix.Translation((gx+.25,Y-.03,.47))@Matrix.Rotation(math.pi/2,4,'X'),seg=20)
# odplyw liniowy
P((-4.75,3.45,-.002),(-3.75,3.55,.0035),'stal_c',f=.001); [P((-4.72+i*.0405,3.465,.003),(-4.705+i*.0405,3.535,.0042),'czarny',f=0) for i in range(24)]
# rury miedziane z zaworami (pod druga wanne) na scianie poludniowej, polka-listwa z haczykami, kratka
for i,x in enumerate((-4.70,-4.55)):
    rur([(x,y0+.035,H),(x,y0+.035,1.12)],.011,'miedz',seg=12); toc([(0,1.08),(.018,1.08),(.018,1.13),(.012,1.14),(0,1.14)],'chrom',(x,y0+.035,0),seg=14); rur([(x,y0+.035,1.10),(x,y0+.075,1.10)],.007,'chrom',seg=8); toc([(0,0),(.022,0),(.024,.006),(.022,.012),(0,.014)],'niebieski_z' if i else 'zawor',T=Matrix.Translation((x,y0+.075,1.10))@Matrix.Rotation(-math.pi/2,4,'X'),seg=20)
    for z in(1.55,2.15): P((x-.02,y0+.010,z-.01),(x+.02,y0+.05,z+.01),'ocynk',f=.002)
for (x,y,z) in((-5.2,y1,2.45),): P((x-.13,y-.018,z-.09),(x+.13,y,z+.09),'bialy',f=.006); [P((x-.11,y-.021,z-.07+i*.026),(x+.11,y-.017,z-.056+i*.026),'ciemnoszary',f=0) for i in range(6)]
P((x1-.024,3.86,1.40),(x1-.012,3.945,1.485),'bialy',f=.004); P((x1-.030,3.875,1.415),(x1-.02,3.93,1.47),'bialy',f=.003)
for y in(2.2,2.45,2.7,2.95,3.2): P((x1-.032,y-.02,1.50),(x1-.012,y+.02,1.58),'dab_l',f=.004); rur([(x1-.03,y,1.55),(x1-.07,y,1.545),(x1-.085,y,1.565),(x1-.085,y,1.58)],.006,'chrom',seg=10)
P((x1-.022,2.05,1.485),(x1-.012,3.35,1.595),'dab_l',f=.003)
kol((gx-.27,y1-.10,.4),(gx+.27,y1,1.75))
