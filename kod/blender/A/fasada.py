# Fasada salonu od ulicy i dwaj sasiedzi -> dane/salon/fasada.json/.bin.   blender -b --factory-startup -P fasada.py [-- podglad]
# Wspolrzedne swiata (Blender). Lico parteru x=8.88, pietra x=8.80. Grupy: _dom (salon), _wynajem (zaklejona witryna przed zakupem poczekalni), _sasiad_n (y>6), _sasiad_s (y<-7.06)
KOD=open('D:/gra/groomer_prace/A/blender/meble.py',encoding='utf8').read(); exec(KOD[:KOD.index("exec(open(A_+'meble_lista.py'")])
C_=lambda n,t,k,**a:m(n,t,k,**{**dict(r=.8,arm=False),**a})
C_('ceg','cegla',(1.25,1.12,1.05),r=.9,s=.95); C_('ceg_s','cegla',(1.75,1.5,1.25),r=.9,s=.95); C_('ceg_b','cegla_w',(.92,.90,.84),r=.85,s=.6); C_('piask','beton',(1.30,1.20,1.02),r=.85,s=.5); C_('ziel',None,(.012,.043,.034),r=.32); C_('ziel_j',None,(.018,.060,.047),r=.32); C_('kremf',None,(.66,.61,.50),r=.40); C_('granatf',None,(.030,.055,.105),r=.32); C_('bordof',None,(.16,.028,.030),r=.34); C_('czarnf',None,(.020,.021,.023),r=.45); C_('zloto',None,(.72,.50,.20),r=.30,me=1); C_('cynk',None,(.30,.31,.32),r=.45,me=.5); C_('dachf','beton',(.35,.35,.36),r=.95,s=.4); C_('papier_k',None,(.66,.60,.48),r=.95); C_('szyba_sk',None,(.02,.022,.024),r=.05,uv='wlasne'); C_('szyba_g',None,(.02,.022,.024),r=.05,uv='wlasne'); C_('klosz_f',None,(.95,.85,.65),r=.4); C_('plakat','u_szyld',(1,1,1),r=.6,uv='wlasne',nor=0); C_('drzwi_st',None,(.16,.18,.19),r=.5); C_('wykl','oak',(.55,.42,.30),r=.6,s=.9)
m('szyba_p',None,(.25,.24,.21),r=.06,uv='wlasne')
_b0=bmat
def bmat(n):
    try: return _b0(n)
    except Exception: return bpy.data.materials[n]
F,G=8.88,8.80
def czwf(pts,mt,uv=None):
    bm=bmesh.new(); f=bm.faces.new([bm.verts.new(p) for p in pts])
    if uv:
        u=bm.loops.layers.uv.new('UV'); [setattr(l[u],'uv',t) for l,t in zip(f.loops,uv)]
    zbm('q',bm,mt,'m')
def lico(x,y0,y1,z0,z1,mt,uv=None): czwf([(x,y0,z0),(x,y1,z0),(x,y1,z1),(x,y0,z1)],mt,uv or ([(0,0),(1,0),(1,1),(0,1)] if M[mt].get('uv') else None))
def mur(x,y0,y1,z0,z1,dz,mt,gl=.14,mr=None):
    """sciana z otworami dz=[(ya,yb,za,zb)] i osciezami w glab gl"""
    ys=sorted({y0,y1,*[a for d in dz for a in d[:2]]}); zs=sorted({z0,z1,*[a for d in dz for a in d[2:]]}); mr=mr or mt
    for a,b in zip(ys,ys[1:]):
        for c,d in zip(zs,zs[1:]):
            if not any(e[0]<=a and b<=e[1] and e[2]<=c and d<=e[3] for e in dz): lico(x,a,b,c,d,mt)
    for a,b,c,d in dz: x_=x-gl; czwf([(x_,a,c),(x,a,c),(x,a,d),(x_,a,d)][::-1],mr); czwf([(x_,b,c),(x,b,c),(x,b,d),(x_,b,d)],mr); czwf([(x_,a,c),(x_,b,c),(x,b,c),(x,a,c)][::-1],mr); czwf([(x_,a,d),(x_,b,d),(x,b,d),(x,a,d)],mr)
