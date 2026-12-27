R=(4.30,-6.90,8.45,-2.86); H=2.95; x0,y0,x1,y1=R; KAM=[((7.9,-3.2,1.65),225,-9),((4.7,-6.4,1.65),52,-8)]
pla((x0,y0,0),(x1,y0,0),(x1,y1,0),(x0,y1,0),'podl_deski',(6,-5,1)); pla((x0,y0,H),(x1,y0,H),(x1,y1,H),(x0,y1,H),'sufit',(6,-5,1))
W0,W1=.60,3.45; ZP=.52; OK=(W0,W1,ZP,2.55); XO=x1
sciana_((x0,y0),(x0,y1),(1,0),H,'scia_tynk'); sciana_((x0,y0),(x1,y0),(0,1),H,'scia_tynk'); sciana_((x0,y1),(x1,y1),(0,-1),H,'scia_tynk',[(2.80,3.95,0,2.30)]); sciana_((x1,y0),(x1,y1),(-1,0),H,'scia_tynk',[OK])
# witryna: gleboki parapet do siedzenia, rama jak w salonie
a,b=y0+W0,y0+W1; GL=.28
P((XO-.05,a-.04,ZP-.04),(XO+GL,b+.04,ZP),'dab_l',f=.006)
pla((XO,a,2.55),(XO+GL,a,2.55),(XO+GL,b,2.55),(XO,b,2.55),'scia_tynk',(XO,(a+b)/2,1)); [pla((XO,y,ZP),(XO+GL,y,ZP),(XO+GL,y,2.55),(XO,y,2.55),'scia_tynk',(XO+.1,(a+b)/2,1)) for y in(a,b)]
for y in(a+.035,(a+b)/2,b-.035): P((XO+.10,y-.035,ZP),(XO+.19,y+.035,2.55),'rama',f=.004)
for z in(ZP+.035,2.515): P((XO+.11,a,z-.035),(XO+.18,b,z+.035),'rama',f=.004)
rama_otw(1,(-2.86,-2.70),7.10,8.25,2.30,.085,.020,.026,'dab_l'); P((7.12,-2.87,-.004),(8.23,-2.68,.007),'mosiadz',f=.002)
# boazeria do 1.05 z listwa, cokol
for p,q,n,o in(((x0,y0),(x1,y0),(0,1),()),((x0,y1),(x1,y1),(0,-1),((2.715,4.035),)),((x1,y0),(x1,y1),(-1,0),((W0-.04,W1+.04),))):
    zz=1.02; listwa_p(p,q,n,0,.11,.022,'zielen_f',o if n!=(-1,0) else ()); listwa_p(p,q,n,.11,zz,.010,'zielen_f',o); listwa_p(p,q,n,zz,zz+.03,.030,'zielen_f',o)
    if n==(-1,0): listwa_p(p,q,n,.11,ZP-.05,.010,'zielen_f',((0,W0-.04),(W1+.04,9)))
    L=(q[0]-p[0])+(q[1]-p[1]); k=max(1,round(L/.52))
    for i in range(k):
        t0,t1=i*L/k+.05,(i+1)*L/k-.05; z1=zz-.07
        if any(t0<w[1] and t1>w[0] for w in o):
            if n!=(-1,0): continue
            z1=ZP-.10
        for (ta,tb,za,zb) in((t0,t1,.17,.185),(t0,t1,z1-.015,z1),(t0,t0+.015,.17,z1),(t1-.015,t1,.17,z1)):
            ox,oy=(q[0]>p[0]),(q[1]>p[1]); A3=np.array([p[0]+ox*ta,p[1]+oy*ta,za]); B3=np.array([p[0]+ox*tb+n[0]*.018,p[1]+oy*tb+n[1]*.018,zb]); P(np.minimum(A3,B3),np.maximum(A3,B3),'zielen_f',f=.003)
# sciana lameli debowych z neonem-lapka
P((x0,y0+.0,0),(x0+.006,y1,H),'czern_mat',f=0); n=78; dy=(y1-y0)/n
for i in range(n): P((x0+.004,y0+(i+.18)*dy,.0),(x0+.034,y0+(i+.82)*dy,H),'dab_l',f=.003,seg=1,obr=0)
ny,nz=(y0+y1)/2,1.92; X=x0+.075
def petla(cy,cz,ry,rz,kat=0,n_=28): return [(X,cy+math.cos(t)*ry*math.cos(kat)-math.sin(t)*rz*math.sin(kat),cz+math.cos(t)*ry*math.sin(kat)+math.sin(t)*rz*math.cos(kat)) for t in np.linspace(0,2*math.pi,n_+1)[:-1]]
pod=[]
for t in np.linspace(0,2*math.pi,41)[:-1]:
    r=.17*(1+.16*math.cos(2*(t-math.pi/2))*-1+.10*math.cos(3*(t+math.pi/2))); pod.append((X,ny+math.cos(t)*r*1.08,nz-.10+math.sin(t)*r*.86))
rur(pod,.009,'neon',seg=8,zam=True)
for cy,cz,k in((-.215,.075,.35),(-.082,.175,.10),(.082,.175,-.10),(.215,.075,-.35)): rur(petla(ny+cy,nz+cz,.052,.078,k),.009,'neon',seg=8,zam=True)
for cy,cz in((-.2,-.12),(.2,-.12),(0,.25),(-.2,.15),(.2,.15)): rur([(x0+.03,ny+cy*.8,nz+cz),(X-.006,ny+cy*.8,nz+cz)],.004,'chrom',seg=6)
# trzy lampy wiszace, spoty
for y in(-6.0,-4.88,-3.76):
    x=6.30; z=2.02; toc([(0,z+.245),(.018,z+.243),(.022,z+.235),(.023,z+.205)]+[(.024+.142*math.sin(t),z+.012+.178*math.cos(t)) for t in np.linspace(.12,math.pi/2,16)]+[(.168,z+.002),(.166,z),(.161,z),(.160,z+.004)]+[(.020+.139*math.sin(t),z+.012+.170*math.cos(t)) for t in np.linspace(math.pi/2,.12,16)]+[(0,z+.182)],'czern_mat',(x,y,0),seg=56); toc([(0,z+.050),(.030,z+.052),(.046,z+.080),(.040,z+.115),(.018,z+.150),(0,z+.16)],'lampa_c',(x,y,0),seg=20); rur([(x,y,z+.23),(x,y,H)],.0035,'czern_mat',seg=6); toc([(0,H-.025),(.045,H-.022),(.05,H),(0,H)],'czern_mat',(x,y,0),seg=28)
for x in(4.80,7.85):
    for y in(-6.2,-4.88,-3.56): toc([(.045,H-.004),(.054,H-.006),(.054,H),(.045,H)],'bialy',(x,y,0),seg=24); toc([(0,H-.0035),(.045,H-.0035)],'lampa_c',(x,y,0),seg=20)
# grzejnik pod oknem, gniazdko
for i in range(26):
    y=(a+b)/2-.75+i*.06; P((XO-.095,y-.022,.12),(XO-.045,y+.022,.44),'bialy',f=.010,seg=3)
for z in(.14,.41): P((XO-.088,(a+b)/2-.78,z-.012),(XO-.052,(a+b)/2+.78,z+.012),'bialy',f=.008)
P((5.2,y0+.010,.28),(5.29,y0+.022,.37),'bialy',f=.004)
kol((XO-.10,(a+b)/2-.8,0),(XO,(a+b)/2+.8,.46)); kol((x0,y0,0),(x0+.034,y1,H))
