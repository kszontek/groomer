# Rzeczy ruchome salonu: wlaczane przez salon_a.py (exec). Uklad rzeczy = uklad chwytu: +X przod, +Z (Blender) grzbiet dloni.
import os
_t=open(A_+'narzedzia.py',encoding='utf8').read(); N={'__name__':'narz'}; exec(_t[:_t.index('# ================= AO + ZAPIS')],N)
N['dk']('klatka4',7.48,3.92,4.62,.60); N['dk']('klatka5',7.48,3.92,4.62,.60)
CUR=None; RZ={}; NRY={}
def nr(p): NRY[p]=NRY.get(p,-1)+1; return '%s_%02d'%(p,NRY[p])
def uklad(o,x,z):
    x=Vector(x).normalized(); z=Vector(z); z=(z-x*z.dot(x)).normalized(); y=z.cross(x); T=Matrix.Identity(4)
    for i in range(3): T[i][0],T[i][1],T[i][2],T[i][3]=x[i],y[i],z[i],Vector(o)[i]
    return T
class R:
    """rzecz ruchoma; wszystko utworzone wewnatrz nalezy do niej. chwyt: wzdluz (reka obejmuje os X), piesc (os Y, pionowy uchwyt), oburacz (rece=[lewa,prawa])"""
    def __init__(s,id,rodzaj,T,masa,narz=0,nazwa=None,czubek=(0,0,0),kier=(1,0,0),chwyt='wzdluz',rece=None,pud=None,pudc=(0,0,0),bryly=None,osie=None,koniec=None,wisi=0,**kw):
        s.id,s.T,s.k,s.cz=id,T,0,''; s.d=dict(rodzaj=rodzaj,masa=masa,narz=narz,nazwa=nazwa or rodzaj,czubek=czubek,kier=kier,chwyt=chwyt,rece=rece,osie=osie or {},koniec=koniec,wisi=wisi,**kw); s.bryly=bryly
        if pud: s.bryly=[[(pudc[0]+a*pud[0],pudc[1]+b*pud[1],pudc[2]+c*pud[2]) for a in(-1,1) for b in(-1,1) for c in(-1,1)]]
    def __enter__(s):
        global CUR; s.p=CUR
        if CUR is None: CUR=s; RZ[s.id]=s
        return CUR
    def __exit__(s,*a):
        global CUR; CUR=s.p
def czesc_n(n,cz,T,zam,g):
    for me,mt in N['CZ'][(n,cz)]:
        mt=zam.get(mt,mt); d=N['MAT'].get(mt)
        if d is not None:
            k='n_'+mt
            if k not in M: M[k]=dict(tex=d.get('tex'),k=d['k'],r=d['r'],m=d.get('m',0),s=1,arm=False,nor=1,**({'p':d['p']} if 'p' in d else {}))
        else: k=mt
        m2=me.copy(); u=m2.uv_layers.new(name='UV').data; s=(d or {}).get('s',3.); v=m2.vertices
        for l in m2.loops: c=v[l.vertex_index].co; u[l.index].uv=((c.y*1.1+c.z*.6)*s,c.x*.35*s)
        m2.transform(T); o=ob(n,m2,k,g)
NAR={1:('szczotka',.11),2:('maszynka',.32),3:('nozyczki',.07),4:('suszarka',.55),5:('szampon',.45),6:('spray',.35),7:('obcinacz',.12)}
BR={1:[('x',-.066,.092,.02,.012,0),('x',.076,.147,.054,.0265,-.009)],2:[('x',-.115,.085,.024,.018,0)],4:[('y',-.08,.06,.022,.019,-.006),('x',-.075,.155,.043,.043,.088)]}
def narzedzie(id,i,T,zam={},skala=1.,rodzaj=None,**kw):
    n='narz%d'%i; ro,ma=NAR[i]; S=Matrix.Scale(skala,4); osie={}
    for (a,cz) in list(N['CZ']):
        if a==n and n+':'+cz in N['PIW']: p,o=N['PIW'][n+':'+cz]; osie[cz]=dict(p=[q*skala for q in p],os=list(o))
    kw={**dict(narz=i,czubek=tuple(q*skala for q in N['CZUB'][n]),chwyt='piesc' if i in(4,5,6) else 'wzdluz',osie=osie),**kw}
    if i in BR:
        L=[]
        for os_,a,b,ry,rz,c in BR[i]: L.append([((x,y,z+(c if i==1 else 0)) if os_=='x' and i!=4 else (x,y+c,z) if os_=='x' else (y+c,x,z)) for x in(a,b) for y in(-ry,ry) for z in(-rz,rz)])
        kw['bryly']=[[tuple(q*skala for q in p) for p in l] for l in L]
    with R(id,rodzaj or ro,T,ma*skala**2,**kw) as r:
        for (a,cz) in list(N['CZ']):
            if a==n: r.cz='' if cz=='k' else cz; czesc_n(n,cz,T@S,zam,'drobne')
def walec(o,r,z0,z1,n=12): return [(r*math.cos(a)+o[0],r*math.sin(a)+o[1],z) for z in(z0,z1) for a in np.arange(n)*2*math.pi/n]
# ---- szczotki
def szczotka_wl(p,rot,d,kol,odw=False):
    f=-1 if odw else 1; T=uklad((p[0],p[1],p[2]+(.030 if not odw else .013)),(math.cos(rot),math.sin(rot),0),(0,0,f)); h=d/2
    with R(nr('szczotka'),'szczotka_wlosiana',T,.14,narz=1,nazwa='szczotka_wlosiana',czubek=(0,0,-.03),kier=(0,0,-1),pud=(h,.029,.021),pudc=(0,0,-.009)):
        me=N['bryla'](-h,h,[(-h,0,0,.020,.0085),(-h*.6,0,.001,.0285,.0125),(0,0,.0015,.0255,.0130),(h*.6,0,.001,.0285,.0125),(h,0,0,.020,.0085)],'tmp','k','x',e=2.4,zaok=.007,N=26,seg=28); N['CZ'].pop(('tmp','k')); u=me.uv_layers.new(name='UV').data
        for l in me.loops: c=me.vertices[l.vertex_index].co; u[l.index].uv=(c.y+c.z*.5,c.x)
        me.transform(T); ob('s',me,kol,'drobne'); bm=bmesh.new(); L=int(d/.0085)
        for i in range(L):
            for j in range(6):
                x=-h+.014+(d-.028)*i/(L-1); y=(-.021+.0084*j)*(1-.25*abs(2*x/d)**4); a=rng.uniform(0,6.28); z0,z1=-.0085,-.0295-rng.uniform(0,.0015); W=[]
                for z,r_ in((z0,.0017),((z0+z1)/2,.0024),(z1,.0033)): W.append([bm.verts.new((x*(1+(.05 if z==z1 else 0))+r_*math.cos(a+k*1.2566),y*(1+(.08 if z==z1 else 0))+r_*math.sin(a+k*1.2566),z)) for k in range(5)])
                for q in(0,1):
                    for k in range(5): bm.faces.new([W[q+1][k],W[q+1][(k+1)%5],W[q][(k+1)%5],W[q][k]])
                bm.faces.new(W[2][::-1])
        bm.transform(T); zbm('w',bm,'wlosie','drobne',gl=True)