def gzyms(y0,y1,pr,mt,k=0.):
    """profil [(wysuniecie,z)] ciagniety wzdluz y, zamkniete konce"""
    bm=bmesh.new(); W=[[bm.verts.new((x,y,z)) for x,z in pr] for y in (y0,y1)]
    for i in range(len(pr)-1): bm.faces.new([W[0][i],W[1][i],W[1][i+1],W[0][i+1]])
    for w,o in((W[0],1),(W[1],-1)):
        c0=[bm.verts.new((pr[0][0]-.0,w[0].co.y,0)) ] if 0 else None
        f=bm.faces.new([bm.verts.new(v.co) for v in w][::-o]+[]) if len(w)>2 else None
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); zbm('gz',bm,mt,'m',kat=38)
    # normalne na zewnatrz: sprawdzane w eksporcie przez kierunek +x
def okno_g(y,z0,z1,w,ram,luk=True,mt='piask',zas=None):
    """okno pietra: szyba w glebi, skrzynka, szpros, parapet i nadproze"""
    x=G-.11; a,b=y-w/2,y+w/2; lico(x-.012,a,b,z0,z1,'szyba_g'); r=.055
    for p,q in(((x-.03,a,z0),(x+.035,a+r,z1)),((x-.03,b-r,z0),(x+.035,b,z1)),((x-.03,a+r,z1-r),(x+.035,b-r,z1)),((x-.03,a+r,z0),(x+.035,b-r,z0+r*1.3)),((x-.02,a+r,(z0+z1)/2-.025),(x+.045,b-r,(z0+z1)/2+.025))): P(p,q,ram,f=.008)
    P((x-.02,y-.014,(z0+z1)/2),(x+.020,y+.014,z1-r),ram,f=.004)
    P((G-.10,a-.10,z0-.10),(G+.075,b+.10,z0+.002),mt,f=.012); P((G-.02,a-.12,z1+.0),(G+.035,b+.12,z1+.24),mt,f=.012)
    if luk: P((G-.02,y-.09,z1-.02),(G+.060,y+.09,z1+.30),mt,f=.014); P((G-.02,a-.16,z1+.24),(G+.07,b+.16,z1+.295),mt,f=.012)
def napisf(tx,h,y,z,x,mt,gl=.022,font='georgiab.ttf',odst=1.0):
    c=bpy.data.curves.new('t','FONT'); c.body=tx; c.size=h; c.align_x='CENTER'; c.align_y='CENTER'; c.resolution_u=5; c.extrude=gl/2; c.bevel_depth=.0035; c.bevel_resolution=1; c.space_character=odst; c.font=bpy.data.fonts.load('C:/Windows/Fonts/'+font,check_existing=True); o=bpy.data.objects.new('t',c); bpy.context.collection.objects.link(o); dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); bpy.data.objects.remove(o)
    bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm,verts=bm.verts[:],dist=.0002); bm.transform(Matrix.Translation((x+gl/2,y,z))@Matrix(((0,0,1,0),(1,0,0,0),(0,1,0,0),(0,0,0,1)))); zbm('n',bm,mt,'m',kat=35)
def lapkaf(y,z,s,x,mt):
    def kr(cy,cz_,a,b,n=26):
        bm=bmesh.new(); V=[[bm.verts.new((xx,cy+a*k*math.cos(t),cz_+b*k*math.sin(t))) for t in np.arange(n)*2*math.pi/n] for xx,k in((x,1),(x+.018,1),(x+.024,.94))]
        for u,v in zip(V,V[1:]): [bm.faces.new([u[i],u[(i+1)%n],v[(i+1)%n],v[i]]) for i in range(n)]
        bm.faces.new(V[-1]); zbm('l',bm,mt,'m',kat=40)
    kr(y,z-.10*s,.34*s,.27*s); [kr(y+a*s,z+b*s,.115*s,.16*s) for a,b in((-.42,.12),(-.16,.36),(.16,.36),(.42,.12))]
