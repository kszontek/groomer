# Lista mebli (wlaczana przez meble.py). Praca,Magazyn,Klienci,Zwierzeta,Ozdoba,Swiatlo
with Meb('regal_kosm',1.00,.38,1.95,'Product rack','Regał na kosmetyki','Four oak shelves, room for 24 bottles.','Cztery dębowe półki, miejsce na 24 butelki.',240,34,'Magazyn') as q:
    w,g=.50,.19
    for y in(-1,1):
        for x in(-1,1): P((x*g-.0125*(x+1),y*w-.0125*(y+1),0),(x*g-.0125*(x-1),y*w-.0125*(y-1),1.93),'czern_mat',f=.002)
        for z in(.07,1.915): P((-g+.02,y*w-.0125*(y+1),z-.0125),(g-.02,y*w-.0125*(y-1),z+.0125),'czern_mat',f=.002)
        for x in(-1,1): toc([(0,0),(.017,0),(.017,.006),(.006,.008),(.006,.014),(0,.014)],'guma',(x*(g-.0125),y*(w-.0125),-.001),seg=14)
    for z in(.18,.62,1.06,1.50):
        P((-g+.004,-w+.004,z-.028),(g-.002,w-.004,z),'dab_j',f=.004,obr=0)
        for x in(-1,1): P((x*(g-.0125)-.0125,-w+.02,z-.052),(x*(g-.0125)+.0125,w-.02,z-.0285),'czern_mat',f=.002)
        rur([(-g+.012,-w+.02,z+.075),(-g+.012,w-.02,z+.075)],.004,'czern_mat',seg=8); q.rzad(.02,z,-.47,.47,6); q.k((-g,-w,z-.05),(g,w,z))
    P((-g+.006,-w+.02,1.60),(-g+.018,w-.02,1.90),'dab_j',f=.003,obr=0)
    for y in(-1,1): q.k((-g,y*w-.0125*(y+1),0),(g,y*w-.0125*(y-1),1.93))
    q.o((0,-.40,.17),(0,.40,.17),.13); q.o((0,-.36,.75),(0,.36,.75),.17); q.o((0,-.36,1.4),(0,.36,1.4),.17)
with Meb('polka_mala',.62,.20,.62,'Small wall shelf','Mała półka ścienna','Two levels for six bottles.','Dwa poziomy, mieści sześć butelek.',55,5,'Magazyn',sciana=1,z0=1.02) as q:
    w,g,z0=.31,.10,1.02
    for i,z in enumerate((z0+.05,z0+.40)):
        P((-g,-w,z-.022),(g,w,z),'dab_j',f=.004,obr=0); q.rzad(.005,z,-.29,.29,3); q.k((-g,-w,z-.022),(g,w,z))
        for y in(-1,1):
            yy=y*(w-.07); P((-g+.001,yy-.012,z-.13),(-g+.006,yy+.012,z-.022),'czern_mat',f=.001); P((-g+.001,yy-.012,z-.028),(g-.03,yy+.012,z-.0222),'czern_mat',f=.001); rur([(-g+.006,yy,z-.115),(g-.05,yy,z-.026)],.0045,'czern_mat',seg=8)
    q.o((0,-.24,z0+.03),(0,.24,z0+.03),.06); q.o((0,-.24,z0+.38),(0,.24,z0+.38),.06)
with Meb('regal_mag',1.30,.46,2.05,'Stockroom rack','Regał magazynowy','Steel shelving for 48 bottles in two rows.','Stalowy regał na 48 butelek w dwóch rzędach.',320,48,'Magazyn',obs=.6) as q:
    w,g=.65,.23; m('ocynk_m','stal',(.80,.82,.85),r=.95,me=.85,s=1.2); m('niebieski_m',None,(.035,.12,.26),r=.42); m('plyta_w','oak',(1.02,.92,.78),r=.8,s=.9,arm=False)
    for y in(-1,1):
        for x in(-1,1):
            a=(x*g,y*w); L=.036; P((min(a[0],a[0]-x*L),min(a[1],a[1]-y*.003),0),(max(a[0],a[0]-x*L),max(a[1],a[1]-y*.003),2.05),'niebieski_m',f=.001); P((min(a[0],a[0]-x*.003),min(a[1],a[1]-y*L),0),(max(a[0],a[0]-x*.003),max(a[1],a[1]-y*L),2.05),'niebieski_m',f=.001)
            for i in range(26): P((a[0]-x*.022-.004,a[1]-(.0002 if y<0 else -.0002)-.0004,.05+i*.078),(a[0]-x*.022+.004,a[1]+(.0002 if y>0 else -.0002)+.0004,.078+i*.078),'czarny',f=0)
            P((a[0]-(x>0)*.05-(x<0)*.004,a[1]-(y>0)*.05-(y<0)*.004,0),(a[0]+(x<0)*.05+(x>0)*.004,a[1]+(y<0)*.05+(y>0)*.004,.006),'czarny',f=.001)
        for z0,z1 in((.32,.98),(1.12,1.78)):
            rur([(-g+.02,y*(w-.003),z0),(g-.02,y*(w-.003),z1)],.006,'ocynk_m',seg=8); rur([(g-.02,y*(w-.003),z0),(-g+.02,y*(w-.003),z1)],.006,'ocynk_m',seg=8)
    for i,z in enumerate((.16,.64,1.10,1.56,2.02)):
        for x in(-1,1): P((x*(g-.004)-.016*(x>0),-w+.004,z-.062),(x*(g-.004)+.016*(x<0),w-.004,z-.004),'niebieski_m',f=.003)
        for y in(-1,1): P((-g+.02,y*(w-.004)-.016*(y>0),z-.05),(g-.02,y*(w-.004)+.016*(y<0),z-.004),'niebieski_m',f=.002)
        P((-g+.018,-w+.018,z-.018),(g-.018,w-.018,z),'plyta_w',f=.002,obr=0); q.k((-g,-w,z-.06),(g,w,z))
        if i<4: q.rzad(.095,z,-.60,.60,6); q.rzad(-.095,z,-.60,.60,6)
        if i in(1,2,3): [P((g-.0035,yy-.045,z-.050),(g-.0022,yy+.045,z-.018),'papier',f=0) for yy in(-.42,.02,.44)]
    for y in(-1,1): q.k((-g,y*w-.02,0),(g,y*w+.02,2.05))
    q.o((0,-.46,.15),(0,.46,.15),.17); q.o((0,-.44,.85),(0,.44,.85),.20); q.o((0,-.44,1.55),(0,.44,1.55),.20)