def szczotka_mala(p,poch,kol):
    x=Vector((math.sin(poch),.10,1)); T=uklad(Vector(p)+x.normalized()*.085,x,(0,-1,0)); q=lambda *a:T@Vector(a)
    with R(nr('szczotka_mala'),'szczotka_mala',T,.05,narz=1,nazwa='szczotka_mala',czubek=(.095,0,-.012),kier=(0,0,-1),pud=(.095,.012,.010),pudc=(.01,0,0)):
        rura([q(-.080,0,0),q(-.078,0,0),q(-.03,0,0),q(.02,0,0),q(.045,0,0)],[.004,.0075,.0085,.0065,.005],kol,seg=14); pud((.045,-.010,-.004),(.105,.010,.004),kol,'drobne',.003,3,T=T)
        for i in range(9):
            for j in range(4): pud((.050+i*.0058,-.0085+j*.0052,-.017),(.0525+i*.0058,-.0065+j*.0052,-.004),'wlosie','drobne',0,T=T)
def grzebien(T,d=.18,kol='chrom'):
    with R(nr('grzebien'),'grzebien',T,.06,narz=1,nazwa='grzebien',czubek=(0,-.03,0),kier=(0,-1,0),pud=(d/2,.017,.003),pudc=(0,-.012,0)):
        pud((-d/2,-.003,-.0022),(d/2,.006,.0022),kol,'drobne',.0015,2,T=T); n=int(d/.0024/1.0)
        x=-d/2+.002
        while x<d/2-.002: sz=.0011 if x<0 else .0009; pud((x-sz/2,-.030,-.0008),(x+sz/2,-.002,.0008),kol,'drobne',0,T=T); x+=.0024 if x<0 else .0036
# ---- prysznic
def sluchawka(hx,yb):
    tocz([(0,0),(.020,0),(.020,.006),(.011,.010),(.011,.040)],'chrom',T=Matrix.Translation((hx,yb,1.335))@Matrix.Rotation(math.pi/2,4,'X'),seg=20)
    T=uklad((hx,yb-.060,1.335),(0,-.10,1),(0,1,0)); q=lambda *a:T@Vector(a)
    rura([(hx+math.cos(a)*.0165,yb-.060+math.sin(a)*.0165,1.335) for a in np.linspace(-1.2,4.34,16)],.0042,'chrom',seg=8)
    with R('sluchawka','sluchawka',T,.38,narz=8,nazwa='sluchawka',czubek=(.128,0,-.030),kier=(.42,0,-.908),koniec=(-.118,0,0),bryly=[[(x,y,z) for x in(-.115,.09) for y in(-.013,.013) for z in(-.013,.013)],[(.128+a*.047,b*.047,-.012+c*.022-a*.02) for a in(-1,1) for b in(-1,1) for c in(-1,1)]]):
        rura([q(-.112,0,0),q(-.108,0,0),q(-.06,0,0),q(0,0,.001),q(.05,0,.001),q(.08,0,.0),q(.105,0,-.001),q(.125,0,-.006)],[.009,.0115,.0125,.0132,.0125,.0118,.0130,.0170],'chrom',seg=24); rura([q(-.120,0,0),q(-.110,0,0)],.0095,'n_szary' if 'n_szary' in M else 'szary',seg=16)
        for i in range(9): rura([q(-.050+i*.0085,0,0),q(-.0475+i*.0085,0,0)],.0137,'szary',seg=22)
        G=uklad(q(.128,0,-.012),T.to_3x3()@Vector((.42,0,-.908)),T.to_3x3()@Vector((0,1,0)))@Matrix.Rotation(math.pi/2,4,'Y')
        tocz(zaokr([(0,-.018),(.018,-.018),(.043,.002),(.0465,.010),(.0465,.017),(.042,.019)],.005,5),'chrom',T=G,seg=40); tocz([(.0425,.0165),(0,.0175)],'szary',T=G,seg=40)
        for r_,n in((.010,6),(.020,12),(.030,18),(.038,24)):
            for k in range(n): a=k*2*math.pi/n; tocz([(.0016,.017),(.0010,.0195),(0,.0195)],'czarny',T=G@Matrix.Translation((r_*math.cos(a),r_*math.sin(a),0)),seg=6)
# ---- miotla, szufelka, sciagaczka
def miotla_i_szufelka():
    x=.52; T=uklad((x,Y0+.075,1.030),(0,.045,-1),(0,1,0)); L=[[(a,b,c) for a in(-.38,.90) for b in(-.013,.013) for c in(-.013,.013)],[(a,b,c) for a in(.915,1.035) for b in(-.175,.175) for c in(-.022,.024)]]
    with R('miotla','miotla',T,.75,narz=9,nazwa='miotla',czubek=(1.03,0,0),kier=(0,0,1),bryly=L): czesc_n('miotla','k',T,{},'drobne')
    for xx in(x,x+.34): pud((xx-.03,Y0+.010,1.22),(xx+.03,Y0+.022,1.28),'czarny','drobne',.004); [pud((xx+s*.018-.004,Y0+.02,1.235),(xx+s*.018+.004,Y0+.085,1.265),'czarny','drobne',.002) for s in(-1,1)]
    x+=.34; T=uklad((x,Y0+.055,.98),(0,.03,-1),(0,1,0)); q=lambda *a:T@Vector(a)
    with R('szufelka','szufelka',T,.55,nazwa='szufelka',czubek=(.95,0,0),bryly=[[(a,b,c) for a in(-.30,.70) for b in(-.012,.012) for c in(-.012,.012)],[(a,b,c) for a in(.68,.965) for b in(-.145,.145) for c in(-.016,-.008)],[(a,b,c) for a in(.68,.70) for b in(-.145,.145) for c in(-.016,.09)]]+[[(a,s*b,c) for a in(.68,.94) for b in(.137,.145) for c in(-.016,.07)] for s in(-1,1)]):
        rura([q(-.30,0,0),q(-.297,0,0),q(.70,0,0)],[.008,.0115,.0115],'pl_turkus',seg=18); rura([q(-.30,0,0),q(-.18,0,0)],.0145,'czarny',seg=18); rura([q(.62,0,0),q(.70,0,0)],.0165,'czarny',seg=18)
        pud((.68,-.145,-.016),(.965,.145,-.012),'n_turkus' if 'n_turkus' in M else 'pl_turkus','drobne',.0015,T=T); pud((.68,-.145,-.016),(.684,.145,.09),'pl_turkus','drobne',.0015,T=T)
        for s in(-1,1):
            bm=bmesh.new(); f=bm.faces.new([bm.verts.new((a,s*.1415,c)) for a,c in((.682,-.014),(.962,-.014),(.955,.004),(.80,.062),(.682,.088))]); e=bmesh.ops.extrude_face_region(bm,geom=[f]); bmesh.ops.translate(bm,verts=[v for v in e['geom'] if isinstance(v,bmesh.types.BMVert)],vec=(0,s*.0035,0)); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.transform(T); zbm('b',bm,'pl_turkus','drobne',kat=40)
        pud((.958,-.143,-.017),(.972,.143,-.010),'guma','drobne',.001,T=T)