def panel(x,y0,y1,z0,z1,mt,mt2,n=1,r=.07):
    """plycina: tlo + rama"""
    lico(x-.03,y0,y1,z0,z1,mt2); w=(y1-y0)/n
    for z,zz in((z0,z0+r),(z1-r,z1)): P((x-.04,y0,z),(x,y1,zz),mt,f=.006)
    for i in range(n+1): y=min(max(y0+i*w,y0+r/2),y1-r/2); P((x-.04,y-r/2,z0+r),(x,y+r/2,z1-r),mt,f=.006)
def pilaster(y0,y1,z1,mt,mt2,x=F):
    P((x-.10,y0-.02,0),(x+.055,y1+.02,.20),mt,f=.01); P((x-.10,y0,.20),(x+.030,y1,z1),mt,f=.008); s=(y1-y0); 
    if s>.22:
        for a,b in((y0+.05,y0+.075),(y1-.075,y1-.05)): P((x+.02,a,.34),(x+.044,b,z1-.24),mt2,f=.004)
        for a,b in((.34,.365),(z1-.265,z1-.24)): P((x+.02,y0+.05,a),(x+.044,y1-.05,b),mt2,f=.004)
    P((x-.05,y0-.03,z1-.16),(x+.075,y1+.03,z1-.10),mt2,f=.008); P((x-.05,y0-.015,z1-.10),(x+.055,y1+.015,z1),mt,f=.008)
def belka(y0,y1,z0,z1,mt,mt2,x=F):
    """belka szyldu z gzymsem"""
    P((x-.12,y0,z0),(x+.055,y1,z1),mt,f=.006); gzyms(y0-.02,y1+.02,[(x-.1,z0-.055),(x+.075,z0-.055),(x+.095,z0-.03),(x+.075,z0),(x+.05,z0+.012)],mt2); gzyms(y0-.03,y1+.03,[(x+.05,z1-.03),(x+.08,z1-.02),(x+.10,z1+.02),(x+.17,z1+.055),(x+.20,z1+.09),(x+.20,z1+.13),(x-.1,z1+.17)],mt2)
def lampaf(y,z,x=F,mt='czarnf'):
    rur([(x,y,z),(x+.06,y,z+.03),(x+.24,y,z+.19),(x+.42,y,z+.20),(x+.54,y,z+.10),(x+.56,y,z+.04)],.013,mt,seg=8); toc([(0,0),(.035,0),(.035,.012),(0,.012)],mt,T=Matrix.Translation((x,y,z))@Matrix.Rotation(math.pi/2,4,'Y'),seg=16); T=Matrix.Translation((x+.56,y,z+.06))@Matrix.Rotation(.42,4,'Y'); toc([(.0,.0),(.03,0),(.035,-.05),(.075,-.075),(.13,-.13),(.133,-.138),(.125,-.135),(.07,-.082),(0,-.06)],mt,T=T,seg=24); toc([(0,-.128),(.03,-.12),(.045,-.10),(.03,-.07),(0,-.062)],'klosz_f',T=T,seg=16)