# ---- folia budowlana na sciane (typ od podkreslenia = poza sklepem); tyl = lico sciany
m('folia',None,(.80,.83,.84),r=.17,p=.36); m('tasma',None,(.10,.32,.55),r=.55); m('zamek',None,(.55,.05,.04),r=.4); m('sosna','oak',(1.35,1.22,1.0),r=.75,s=1.4,arm=False); m('tektura',None,(.42,.30,.19),r=.95); m('zolta_t',None,(.80,.55,.04),r=.55)
for _t,_o in(('_folia10',1.0),('_folia12',1.15)):
    with Meb(_t,_o+.76,.16,2.62,'Dust sheet','Folia budowlana','','',0,5,'Ozdoba') as q:
        w=(_o+.76)/2; h=2.60; g=.08
        for y in(-w+.03,w-.03,-.33*w,.33*w): P((-g,y-.022,0),(-g+.045,y+.022,h),'sosna',f=.002,obr=1)
        for z in(.022,h-.022): P((-g,-w+.05,z-.022),(-g+.045,w-.05,z+.022),'sosna',f=.002)
        nx,nz=84,110; bm=bmesh.new(); rg=np.random.default_rng(len(_t)); F1=[(rg.uniform(2,9),rg.uniform(-3,3),rg.uniform(0,6.3),rg.uniform(.6,1)) for _ in range(9)]
        def wys(y,z):
            a=0
            for fy,fz,ph,am in F1: a+=am*(1-abs(math.sin(fy*y+fz*z*.45+ph+.8*math.sin(1.7*z+ph))))**4
            for i in range(7):   # naciagi od tasmy
                yy=-w+(i+.5)*2*w/7; d=math.hypot((y-yy)*2.2,(z-h)); a+=.9*math.exp(-d*1.6)*abs(math.sin(math.atan2(y-yy,h-z+.02)*7))
            br=min(1,max(0,w-abs(y)-.055)/.10)*min(1,max(0,h-z-.055)/.10)*min(1,.15+max(0,z-.055)/.2); wyd=.030*math.sin(math.pi*min(1,max(0,z/h)))*math.cos(math.pi*y/(2*w)); return .004+(.021*a+wyd)*max(0,br)
        G_=[[bm.verts.new((-g+.046+wys(-w+2*w*i/nx,h*j/nz),-w+2*w*i/nx,h*j/nz)) for j in range(nz+1)] for i in range(nx+1)]
        for i in range(nx):
            for j in range(nz): bm.faces.new([G_[i][j],G_[i+1][j],G_[i+1][j+1],G_[i][j+1]])
        zbm('fol',bm,'folia','m',gl=True); X=-g+.0515
        for a,b in(((X,-w,h-.05),(X+.0025,w,h)),((X,-w,0),(X+.0025,-w+.05,h)),((X,w-.05,0),(X+.0025,w,h)),((X,-w,.0),(X+.0025,w,.05))): P(a,b,'tasma',f=0)
        zy=.24; [P((X+.004+wys(zy,z)-.004,zy-.018,z),(X+.0075+wys(zy,z)-.004,zy+.018,z+.0402),'zamek',f=0) for z in np.arange(.12,2.05,.04)]; P((X+.012+wys(zy,1.12),zy-.008,1.08),(X+.022+wys(zy,1.12),zy+.008,1.15),'chrom',f=.002)
        P((X+.012+wys(-.28,1.62),-.28-.15,1.52),(X+.016+wys(-.28,1.62),-.28+.15,1.72),'zolta_t',f=.001); [P((X+.0161+wys(-.28,1.62),-.28-.12,1.56+i*.035),(X+.0168+wys(-.28,1.62),-.28+.12-i*.03,1.575+i*.035),'czarny',f=0) for i in range(4)]
        P((-g+.05,-w,.0),(g+.42,w,.004),'tektura',f=0); q.k((-g,-w,0),(g-.02,w,h)); q.dod['przy_scianie']=1