def sciagaczka(x):
    A,B_=Vector((x,YS-.05,1.30)),Vector((x,YS-.16,.18)); T=uklad(A.lerp(B_,.22),B_-A,(0,-1,0)); I=T.inverted(); lb=lambda a,b:[tuple(I@Vector((p,q,r_))) for p in(a[0],b[0]) for q in(a[1],b[1]) for r_ in(a[2],b[2])]; dl=(I@B_).x
    with R('sciagaczka','sciagaczka',T,.8,nazwa='sciagaczka',czubek=tuple(I@Vector((x,YS-.195,0))),bryly=[[(a,b,c) for a in(-.26,dl) for b in(-.013,.013) for c in(-.013,.013)],lb((x-.25,YS-.21,0),(x+.25,YS-.175,.05))]):
        rura([(x,YS-.05,1.18),(x,YS-.16,.18)],.011,'pl_turkus',seg=18); rura([(x,YS-.05,1.305),(x,YS-.05,1.30),(x,YS-.052,1.17)],[.009,.014,.014],'czarny',seg=18)
        for s in(-1,1): rura([(x,YS-.16,.18),(x+s*.02,YS-.17,.10),(x+s*.12,YS-.19,.04)],.008,'chrom')
        pud((x-.24,YS-.21,.012),(x+.24,YS-.175,.05),'stal','drobne',.004); pud((x-.25,YS-.20,0),(x+.25,YS-.19,.014),'guma','drobne',0)
# ---- kosz na smieci
def kosz_smieci():
    c=Vector((2.80,5.20,0)); T=uklad(c+Vector((0,0,.40)),(0,-1,0),(0,0,1)); kw=.9
    br=[walec((0,0),.168,-.40,-.385)]+[[(r_*math.cos(a+d),r_*math.sin(a+d),zz) for d in(-.27,.27) for r_ in(.150,.168) for zz in(-.40,.155)] for a in np.arange(12)*math.pi/6]
    with R('kosz','kosz',T,3.2,nazwa='kosz',chwyt='oburacz',rece=((0,.175,.13),(0,-.175,.13)),bryly=br,osie={'pokrywa':dict(p=(-.150,0,.165),os=(0,1,0))}) as r:
        tocz(zaokr([(0,.012),(.150,.012),(.150,.56),(.160,.56),(.160,.032),(.168,.028),(.168,0),(0,0)][::-1],.004),'stal',tuple(c),'meble',44,sk=(1,.95),kw=kw); tocz([(.1475,.012),(.1475,.565)],'czarny',tuple(c),'meble',44,sk=(1,.95),kw=kw)
        rura([(c.x+.166*math.copysign(abs(math.cos(a))**.69,math.cos(a)),c.y+.158*math.copysign(abs(math.sin(a))**.69,math.sin(a)),.030) for a in np.linspace(0,2*math.pi,41)[:-1]],.007,'czarny','meble',zam=True,seg=8)
        pud((c.x-.045,c.y-.215,.012),(c.x+.045,c.y-.150,.024),'czarny','meble',.005,3); pud((c.x-.05,c.y+.135,.53),(c.x+.05,c.y+.168,.585),'czarny','meble',.006,3)
        r.cz='pokrywa'; tocz(zaokr([(.150,.561),(.170,.561),(.172,.60),(.155,.625),(.04,.634),(0,.634)],.012,5),'czarny',tuple(c),'meble',44,sk=(1,.95),kw=kw)
# ---- suszarki
def pierscien(o,r,kol='chrom',g='drobne'): rura([(o[0]+math.cos(a)*r,o[1]+math.sin(a)*r,o[2]) for a in np.linspace(0,2*math.pi,25)[:-1]],.0032,kol,g,zam=True,seg=8)
def suszarka_stojak():
    x,y=4.40,5.36; pl='meble'; d=Vector((-.94,-.34,0)).normalized(); z0=1.272; T=uklad((x-.105,y-.03,z0),d,d.cross(Vector((0,0,1)))); h=T@Vector((-.002,.030,0))
    tocz(zaokr([(0,0),(.09,0),(.09,.012),(.02,.020),(0,.020)],.004),'czarny',(x,y,.92),pl,40); rura([(x,y,.93),(x,y,h.z-.05),(x-.01,y,h.z-.02),(x-.05,y-.012,h.z),(h.x+.028,h.y+.008,h.z)],.0065,'chrom',pl,seg=14); pierscien(h,.0275,g=pl)
    narzedzie('suszarka_00',4,T)
def suszarka_na_scianie(hx,zz):
    z0=zz-.62; x=hx[0]+.04; T=uklad((x,YW-.062,z0-.088),(1,0,0),(0,-1,0)); h=T@Vector((-.002,.030,0)); narzedzie('suszarka_01',4,T)
    pierscien(h,.0275); rura([(h.x,h.y+.0275,h.z),(h.x,YW,h.z)],.005,'chrom'); pud((h.x-.015,YW-.006,h.z-.03),(h.x+.015,YW,h.z+.03),'chrom','drobne',.002)
    for s in(0,1): rura([(hx[s],YW-.045,zz-.03),(hx[s]+.012,YW-.045,zz-.16),(hx[s]+.004*s,YW-.05,zz-.34),(hx[s]-.004,YW-.05,zz-.36),(hx[s]-.014,YW-.045,zz-.16),(hx[s]-.002,YW-.045,zz-.03)],.0045,['fiolet_l','guma'][s],seg=8)
    narzedzie(nr('obcinacz'),7,uklad((hx[4],YW-.052,zz-.030-.112),(0,0,-1),(0,-1,0)),{'blekit':'pl_czerwien'})
# ---- listwy magnetyczne
def maszynki_na_listwie(a,b,zz):
    KM=dict(czarny={},pl_fiolet={'czarny':'fiolet'},pl_blekit={'czarny':'granat'},pl_grafit={'czarny':'szary','szary':'czarny'})
    for i,k in enumerate(('czarny','pl_fiolet','pl_blekit','nozyce','pl_grafit')):
        x=a+(b-a)*(.14+.18*i)
        if k=='nozyce': narzedzie(nr('nozyczki'),3,uklad((x,YW-.0215,zz-.085),(0,0,1),(0,-1,0)))
        else: narzedzie(nr('maszynka'),2,uklad((x,YW-.018-.0168,zz-.02+(.01 if i%2 else 0)),(0,0,1),(0,-1,0)),KM[k])
def pilnik(T):
    with R(nr('pilnik'),'pilnik',T,.03,nazwa='pilnik',czubek=(.12,0,0),pud=(.09,.009,.004),pudc=(.04,0,0)): pud((-.05,-.009,-.004),(.03,.009,.004),'pl_roz','drobne',.0035,3,T=T); pud((.03,-.006,-.0012),(.13,.006,.0012),'stal','drobne',.001,2,T=T)
