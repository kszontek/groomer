R=(-6.10,-2.70,-2.46,1.35); H=2.85; x0,y0,x1,y1=R; KAM=[((-2.75,-.7,1.65),165,-8),((-5.35,.75,1.65),-40,-8)]
pla((x0,y0,0),(x1,y0,0),(x1,y1,0),(x0,y1,0),'podl_beton',(-4,0,1)); pla((x0,y0,H),(x1,y0,H),(x1,y1,H),(x0,y1,H),'sufit',(-4,0,1))
OK=(1.10,2.50,1.78,2.40)   # okno wzdluz sciany zachodniej (od y0)
sciana_((x0,y0),(x0,y1),(1,0),H,'scia_cegla',[OK]); sciana_((x0,y0),(x1,y0),(0,1),H,'scia_cegla'); sciana_((x0,y1),(x1,y1),(0,-1),H,'scia_tynk'); sciana_((x1,y0),(x1,y1),(-1,0),H,'scia_tynk',[(1.5,2.5,0,2.12)])
okno_male(x0,y0+OK[0],y0+OK[1],OK[2],OK[3])
rama_otw(0,(-2.46,-2.236),-1.20,-.20,2.12,.085,.018,0,'bialy')
P((-2.47,-1.18,-.004),(-2.28,-.22,.006),'stal_c',f=.002)
for a,b,n,o in(((x0,y0),(x0,y1),(1,0),()),((x0,y0),(x1,y0),(0,1),()),((x0,y1),(x1,y1),(0,-1),()),((x1,y0),(x1,y1),(-1,0),((1.415,2.585),))): listwa_p(a,b,n,0,.10,.014,'ciemnoszary',o)
for y in(-1.75,.45): oprawa(-4.15,y,H,1.24,.13)
# kanal wentylacyjny spiro + kratka, wieszaki
rur([(-5.62,y0,2.55),(-5.62,y1,2.55)],.125,'ocynk',seg=28)
for y in np.arange(y0+.12,y1,.135): toc([(.1245,-.004),(.128,-.002),(.128,.002),(.1245,.004)],'ocynk',T=Matrix.Translation((-5.62,y,2.55))@Matrix.Rotation(math.pi/2,4,'X'),seg=28)
for y in(-2.0,-.6,.8):
    toc([(.127,-.014),(.131,-.014),(.131,.014),(.127,.014)],'ciemnoszary',T=Matrix.Translation((-5.62,y,2.55))@Matrix.Rotation(math.pi/2,4,'X'),seg=28); rur([(-5.62,y,2.68),(-5.62,y,H)],.005,'ciemnoszary',seg=8)
P((-5.72,-.02,2.395),(-5.52,.28,2.43),'bialy',f=.004); [P((-5.71,-.005+i*.028,2.391),(-5.53,.007+i*.028,2.396),'ciemnoszary',f=0) for i in range(10)]
# rury wzdluz sciany polnocnej (podgrzewacz wody) i bojler
bx,by=-5.76,1.08; toc(zaokr([(0,1.32),(.10,1.325),(.205,1.35),(.225,1.40),(.225,2.14),(.205,2.19),(.10,2.215),(0,2.22)],.02),'bialy',(bx,by,0),seg=40); toc([(.2255,1.52),(.227,1.52),(.227,1.525),(.2255,1.525)],'szary',(bx,by,0),seg=40)
P((bx-.06,by-.232,1.44),(bx+.06,by-.215,1.50),'szary',f=.004); toc([(0,0),(.016,0),(.014,.012),(0,.012)],'czarny',T=Matrix.Translation((bx+.03,by-.232,1.47))@Matrix.Rotation(math.pi/2,4,'X'),seg=16); P((bx-.045,by-.234,1.46),(bx-.01,by-.231,1.48),'n_ekranik',f=0)
for dx,mt in((-.08,'miedz'),(.08,'miedz')):
    rur([(bx+dx,by,1.34),(bx+dx,by,.74+dx),(bx+dx,by+.02,.70+dx),(bx+dx,y1-.035,.66+dx),(bx+dx+.03,y1-.03,.64+dx),(bx+dx+.09,y1-.03,.64+dx),(x1-.45+dx,y1-.03,.64+dx)],.011,mt,seg=12)
    rur([(x1-.45+dx,y1-.03,.64+dx),(x1-.42+dx,y1-.03,.62+dx),(x1-.42+dx,y1-.03,.16)],.011,mt,seg=12)
    toc([(0,-.02),(.017,-.02),(.017,.02),(0,.02)],'mosiadz' if 'mosiadz' in M else 'chrom',(bx+dx,by,1.02),seg=12); rur([(bx+dx,by,1.02),(bx+dx,by-.045,1.02)],.005,'chrom',seg=8); rur([(bx+dx-.03,by-.048,1.02),(bx+dx+.03,by-.048,1.02)],.006,'zawor',seg=8)
    for xx in np.arange(-5.2,-2.9,.55): P((xx-.008,y1-.045,.62+dx),(xx+.008,y1,.66+dx),'ocynk',f=.001)