def rynna(y,z1,mt='cynk'): rur([(G+.10,y,.12),(G+.10,y,z1)],.045,mt,seg=12); rur([(G+.10,y,.13),(G+.16,y,.05)],.045,mt,seg=12); [rur([(G+.10,y,z-.02),(G+.10,y,z+.02)],.053,mt,seg=12) for z in np.arange(1.2,z1,1.9)]
def pietro(y0,y1,z0,z1,ok,ceg,ram,z_o=(4.60,6.35),w=1.02,korona='piask',luk=True):
    dz=[(y-w/2,y+w/2,*z_o) for y in ok]; mur(G,y0,y1,z0,z1,dz,ceg,.13,ceg); [okno_g(y,*z_o,w,ram,luk) for y in ok]
    gzyms(y0,y1,[(G-.02,z1-.62),(G+.05,z1-.60),(G+.06,z1-.54),(G-.01,z1-.52)],korona); n=int((y1-y0)/.30)
    for i in range(n): y=y0+(i+.5)*(y1-y0)/n; P((G-.02,y-.055,z1-.36),(G+.13,y+.055,z1-.20),korona,f=.008)
    gzyms(y0-.0,y1+.0,[(G-.01,z1-.21),(G+.15,z1-.20),(G+.17,z1-.14),(G+.24,z1-.09),(G+.30,z1-.02),(G+.30,z1+.05),(G-.02,z1+.10)],korona); lico(G-.02,y0,y1,z1+.05,z1+.42,ceg); P((G-.36,y0-.03,z1+.42),(G+.05,y1+.03,z1+.50),korona,f=.012); czwf([(G-7,y0,z1),(G-.0,y0,z1),(G-.0,y1,z1),(G-7,y1,z1)],'dachf'); czwf([(G-.33,y0,z1),(G-.33,y0,z1+.45),(G-.33,y1,z1+.45),(G-.33,y1,z1)],ceg)
    for y,s in((y0,1),(y1,-1)): q=[(G-7,y,0),(G,y,0),(G,y,z1+.42),(G-7,y,z1+.1)]; czwf(q if s>0 else q[::-1],ceg)
# ================= DOM SALONU: y -7.06..6.02
with Meb('_dom',1,1,8,'','','','',0,1,'Ozdoba') as q:
    A,B=-7.06,6.02; ZB=3.03; 
    pilaster(5.24,5.98,ZB,'ziel','ziel_j'); pilaster(-2.74,-2.36,ZB,'ziel','ziel_j'); pilaster(-7.05,-6.34,ZB,'ziel','ziel_j')
    # osciez okna i drzwi, podokiennik salonu
    for y,s in((5.20,-1),(-2.325,1)): czwf([(8.63,y,0 if s>0 else .5),(F+.0,y,0 if s>0 else .5),(F,y,ZB),(8.63,y,ZB)][::s],'ziel')
    czwf([(8.63,-2.33,2.955),(F,-2.33,2.955),(F,5.21,2.955),(8.63,5.21,2.955)][::-1],'ziel'); P((F-.10,5.18,.0),(F,5.25,ZB),'ziel',f=.004); P((F-.10,-2.37,0),(F,-2.325,ZB),'ziel',f=.004)
    P((F-.12,-1.02,0),(F+.03,5.24,.15),'piask',f=.01); panel(F,-.99,5.24,.15,.47,'ziel','ziel_j',5,.055); P((F-.26,-1.0,.47),(F+.06,5.24,.525),'ziel',f=.012); czwf([(8.60,-1.0,0),(F,-1.0,0),(F,-1.0,.5),(8.60,-1.0,.5)],'ziel'); P((8.64,-2.33,-.02),(F+.05,-.99,.012),'piask',f=.006)
    # poczekalnia: obramienie witryny
    P((F-.12,-6.36,0),(F+.03,-3.40,.15),'piask',f=.01); panel(F,-6.34,-3.40,.15,.47,'ziel','ziel_j',3,.055); P((F-.24,-6.34,.47),(F+.06,-3.40,.525),'ziel',f=.012)
    for y in(-6.34,-3.45): P((8.70,y,.52),(F,y+.05,ZB),'ziel',f=.006)
    P((8.70,-6.34,2.55),(F,-3.40,ZB),'ziel',f=.006); panel(F+.012,-6.29,-3.45,2.60,2.98,'ziel','ziel_j',3,.05)
    panel(F,-3.42,-2.72,.0,ZB,'ziel','ziel_j',1,.10); P((F-.05,-3.40,0),(F+.03,-2.74,.16),'piask',f=.01)
    belka(A+.02,B-.02,ZB,3.60,'ziel','kremf'); napisf('GROOMER',.44,1.62,3.31,F+.055,'kremf',odst=1.14); lapkaf(.18,3.315,.31,F+.055,'zloto'); lapkaf(3.06,3.315,.31,F+.055,'zloto'); napisf('dogs & cats',.21,-1.02,3.33,F+.055,'zloto',.014,'georgiai.ttf',1.05); napisf('grooming salon',.21,4.42,3.33,F+.055,'zloto',.014,'georgiai.ttf',1.05); napisf('est. 2024',.17,-4.88,3.33,F+.055,'zloto',.012,'georgiai.ttf',1.05)
    for y in(-5.6,-4.2,-1.02,.62,2.62,4.42): lampaf(y,3.83)
    pietro(A,B,3.66,7.35,[-5.72,-3.10,-.48,2.14,4.76],'ceg','kremf'); rynna(6.02,7.1)
    # numer i skrzynka
    napisf('27',.17,-2.55,2.05,F+.032,'zloto',.012); P((F+.02,-2.68,1.18),(F+.10,-2.42,1.52),'czarnf',f=.012); P((F+.099,-2.65,1.43),(F+.106,-2.45,1.455),'zloto',f=.002)