def drobne_na_listwie(a,b,zz):
    G=lambda i,dz:uklad((a+(b-a)*(.09+.118*i),YW-.0215,zz+dz),(0,0,1),(0,-1,0)); n3=lambda i,s,**k:narzedzie(nr('nozyczki'),3,G(i,-.085*s),skala=s,**k)
    n3(0,1.,rodzaj='nozyczki'); narzedzie(nr('obcinacz'),7,G(1,-.075),{'blekit':'czarny'},skala=.95); grzebien(uklad((a+(b-a)*(.09+.118*2)-.008,YW-.0205,zz-.05),(0,0,-1),(0,-1,0)),.19); n3(3,.86); pilnik(G(4,-.07)); n3(5,1.12); grzebien(uklad((a+(b-a)*(.09+.118*6)-.008,YW-.0205,zz-.04),(0,0,-1),(0,-1,0)),.16,'czarny'); n3(7,.78)
def wieszak_lewy(x,z):
    for s in(-1,1): rura([(x+.045+s*.022,YW-.02,z-.005),(x+.045+s*.022,YW-.058,z-.005),(x+.045+s*.022,YW-.064,z+.006)],.0035,'chrom',seg=8)
    narzedzie(nr('pudlowka'),1,uklad((x+.045,YW-.048,z-.082),(0,0,1),(0,-1,0)),skala=1.15)
# ---- wozek
def wozek():
    T=uklad((5.02,5.285,.90),(1,0,0),(0,0,1)); I=T.inverted(); lb=lambda a,b:[tuple(I@Vector((p,q,r_))) for p in(a[0],b[0]) for q in(a[1],b[1]) for r_ in(a[2],b[2])]; br=[lb((5.04,5.11,z),(5.41,5.46,z+.012)) for z in(.62,.24)]
    for z,h in((.62,.16),(.24,.12)): br+=[lb((5.04,5.11,z),(5.05,5.46,z+h)),lb((5.40,5.11,z),(5.41,5.46,z+h)),lb((5.04,5.11,z),(5.41,5.12,z+h)),lb((5.04,5.45,z),(5.41,5.46,z+h))]
    br+=[lb((xx-.02,yy-.02,0),(xx+.02,yy+.02,.86)) for xx in(5.05,5.40) for yy in(5.12,5.45)]
    with R('wozek','wozek',T,9.,nazwa='wozek',chwyt='oburacz',rece=((0,.12,0),(0,-.12,0)),bryly=br,kolka=1):
        for xx in(5.05,5.40):
            for yy in(5.12,5.45):
                rura([(xx,yy,.075),(xx,yy,.86 if xx>5.1 else .90)],.010,'stal',seg=14); tocz([(0,-.011),(.024,-.011),(.030,-.007),(.030,.007),(.024,.011),(0,.011)],'guma',T=Matrix.Translation((xx-.008,yy,.030))@Matrix.Rotation(math.pi/2,4,'X'),seg=20)
                for s in(-1,1): pud((xx-.014,yy+s*.014-.0012,.024),(xx+.008,yy+s*.014+.0012,.074),'chrom','drobne',.001)
                pud((xx-.014,yy-.0152,.070),(xx+.012,yy+.0152,.076),'chrom','drobne',.001); tocz(zaokr([(.0,.855),(.0125,.855),(.0125,.868),(0,.872)],.003),'czarny',(xx,yy,0) if xx>5.1 else (xx,yy,.04),seg=16)
        rura([(5.05,5.12,.885),(5.02,5.12,.90),(5.02,5.45,.90),(5.05,5.45,.885)],.0105,'stal',seg=14); rura([(5.02,5.17,.90),(5.02,5.40,.90)],.0145,'czarny',seg=18)
        koszyk_(5.04,5.11,5.41,5.46,.62,.16,'bialy'); koszyk_(5.04,5.11,5.41,5.46,.24,.12,'bialy')
# ---- sloiki: smakolyki, waciki
def sloiki():
    if 'szklo' not in M: m('szklo',None,(.86,.90,.90),r=.04,p=.86); m('ciastko',None,(.46,.25,.10),r=.85); m('wacik',None,(.86,.85,.82),r=1)
    for id,na,x,y,nz in(('smakolyki','smakolyki',4.19,5.075,11),('waciki','waciki',3.87,5.06,12)):
        T=uklad((x,y,.92+.075),(0,-1,0),(1,0,0)); T=uklad((x,y,.92+.075),(0,-1,0),(Vector((0,-1,0)).cross(Vector((0,0,1)))))
        with R(id,na,T,.7 if nz==11 else .4,narz=nz,nazwa=na,chwyt='piesc',czubek=(0,.07,0),kier=(0,1,0),bryly=[[(p[0],p[2],p[1]) for p in walec((0,0),.050,-.075,.085,10)]],osie={'pokrywka':dict(p=(0,.066,0),os=(0,1,0),zdejmij=1)}) as r:
            tocz(zaokr([(0,0),(.047,0),(.048,.115),(.042,.128),(.042,.142),(.0395,.142),(.0395,.127),(.0455,.114),(.0445,.005),(0,.005)],.004,3),'szklo',(x,y,.92),seg=40)
            for i in range(26 if nz==11 else 34):
                a=rng.uniform(0,6.28); rr=.030*math.sqrt(rng.uniform(0,1)); z=.92+.012+.0036*i*(1 if nz==11 else .85); P=Matrix.Translation((x+rr*math.cos(a),y+rr*math.sin(a),z))@Matrix.Rotation(rng.uniform(0,6.28),4,'Z')@Matrix.Rotation(rng.uniform(-.5,.5),4,'X')
                if nz==11:
                    q=lambda *p_:P@Vector(p_); rura([q(-.009,0,0),q(.009,0,0)],.0038,'ciastko',seg=8)
                    for sx in(-1,1):
                        for sy in(-1,1): bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=8,v_segments=6,radius=.0052); bm.transform(P@Matrix.Translation((sx*.010,sy*.0036,0))); zbm('c',bm,'ciastko','drobne',gl=True)
                else: bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=2,radius=.0115); [setattr(v,'co',v.co*(1+rng.uniform(-.09,.09))) for v in bm.verts]; bm.transform(P); zbm('c',bm,'wacik','drobne',gl=True)
            r.cz='pokrywka'; tocz(zaokr([(.0445,.128),(.0465,.128),(.0465,.150),(.040,.153),(0,.153)],.003),'stal',(x,y,.92),seg=40); tocz(zaokr([(.006,.152),(.006,.158),(.011,.164),(.010,.172),(0,.174)],.004),'chrom',(x,y,.92),seg=24)