# rozdzielnica, wlacznik, gniazdka, peszle
P((x1-.075,-2.32,1.35),(x1,-1.92,1.95),'biel' if 'biel' in M else 'bialy',f=.006); P((x1-.082,-2.30,1.37),(x1-.074,-1.94,1.93),'bialy',f=.003); P((x1-.088,-1.985,1.62),(x1-.08,-1.965,1.68),'czarny',f=.002); P((x1-.0835,-2.17,1.80),(x1-.082,-2.07,1.86),'pl_zolty',f=0)
rur([(x1-.03,-2.12,1.95),(x1-.03,-2.12,H)],.012,'szary',seg=10); rur([(x1-.03,-2.2,1.95),(x1-.03,-2.2,H)],.012,'szary',seg=10)
P((x1-.012,-.05,1.05),(x1,.035,1.135),'bialy',f=.004); P((x1-.018,-.035,1.065),(x1-.01,.02,1.12),'bialy',f=.003)
for x in(-3.1,-4.6): P((x-.045,y0,.30),(x+.045,y0+.012,.39),'bialy',f=.004); toc([(.0,.0),(.020,0),(.022,.004),(.022,.0)],'szary',T=Matrix.Translation((x,y0+.0125,.345))@Matrix.Rotation(-math.pi/2,4,'X'),seg=20)
# gasnica z tabliczka, tablica korkowa z kartkami
gx,gy=x1-.10,.52; toc(zaokr([(0,.62),(.070,.625),(.075,.65),(.075,1.02),(.055,1.07),(.022,1.095),(.020,1.12),(0,1.12)],.012),'zawor',(gx,gy,0),seg=28); toc([(.0755,.72),(.0762,.72),(.0762,.90),(.0755,.90)],'papier',(gx,gy,0),seg=28); P((gx-.02,gy-.05,1.12),(gx+.02,gy+.05,1.145),'czarny',f=.004); rur([(gx,gy+.03,1.13),(gx-.01,gy+.09,1.10),(gx-.01,gy+.095,.95),(gx-.02,gy+.085,.78)],.009,'czarny',seg=8); P((x1-.03,gy-.03,.85),(x1,gy+.03,.95),'ocynk',f=.002); P((x1-.004,gy-.09,1.42),(x1,gy+.09,1.60),'pl_czerwien',f=0); P((x1-.0045,gy-.03,1.455),(x1-.004,gy+.03,1.565),'papier',f=0)
cx=-3.75; P((cx-.52,y1-.022,1.18),(cx+.52,y1,1.86),'dab_l',f=.003); P((cx-.49,y1-.024,1.21),(cx+.49,y1-.012,1.83),'korek',f=0)
for x,z,w,h,mt in((-.36,1.62,.10,.14,'papier'),(-.12,1.58,.105,.15,'papier'),(-.30,1.33,.075,.075,'pl_zolty'),(-.12,1.34,.075,.075,'pl_roz'),(.14,1.50,.15,.21,'papier'),(.38,1.64,.075,.075,'pl_mieta'),(.38,1.42,.08,.11,'papier')):
    P((cx+x-w,y1-.026,z-h),(cx+x+w,y1-.0245,z+h),mt,f=0); toc([(0,0),(.006,0),(.004,.008),(0,.010)],'zawor',T=Matrix.Translation((cx+x,y1-.026,z+h-.018))@Matrix.Rotation(math.pi/2,4,'X'),seg=10)
kol((bx-.23,by-.23,1.32),(bx+.23,by+.23,2.22)); kol((gx-.08,gy-.08,.60),(gx+.08,gy+.10,1.15)); kol((x1-.09,-2.32,1.35),(x1,-1.92,1.95))