# ================= zaklejona witryna
with Meb('_wynajem',1,1,3,'','','','',0,1,'Ozdoba') as q:
    lico(8.745,-6.30,-3.42,.50,2.58,'papier_k'); [P((8.74,y-.03,.50),(8.80,y+.03,2.58),'ziel',f=.006) for y in(-6.27,-4.87,-3.47)]; [P((8.74,-6.30,z),(8.795,-3.42,z+.05),'ziel',f=.006) for z in(.50,2.53)]
    for a,b in((-6.24,-4.90),(-4.84,-3.50)): lico(8.772,a,b,.55,2.53,'szyba_p')
    czwf([(8.776,-4.55,1.05),(8.776,-3.79,1.05),(8.776,-3.79,2.10),(8.776,-4.55,2.10)],'plakat',[(0,0),(.5,0),(.5,1),(0,1)])
# ================= SASIAD POLNOCNY: kawiarnia, y 6.06..12.95
def sklepf(y0,y1,mt,mt2,tyt,pod,ram,drz,z1=3.0,ceg='ceg_s',zg=7.0,oknap=3,szer=1.0):
    """parter: pilastry, dwie witryny, drzwi w srodku na y=drz"""
    pilaster(y0+.02,y0+.42,z1,mt,mt2); pilaster(y1-.42,y1-.02,z1,mt,mt2); d0,d1=drz-.52,drz+.52
    for a,b in((y0+.42,d0),(d1,y1-.42)):
        P((F-.12,a,0),(F+.03,b,.15),'piask',f=.01); panel(F,a,b,.15,.55,mt,mt2,max(1,int((b-a)/1.0)),.055); P((F-.12,a,.55),(F+.06,b,.61),mt,f=.012); lico(F-.09,a,b,.60,z1,'szyba_sk',[(a*.4,0),(b*.4,0),(b*.4,1),(a*.4,1)]); [P((F-.12,y-.028,.60),(F-.04,y+.028,z1),mt,f=.006) for y in np.linspace(a+.028,b-.028,max(2,int((b-a)/1.25)+1))]; P((F-.12,a,2.36),(F-.045,b,2.42),mt,f=.006)
    for y in(d0,d1): P((F-.50,y-.045,0),(F,y+.045,z1),mt,f=.006)
    x=F-.44; lico(x,d0,d1,.10,2.18,mt2); lico(x+.012,d0+.17,d1-.17,.62,2.0,'szyba_sk',[(drz*.4,0),(drz*.4+.3,0),(drz*.4+.3,1),(drz*.4,1)]); panel(x+.02,d0+.05,d1-.05,.12,2.16,mt,mt2,1,.12); lico(x+.012,d0,d1,2.24,z1,'szyba_sk',[(drz*.4,0),(drz*.4+.4,0),(drz*.4+.4,.3),(drz*.4,.3)]); P((x-.02,d0,2.16),(x+.05,d1,2.25),mt,f=.006); rur([(x+.02,d1-.13,1.0),(x+.075,d1-.13,1.02),(x+.075,d1-.13,1.30),(x+.02,d1-.13,1.32)],.012,'zloto',seg=8); czwf([(x,d0,.012),(F,d0,.012),(F,d1,.012),(x,d1,.012)],'piask'); czwf([(x,d0,z1-.01),(F,d0,z1-.01),(F,d1,z1-.01),(x,d1,z1-.01)][::-1],mt)
    belka(y0+.02,y1-.02,z1+.02,3.56,mt,'kremf'); napisf(tyt,.34,(y0+y1)/2,3.32,F+.055,'kremf',.02,'georgiab.ttf',1.12); 
    if pod: napisf(pod,.15,(y0+y1)/2,3.13,F+.055,'zloto',.010,'georgiai.ttf',1.08)
    for y in np.linspace(y0+1.1,y1-1.1,3): lampaf(y,3.80)
    pietro(y0,y1,3.62,zg,[y0+(y1-y0)*(i+.5)/oknap for i in range(oknap)],ceg,ram,(4.45,6.05),szer)