# ---- lada
def na_ladzie(lz):
    T=uklad((4.57,-.95,lz+.010),(1,0,0),(0,0,1))
    with R('klawiatura','klawiatura',T,.55,nazwa='klawiatura',chwyt='oburacz',rece=((0,.22,0),(0,-.22,0)),pud=(.07,.22,.010)):
        pud((4.50,-1.17,lz),(4.64,-.73,lz+.014),'czarny','drobne',.005,3)
        for i in range(6):
            x0=4.509+i*.0212; y=-1.162; W=[15,15,15,14,13,9][5-i] if i else 9
            sz=[.0262]*15 if i else [.034,.026,.034,.15,.034,.026,.034,.030,.030]
            for w in sz: pud((x0,y,lz+.013),(x0+.0178,y+w-.0032,lz+.0205),'szary','drobne',.0022,2); y+=w
    T=uklad((4.575,-.62,lz+.016),(1,0,0),(0,0,1))
    with R('mysz','mysz',T,.09,nazwa='mysz',pud=(.055,.030,.015)):
        me=N['bryla'](-.055,.055,[(-.055,0,-.004,.026,.012),(-.02,0,0,.0315,.0175),(.02,0,-.002,.029,.0150),(.055,0,-.006,.0245,.0095)],'tmp','k','x',e=2.5,zaok=.010,N=30,seg=36); N['CZ'].pop(('tmp','k')); me.transform(T); ob('m',me,'czarny','drobne'); pud((.012,-.0025,.008),(.030,.0025,.0165),'szary','drobne',.002,3,T=T); pud((.0,-.0004,.010),(.054,.0004,.0150),'guma','drobne',0,T=T)
    c=Vector((4.62,-1.34,lz)); T=uklad(c+Vector((.0,-.0,.046)),(1,0,0),Vector((1,0,0)).cross(Vector((0,0,1))))
    with R('kubek','kubek',T,.36,nazwa='kubek',chwyt='piesc',czubek=(.038,.046,0),kier=(0,1,0),bryly=[[(p[0],p[2],p[1]) for p in walec((0,0),.038,-.046,.046,10)],[(a,b,d) for a in(-.006,.006) for b in(-.028,.028) for d in(.034,.068)]]):
        tocz(zaokr([(0,0),(.030,0),(.036,.006),(.0385,.092),(.0350,.092),(.0325,.010),(0,.008)],.003,4),'pl_turkus',tuple(c),seg=48); rura([(c.x,c.y-.036,lz+.076),(c.x,c.y-.052,lz+.077),(c.x,c.y-.066,lz+.064),(c.x,c.y-.068,lz+.046),(c.x,c.y-.060,lz+.028),(c.x,c.y-.036,lz+.018)],0,'pl_turkus',plask=(.0065,.0045),up=(1,0,0)); tocz([(0,.074),(.0352,.074)],'n_kawa',tuple(c),seg=40)
    T=Matrix.Translation((4.93,-1.45,lz+.034))@Matrix.Rotation(.45,4,'Y')@Matrix.Rotation(math.pi,4,'Z')
    with R('terminal','terminal',T,.38,nazwa='terminal',pud=(.085,.042,.018)):
        pud((-.085,-.041,-.014),(.085,.041,.016),'czarny','drobne',.010,4,T=T); pud((.012,-.033,.0155),(.076,.033,.0168),'n_ekranik','drobne',.0005,T=T)
        for i in range(4):
            for j in range(3): pud((-.070+i*.0175,-.028+j*.0195,.015),(-.058+i*.0175,-.011+j*.0195,.0185),['szary','szary','szary','szary'][i] if i else ['pl_zielen','pl_zolty','pl_czerwien'][j],'drobne',.0015,2,T=T)
    pud((4.90,-1.50,lz),(4.99,-1.40,lz+.012),'czarny','drobne',.004)
    T=uklad((4.85,-1.70,lz+.004),(1,0,0),(0,0,1))
    with R('kartki','kartki',T,.12,nazwa='kartki',pud=(.13,.10,.003)):
        for i in range(4): pud((-.13,-.10,-.004+i*.0013),(.13,.10,-.0029+i*.0013),'papier','drobne',0,T=T@Matrix.Rotation([.02,-.03,.012,0][i],4,'Z'))
    T=uklad((4.865,-1.69,lz+.0125),(.13,.06,0),(0,0,1))
    with R('dlugopis','dlugopis',T,.015,nazwa='dlugopis',czubek=(.07,0,0),pud=(.07,.0045,.0045)): q=lambda *a:T@Vector(a); rura([q(-.068,0,0),q(-.066,0,0),q(.045,0,0),q(.058,0,0)],[.003,.0045,.0045,.0038],'pl_blekit',seg=14); rura([q(.058,0,0),q(.070,0,0)],[.0036,.0008],'chrom',seg=12); pud((-.066,-.0012,.0045),(-.025,.0012,.0062),'chrom','drobne',.0004,T=T)
    c=(3.86,-.95); T=uklad((*c,.67),(1,0,0),(0,0,1)); br=[walec((0,0),.19,-.05,.04),walec((0,0),.03,-.56,-.05,6)]+[[(math.cos(a*1.2566+.3)*r_-math.sin(a*1.2566+.3)*s*.026,math.sin(a*1.2566+.3)*r_+math.cos(a*1.2566+.3)*s*.026,zz-.67) for r_ in(.02,.295) for s in(-1,1) for zz in(.0,.10)] for a in range(5)]
    with R('stolek','stolek',T,6.5,nazwa='stolek',chwyt='oburacz',rece=((0,.19,-.01),(0,-.19,-.01)),bryly=br,kolka=1,siedzisko=.04):
        tocz(zaokr([(0,.62),(.17,.62),(.192,.645),(.192,.675),(.175,.703),(.10,.708),(0,.704)],.02,6),'n_skaj',(*c,0),'meble',56); rura([(c[0]+.1935*math.cos(a),c[1]+.1935*math.sin(a),.660) for a in np.linspace(0,2*math.pi,49)[:-1]],.0035,'n_skaj','meble',zam=True,seg=8); tocz(zaokr([(.045,.60),(.16,.608),(.16,.62),(0,.62)],.004),'czarny',(*c,0),'meble',30)
        tocz([(.027,.10),(.027,.34),(.024,.345),(.016,.345),(.016,.61)],'chrom',(*c,0),'meble',30); tocz([(.0285,.12),(.0285,.33)],'czarny',(*c,0),'meble',30); rura([(c[0]+.02,c[1],.585),(c[0]+.10,c[1]-.03,.580),(c[0]+.15,c[1]-.05,.575)],[.004,.004,.007],'czarny','meble')
        for a in range(5):
            q=a*1.2566+.3; C_,S_=math.cos(q),math.sin(q); rura([(c[0],c[1],.115),(c[0]+.15*C_,c[1]+.15*S_,.100),(c[0]+.262*C_,c[1]+.262*S_,.076),(c[0]+.272*C_,c[1]+.272*S_,.070)],[.022,.017,.014,.010],'chrom','meble',seg=14)
            for s in(-1,1): tocz(zaokr([(0,-.008),(.025,-.008),(.025,.008),(0,.008)],.004),'guma',g='meble',T=Matrix.Translation((c[0]+.27*C_-S_*s*.013,c[1]+.27*S_+C_*s*.013,.0255))@Matrix.Rotation(q,4,'Z')@Matrix.Rotation(math.pi/2,4,'X'),seg=20)
# ---- krzesla dla klientow (statyczne; po kupnie "fotele" zastapione)
KRZ=[(6.05,-2.33),(6.75,-2.33)]
def krzesla():
    m('n_skaj',None,(.035,.034,.036),r=.55) if 'n_skaj' not in M else 0
    for x,y in KRZ:
        T=Matrix.Translation((x,y,0)); q=lambda *a:T@Vector(a); g='krzesla'
        for z0,yy,pr in((0,0,0),):
            bm=bmesh.new(); NU,NV=14,30; V=[]
            for j in range(NV+1):
                t=j/NV; # siedzisko -> oparcie, sklejka gieta
                if t<.5: u=t/.5; py=.22-.40*u; pz=.455-.012*math.sin(u*math.pi)-.01*u+.010*(1-u)**8*-1
                else: u=(t-.5)/.5; py=-.18-.09*math.sin(min(1,u*1.6)*1.57)-.055*u; pz=.445+.42*max(0,u-.10)/.9+.012*math.sin(min(1,u*3)*3.14)
                w=.215-.020*t-.02*(abs(2*t-1)**6); r=[]
                for i in range(NU+1): s=2*i/NU-1; r.append(bm.verts.new((s*w*(1-.06*0),py+(.030*s*s*(1 if t>.5 else 0)),pz+(.014*s*s*(1 if t<=.5 else 0)))))
                V.append(r)
            for j in range(NV):
                for i in range(NU): bm.faces.new([V[j][i],V[j+1][i],V[j+1][i+1],V[j][i+1]])
            bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bmesh.ops.solidify(bm,geom=bm.faces[:],thickness=.011); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.transform(T); zbm('sk',bm,'dab',g,kat=45)
        for s in(-1,1):
            rura([q(s*.21,.21,.006),q(s*.185,.17,.425),q(s*.18,.13,.436),q(s*.18,-.12,.428),q(s*.18,-.16,.42),q(s*.21,-.25,.006)],.0095,'czarny',g,seg=12)
            for yy in(.21,-.25): tocz([(0,0),(.012,0),(.012,.016),(0,.018)],'guma',tuple(q(s*.21,yy,0)),g,seg=12)
        rura([q(-.18,.08,.432),q(.18,.08,.432)],.008,'czarny',g); rura([q(-.18,-.09,.424),q(.18,-.09,.424)],.008,'czarny',g)
def DRZWICZKI():
    for i in range(6): czesc_n('klatka%d'%i,'k',Matrix.Translation((0,0,.62 if i==5 else 0)),{'druty':'druty','krem':'kremowy'},'dyn_klatka%d'%i)
# ---- ulepszenia
class US(R):
    """kontener statyczny: wszystko trafia do grupy g"""
    def __init__(s,g): s.id=g; s.g=g; s.k,s.cz=0,''; s.bryly=None
    def __enter__(s):
        global CUR; s.p=CUR; CUR=s; return s
def palma(px_,py_,pz_,s=1.,n=22,dl=(.75,1.25)):
    for i in range(n):
        a=i*2.399+rng.normal()*.2; L=rng.uniform(*dl)*s; st=rng.uniform(.25,.95); d=np.array([math.cos(a),math.sin(a)]); p0=np.array([px_+d[0]*.04*s,py_+d[1]*.04*s,pz_]); H=L*(1.15-.35*st); pts=[p0+np.array([d[0]*st*L*.75*t**1.35,d[1]*st*L*.75*t**1.35,H*1.15*(t-.50*st*t**2.6)]) for t in np.arange(15)/14]
        rura(pts,[(.006*(1-.8*k/14)+.001)*s for k in range(15)],'lodyga',seg=5); bm=bmesh.new()
        for k in np.arange(4.5,14.2,.42):
            i0=min(13,int(k)); f=k-i0; p=pts[i0]*(1-f)+pts[min(14,i0+1)]*f; t_=pts[min(14,i0+1)]-pts[i0]; t_/=np.linalg.norm(t_)+1e-9; s_=np.cross(t_,[0,0,1]); s_/=np.linalg.norm(s_)+1e-9; n_=np.cross(s_,t_)
            for e in(-1,1):
                l=.23*s*math.sin(min(1,(k-3.6)/10.6)*2.75+.25)*rng.uniform(.85,1.1); dr=(s_*e*.80+t_*.62+n_*.12); dr/=np.linalg.norm(dr); w=np.cross(dr,n_); w/=np.linalg.norm(w); w*=.0095*s; Z=lambda q:np.array([0,0,l*q]); v=[bm.verts.new(x) for x in(p,p+dr*l*.35+w,p+dr*l*.7+w*.8-Z(.07),p+dr*l-Z(.24),p+dr*l*.7-w*.8-Z(.07),p+dr*l*.35-w)]; bm.faces.new([v[0],v[1],v[5]]); bm.faces.new([v[1],v[2],v[4],v[5]]); bm.faces.new([v[2],v[3],v[4]])
        zbm('lisc',bm,'lisc','x',gl=True)
def fikus(px_,py_,pz_,h=1.1,n=170):
    """drzewko: pien + duze owalne liscie"""
    rura([(px_,py_,pz_),(px_+.02,py_-.01,pz_+h*.4),(px_-.01,py_+.02,pz_+h*.75),(px_+.01,py_,pz_+h)],[.016,.013,.010,.005],'drewno_u',seg=9); bm=bmesh.new()
    for i in range(n):
        t=rng.uniform(.38,1.02); a=i*2.399; R_=.34*math.sin(min(1,(t-.30)/.72)*2.6)*rng.uniform(.45,1.); c=np.array([px_+math.cos(a)*R_,py_+math.sin(a)*R_,pz_+h*t+rng.normal()*.03]); d=np.array([math.cos(a),math.sin(a),rng.uniform(-.5,.45)]); d/=np.linalg.norm(d); w=np.cross(d,[0,0,1]); w/=np.linalg.norm(w); u=np.cross(w,d); l=rng.uniform(.10,.16); W=.036*l/.13
        P=[c,c+d*l*.3+w*W-u*.004,c+d*l*.65+w*W*.85-u*.012,c+d*l-u*.035,c+d*l*.65-w*W*.85-u*.012,c+d*l*.3-w*W-u*.004]; m1,m2=c+d*l*.3-u*.010,c+d*l*.65-u*.020; v=[bm.verts.new(x) for x in P+[m1,m2]]
        for f in((0,1,6),(1,2,7,6),(2,3,7),(3,4,7),(4,5,6,7),(5,0,6)): bm.faces.new([v[q] for q in f])
    zbm('lisc',bm,'lisc_f','x',gl=True)