with Meb('_sasiad_n',1,1,8,'','','','',0,1,'Ozdoba') as q:
    sklepf(6.07,12.97,'granatf','granatf','CAFFE BRAVO','coffee  ·  cakes  ·  breakfast','kremf',10.6,ceg='ceg_s',zg=6.95)
    # markiza w pasy
    for i in range(18): y=6.55+i*.33; lm=[(F+.02,2.92),(F+.62,2.52),(F+1.15,2.30)]; mt='kremf' if i%2 else 'bordof'; [czwf([(a[0],y,a[1]),(b[0],y,b[1]),(b[0],y+.33,b[1]),(a[0],y+.33,a[1])],mt) for a,b in zip(lm,lm[1:])]; czwf([(F+1.15,y,2.10),(F+1.15,y+.33,2.10),(F+1.15,y+.33,2.30),(F+1.15,y,2.30)],mt); [czwf([(a[0],y,a[1]-.006),(b[0],y,b[1]-.006),(b[0],y+.33,b[1]-.006),(a[0],y+.33,a[1]-.006)][::-1],mt) for a,b in zip(lm,lm[1:])]; czwf([(F+1.146,y,2.10),(F+1.146,y+.33,2.10),(F+1.146,y+.33,2.30),(F+1.146,y,2.30)][::-1],mt)
    for y in(6.56,12.48): rur([(F,y,2.35),(F+1.14,y,2.29)],.012,'czarnf',seg=8)
    # stolik z krzeslami przy scianie
    for y0 in(7.55,):
        toc([(0,0),(.20,0),(.20,.015),(.03,.03),(.025,.70),(.12,.715),(.30,.72),(.30,.745),(0,.745)],'czarnf',(F+.62,y0,0),seg=28)
        for s in(-1,1): Y=y0+s*.52; P((F+.44,Y-.19,.44),(F+.80,Y+.19,.462),'wykl',f=.008); [rur([(F+.62+a*.15,Y+b*.16,.44),(F+.62+a*.18,Y+b*.18,0)],.010,'czarnf',seg=6) for a in(-1,1) for b in(-1,1)]; rur([(F+.45,Y+s*.18,.45),(F+.45,Y+s*.22,.84),(F+.79,Y+s*.22,.84),(F+.79,Y+s*.18,.45)],.010,'czarnf',seg=6); P((F+.47,Y+s*.205,.68),(F+.77,Y+s*.220,.80),'wykl',f=.005)