def doniczka(x,y,z,r,h,mt='donica'): tocz(zaokr([(0,0),(r*.72,0),(r,h*.9),(r*1.06,h*.9),(r*1.06,h),(r*.92,h),(r*.9,h*.88),(0,h*.88)],.006*min(1,r/.1)),mt,(x,y,z),seg=36); tocz([(0,h*.885),(r*.9,h*.885)],'ziemia',(x,y,z),seg=20)
OBR=[(.55,2.27),(1.25,2.27),(1.95,2.27)]
def ulepszenia():
    m('obrazy','obrazy',r=.55,arm=False,nor=0,uv='wlasne'); m('lisc_f',None,(.045,.13,.035),r=.32); m('led',None,(1,1,1),r=.5,emis=20); m('welur',None,(.055,.17,.17),r=.85)
    with US('u_lampa'):
        x,y,z=1.50,1.54,2.42; pud((x-.62,y-.30,z),(x+.62,y+.30,z+.045),'bialy','x',.012,3); pud((x-.58,y-.26,z-.004),(x+.58,y+.26,z+.004),'led','x',.002,1)
        for sx in(-1,1):
            for sy in(-1,1): rura([(x+sx*.52,y+sy*.22,z+.04),(x+sx*.50,y+sy*.20,ZS)],.0016,'chrom',seg=6)
        pud((x-.54,y-.05,ZS-.03),(x+.54,y+.05,ZS),'bialy','x',.004); rura([(x+.1,y,ZS-.02),(x+.12,y+.02,z+.2),(x+.1,y,z+.04)],.003,'czarny',seg=6)
    with US('u_fotele'):
        for x,y in KRZ:
            def kub(a,b,f,mt='welur'):
                pud((x+a[0],y+a[1],a[2]),(x+b[0],y+b[1],b[2]),mt,'x',f,6)
            kub((-.33,-.30,.15),(.33,.32,.32),.035); kub((-.25,-.20,.30),(.25,.34,.45),.055); kub((-.33,-.34,.15),(.33,-.16,.86),.07); kub((-.25,-.20,.44),(.25,-.08,.80),.05)
            for s in(-1,1): kub((s*.35-.05,-.32,.15),(s*.35+.05,.32,.60),.045)
            for sx in(-1,1):
                for sy in(-1,1): rura([(x+sx*.29,y+sy*.26,.16),(x+sx*.32,y+sy*.29,.004)],[.016,.010],'drewno_u',seg=12)
    with US('u_obrazy'):
        for i,(x,z) in enumerate(OBR):
            w,h=.27,.36; Y=YS-.004; pud((x-w,Y-.028,z-h),(x+w,Y,z+h),'dab_c','x',.004); pud((x-w+.018,Y-.0295,z-h+.018),(x+w-.018,Y-.02,z+h-.018),'papier','x',0)
            bm=bmesh.new(); u=bm.loops.layers.uv.new('UV'); a,b=w-.055,h-.06; f=bm.faces.new([bm.verts.new((x+p*a,Y-.0305,z+q*b)) for p,q in((-1,-1),(1,-1),(1,1),(-1,1))])
            for l,(p,q) in zip(f.loops,((0,0),(1,0),(1,1),(0,1))): l[u].uv=((i+.02+.96*p)/3,q)
            zbm('ob',bm,'obrazy','x')
    with US('u_klatki2'):
        for dz in(0,.62):
            for g_ in('@u_klatki2',): st=len(GR.get(g_,[]))
            klatka(7.48,8.30,3.92,4.62,.60,'szary')
            for o in GR['@u_klatki2'][st:]: o.data.transform(Matrix.Translation((0,0,dz)))
    with US('u_regal'):
        x0,x1,y0,y1=X0+.02,X0+.42,1.10,2.70
        for y in(y0,y1-.03,(y0+y1)/2-.015): pud((x0,y,0),(x1,y+.03,2.0),'dab','x',.003,obr=1)
        for z in(.10,.52,.94,1.36,1.97): pud((x0,y0,z),(x1,y1,z+.028),'dab','x',.003)
        pud((x0,y0,.0),(x0+.012,y1,2.0),'dab_c','x',.002)
        for j,z in enumerate((.128,.548,.968,1.388)):
            for s in(0,1):
                y=y0+.10+s*.80
                if (j+s)%2==0:
                    kol=[['blekit','biel'],['mieta','pudrowy'],['bursztyn','grafit'],['lila','roz']][(j*2+s)%4]
                    for i in range(5):
                        for r_ in(0,1): butla(['pompka','klik','spray'][(j+s)%3],kol[r_],(j*5+s*3+i%2)%16,(x0+.14+.13*r_,y+i*.125,z),.21,.040,rot=math.pi/2+.75,kor='pl_biel')
                else:
                    for i in range(3):
                        c=[ 'pl_zolty','pl_turkus','pl_czerwien','pl_biel','dab','pl_fiolet'][(i+j*2+s)%6]; pud((x0+.06,y-.02+i*.215,z),(x0+.30,y+.16+i*.215,z+.27-.03*(i%2)),c,'x',.004); T_=Matrix.Translation((x0+.02,y+.07+i*.215,0)); etykieta((i*3+j)%16,.29,z+.05,z+.20,(x0+.011,y+.07+i*.215,0),(1,1),math.pi/2,14)
    with US('u_rosliny'):
        doniczka(-1.93,3.55,0,.19,.36,'pl_biel'); fikus(-1.93,3.55,.33,1.45,230)
        doniczka(7.98,-2.32,0,.17,.32); palma(7.98,-2.32,.28,.85,20)
        doniczka(.20,Y0+.24,1.90,.07,.12,'pl_turkus'); palma(.20,Y0+.24,1.99,.32,14); pud((-.25,Y0+.01,1.87),(.65,Y0+.24+.12,1.90),'dab','x',.004)
        doniczka(-.02,Y0+.20,1.90,.055,.10,'pl_biel'); fikus(-.02,Y0+.20,1.98,.30,34)
        doniczka(4.98,.02,.93,.05,.085,'pl_biel'); palma(4.98,.02,1.0,.22,12)
        for o in GR['@u_rosliny']: pass
    for g_ in [k for k in GR if k.startswith('@u_')]: GR[g_[1:]]=GR.pop(g_)
def kolizje():
    """bryly wypukle ze statycznych obiektow (przed scaleniem) -> [grupa,[punkty]]"""
    out=[]; K8=[k for k in KD if min(abs(q) for q in k)>.1]
    def dod(g,P): out.append((g,[gd(p) for p in P]))
    def bx(g,a,b): dod(g,[(x,y,z) for x in(a[0],b[0]) for y in(a[1],b[1]) for z in(a[2],b[2])])
    for g,l in GR.items():
        if g in('podloga','ulica','druty','sciany') or g.startswith('dyn') or g in('u_obrazy','u_lampa','u_klatki2'): continue
        for o in l:
            n=o.name.split('.')[0]
            if n in('trd','trg','lisc','ob','e','pod','rec','w'): continue
            V=np.array([v.co for v in o.data.vertices]); lo,hi=V.min(0),V.max(0); e=np.sort(hi-lo)
            if e[2]<.05 or e[1]<.008 or (n=='r' and (e[1]<.02 or e[1]>.12)): continue
            if n=='p' : P=[V[int(np.argmax(V@np.array(k)))] for k in K8]
            else: P=[V[int(np.argmax(V@np.array(k)))] for k in KD]
            dod(g if g.startswith('u_') or g=='krzesla' else 'baza',np.unique(np.round(P,4),axis=0))
    # reczne: podloga, sciany (grube), rama okna, stol: slup i ramie, kosz na szampony, klatki, transporter
    b='baza'; bx(b,(X0-.5,-30,-.5),(12.2,34,0)); bx(b,(12.2,-30,-.7),(24,34,-.15)); bx(b,(X0-.4,YS-.010,0),(XO+.3,YS+.4,ZS)); bx(b,(X0-.4,Y0-.4,0),(XO+.3,Y0+.010,ZS)); bx(b,(X0-.4,Y0-.4,0),(X0+.010,YS+.4,ZS)); bx(b,(X0-.4,Y0-.4,ZS),(XO+.4,YS+.4,ZS+.4))
    bx(b,(XO-.012,-1.0,0),(XO+GL,YS,ZP+.035)); bx(b,(XO+.10,-1.0,ZP),(XO+.19,YS,2.95)); bx(b,(XO,Y0,2.24),(XO+GL,-1.0,ZS)); bx(b,(XO,Y0,0),(XO+GL,-2.24,ZS)); bx(b,(XO,-1.06,0),(XO+GL,-.94,2.95))
    bx(b,(AX+.02,AY-.02,TZ+1.15),(AX+.52,AY+.02,TZ+1.19)); bx(b,(AX-.02,AY-.02,TZ),(AX+.02,AY+.02,TZ+1.1)); bx(b,(1.02,1.22,.10),(1.98,1.86,TZ-.07))
    bx(b,(kx0,yb-.11,kz-.004),(kx1,yb,kz+.002)); bx(b,(kx0,yb-.114,kz),(kx1,yb-.108,kz+.07)); [bx(b,(x-.003,yb-.11,kz),(x+.003,yb,kz+.07)) for x in(kx0,kx1)]
    def kl(g,x0,x1,y0,y1,h,dz=0,gr=.012): bx(g,(x0,y0,dz),(x1,y1,dz+.045)); bx(g,(x0,y0,dz+h-gr),(x1,y1,dz+h)); bx(g,(x1-gr,y0,dz),(x1,y1,dz+h)); bx(g,(x0,y0,dz),(x1,y0+gr,dz+h)); bx(g,(x0,y1-gr,dz),(x1,y1,dz+h))
    kl(b,7.48,8.30,3.02,3.78,.60); kl(b,7.40,8.30,.72,1.50,.62); kl(b,7.34,8.30,-.42,.56,.62); kl(b,7.50,8.28,1.86,2.46,.60,gr=.03); [kl('u_klatki2',7.48,8.30,3.92,4.62,.60,z) for z in(0,.62)]
    return out
# ---- zapis
KD=[Vector(v).normalized() for v in [(a,b,c) for a in(-1,0,1) for b in(-1,0,1) for c in(-1,0,1) if a or b or c]]
def gd(v): return [round(float(v[0]),5),round(float(v[2]),5),round(float(-v[1]),5)]
def dop_(BIN,a): a=np.ascontiguousarray(a); o=len(BIN); BIN.extend(a.tobytes()); BIN.extend(b'\0'*(-len(BIN)%4)); return [o,a.size,a.dtype.name]
def siatki_z(L,I,BIN,mata=None):
    """L: obiekty (geometria w swiecie), I: macierz swiat->uklad; laczy wg (cz,material)"""
    G={}
    for o in L:
        me=o.data; me.calc_loop_triangles(); nl=len(me.loops); t=np.empty(len(me.loop_triangles)*3,int); me.loop_triangles.foreach_get('loops',t); vi=np.empty(nl,int); me.loops.foreach_get('vertex_index',vi); co=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',co); co=co.reshape(-1,3)[vi]; no=np.empty(nl*3); me.corner_normals.foreach_get('vector',no); no=no.reshape(-1,3); u=np.zeros(nl*2); me.uv_layers['UV'].data.foreach_get('uv',u) if 'UV' in me.uv_layers else 0; u=u.reshape(-1,2)
        n=o.material_slots[0].material.name; d=M[n]; A=np.array(I); c=co@A[:3,:3].T+A[:3,3]; q=no@A[:3,:3].T; G.setdefault((o['cz'],n),[]).append((c[t],q[t],u[t]*(1 if d.get('uv') else d['s'])))
    out=[]
    for (cz,n),l in G.items():
        c,q,u=[np.concatenate([x[i] for x in l]) for i in range(3)]; K=np.concatenate([np.round(c,5),np.round(q*127),np.round(u,4)],1); _,i,inv=np.unique(K,axis=0,return_index=True,return_inverse=True); c,q,u=c[i],q[i],u[i]; q/=np.maximum(np.linalg.norm(q,axis=1,keepdims=True),1e-9)
        sw=lambda a:np.stack([a[:,0],a[:,2],-a[:,1]],1)
        out.append(dict(cz=cz,m=n,p=dop_(BIN,sw(c).astype(np.float32)),nr=dop_(BIN,sw(q).astype(np.float32)),uv=dop_(BIN,np.stack([u[:,0],1-u[:,1]],1).astype(np.float32)),i=dop_(BIN,inv.ravel().astype(np.int32))))
    return out
def eksport_ruchome():
    from mathutils import Matrix as Mx
    BIN=bytearray(); J=[]
    for id,r in RZ.items():
        L=GR.pop('@'+id); I=r.T.inverted(); d=r.d; e=dict(id=id,**{k:v for k,v in d.items() if k not in('czubek','kier','rece','koniec','osie')})
        T=r.T; e['dom']=sum([gd(T.col[0]),gd(T.col[2]),gd(-T.col[1]),gd(T.col[3])],[]); e['czubek']=gd(d['czubek']); e['kier']=gd(d['kier']); e['rece']=[gd(p) for p in d['rece']] if d['rece'] else None; e['koniec']=gd(d['koniec']) if d['koniec'] else None; e['osie']={k:dict(p=gd(v['p']),os=gd(v['os']),zdejmij=v.get('zdejmij',0)) for k,v in d['osie'].items()}
        e['gora']=[0,1,0] if d['chwyt']!='piesc' else [0,0,-1]; e['siatki']=siatki_z(L,I,BIN)
        if r.bryly is None:
            V=np.concatenate([np.array([v.co for v in o.data.vertices]) for o in L]); A=np.array(I); V=V@A[:3,:3].T+A[:3,3]; h=[V[int(np.argmax(V@np.array(k)))] for k in KD]; r.bryly=[h]
        e['kol']=[dop_(BIN,np.unique(np.array([gd(p) for p in b],np.float32),axis=0)) for b in r.bryly]; V=np.concatenate([np.array([v.co for v in o.data.vertices]) for o in L]); A=np.array(I); V=V@A[:3,:3].T+A[:3,3]; lo,hi=V.min(0),V.max(0); e['aabb']=[gd(lo),gd(hi)]
        J.append(e)
        for o in L: o.hide_render=True
    W=A_+'../dane/salon/'; os.makedirs(W,exist_ok=True); mu={s['m'] for e in J for s in e['siatki']}
    open(W+'ruchome.bin','wb').write(BIN); json.dump(dict(mat={k:{q:M[k].get(q) for q in('tex','k','r','m','arm','nor','p')} for k in sorted(mu)},rzeczy=J),open(W+'ruchome.json','w'),separators=(',',':'))
    tr=sum(s['i'][1]//3 for e in J for s in e['siatki']); print('RUCHOME',len(J),'trojkaty',tr,'MB',len(BIN)/1e6); print(sorted([(sum(s['i'][1]//3 for s in e['siatki']),e['id']) for e in J])[-12:])