# ================= SASIAD POLUDNIOWY: mur z zapleczem (kontener) i ksiegarnia, y -14.1..-7.10
with Meb('_sasiad_s',1,1,8,'','','','',0,1,'Ozdoba') as q:
    A,B=-11.20,-7.05; mur(F,A,B,0,3.62,[(-11.01,-10.03,0,2.12)],'ceg_b',.12); P((F-.05,A,0),(F+.025,-11.05,.28),'piask',f=.008); P((F-.05,-10.01,0),(F+.025,B,.28),'piask',f=.008)
    P((F-.14,-11.01,0.01),(F-.10,-10.03,2.12),'drzwi_st',f=.004); [P((F-.11,a,0),(F-.02,b,2.12),'drzwi_st',f=.004) for a,b in((-11.03,-10.97),(-10.07,-10.01))]; P((F-.11,-11.03,2.06),(F-.02,-10.01,2.12),'drzwi_st',f=.004); rur([(F-.10,-10.17,1.02),(F-.04,-10.17,1.02),(F-.04,-10.29,1.02)],.011,'cynk',seg=8); [P((F-.102,-10.77,z),(F-.094,-10.27,z+.018),'czarnf',f=.002) for z in np.arange(.22,.48,.045)]
    P((F-.02,-8.05,2.35),(F+.03,-7.45,2.80),'cynk',f=.006); [P((F+.02,-8.02,z),(F+.045,-7.48,z+.02),'cynk',f=.003) for z in np.arange(2.39,2.78,.05)]
    P((F-.05,A,3.52),(F+.05,B,3.66),'piask',f=.012); lampaf(-10.52,2.42); lampaf(-8.65,2.9); pietro(A,B,3.62,6.75,[-10.1,-8.15],'ceg_b','czarnf',(4.45,5.95),1.15,luk=False); rynna(-7.16,6.5)
    sklepf(-17.6,-11.25,'bordof','bordof','BOOKS & TEA','new  ·  old  ·  loved','kremf',-13.3,ceg='ceg',zg=7.25)

_e=KOD[KOD.index('# ---------------- eksport'):].replace("'meble.bin'","'fasada.bin'").replace("'meble.json'","'fasada.json'").replace("'MEBLE'","'FASADA'").replace('gest(o)','gest(o,.42)').replace('q=4;','q=30;').replace('N=56','N=40').replace("o['ao']=0;","w=np.full_like(w,.62) if o.material_slots[0].material.name.split('.')[0] in('papier_k','plakat') else w; o['ao']=0;").replace("""    for o in M_.ob:
        b=len(V)""","""    for o in M_.ob:
        if o.material_slots[0].material.name.startswith('szyba_p'): continue
        b=len(V)""").replace("M_.d['sciana'] or M_.dod.get('przy_scianie',1) and not M_.d['pod']",'0').replace("),.9)\n","),1.4)\n").replace('h[3]/.9','h[3]/1.4').replace(',.62 if n[0]<-.7 else 0',',0')
if 'podglad' not in sys.argv: exec(_e)
else:
    sc=bpy.context.scene; sc.render.engine='CYCLES'; pr=bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type='OPTIX'; pr.get_devices(); [setattr(d,'use',d.type!='CPU') for d in pr.devices]; sc.cycles.device='GPU'; sc.cycles.samples=32; sc.cycles.use_denoising=True; sc.view_settings.view_transform='AgX'
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.75,.85,1,1); w.node_tree.nodes['Background'].inputs[1].default_value=.9; l=bpy.data.objects.new('s',bpy.data.lights.new('s','SUN')); l.data.energy=3.5; l.rotation_euler=(math.radians(20),math.radians(48),0); sc.collection.objects.link(l)
    bpy.ops.mesh.primitive_plane_add(size=80); c=bpy.data.objects.new('kam',bpy.data.cameras.new('kam')); sc.collection.objects.link(c); sc.camera=c; c.data.lens=24; sc.render.resolution_x=1400; sc.render.resolution_y=760
    for i,(p,k,po) in enumerate((((21.5,-.5,1.9),180,9),((12.0,-7.5,1.7),140,8))): c.location=p; c.rotation_euler=(math.radians(90+po),0,math.radians(k-90)); sc.render.filepath=A_+'../pod/ff%d.png'%i; bpy.ops.render.render(write_still=True)
