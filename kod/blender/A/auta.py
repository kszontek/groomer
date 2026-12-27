# Samochody osobowe (sedan, suv, kompakt) + kolo -> dane/salon/auta.json/.bin.  blender -b --factory-startup -P auta.py [-- podglad]
# Srodek na jezdni, przod +X. Dla kazdego nadwozia dwa poziomy: _sedan (blisko), _sedan_d (daleko). Bez marek.
KOD=open('D:/gra/groomer_prace/A/blender/meble.py',encoding='utf8').read(); exec(KOD[:KOD.index("exec(open(A_+'meble_lista.py'")]); _l=open(A_+'meble_lista2.py',encoding='utf8').read(); exec(_l[_l.index('def miek('):_l.index('# ============ MAGAZYN / PRACA')])
_k=open(A_+'kurier.py',encoding='utf8').read(); exec(_k[_k.index('def powl('):_k.index('def odwroc(')]); from mathutils.bvhtree import BVHTree
m('lak',None,(.4,.4,.4),r=.3); m('a_szyba',None,(.010,.012,.014),r=.04); m('a_plastik',None,(.022,.023,.025),r=.55); m('a_guma',None,(.016,.016,.017),r=.85); m('a_felga',None,(.50,.51,.52),r=.28,me=.7); m('a_spod',None,(.010,.010,.010),r=.9); m('a_chrom',None,(.70,.71,.72),r=.12,me=.9); m('a_reflektor',None,(.10,.11,.12),r=.05); m('a_soczewka',None,(.85,.88,.92),r=.08); m('a_lampa_t',None,(.26,.006,.006),r=.07); m('a_kierunek',None,(.45,.13,.01),r=.08); m('a_tablica',None,(.72,.72,.68),r=.4); m('a_znaki',None,(.03,.05,.16),r=.5)
from numpy import interp
_X=np.linspace(-2.6,2.6,1041)
def gl_(p,s):
    xs,ys=zip(*sorted(p)); y=interp(_X,xs,ys)
    if s: k=np.exp(-.5*(np.arange(-90,91)*(_X[1]-_X[0])/s)**2); k/=k.sum(); y=np.convolve(np.pad(y,90,mode='edge'),k,'valid')
    return y
NAD=dict(
 sedan=dict(L=(-2.36,2.34),H=[(-2.36,.62),(-2.33,.88),(-2.22,1.00),(-1.80,1.055),(-1.00,1.375),(-.45,1.445),(.05,1.44),(.42,1.385),(1.24,.985),(1.95,.83),(2.22,.72),(2.31,.58),(2.34,.50)],W=[(-2.36,.70),(-2.28,.80),(-2.0,.865),(-1.2,.905),(0,.91),(1.3,.905),(1.9,.86),(2.18,.76),(2.34,.60)],belt=[(-2.4,1.02),(-1.6,.985),(0,.945),(1.3,.90),(2.4,.80)],kx=(1.42,-1.38),kr=.33,dol=.20,szyba_p=(.44,1.20),szyba_t=(-1.74,-1.03),okna=((.98,-.02),(-.09,-.80),(-.86,-1.40)),slup=1,lean=.40,dach_r=.13),
 suv=dict(L=(-2.20,2.24),H=[(-2.20,.60),(-2.18,.98),(-2.10,1.12),(-1.72,1.545),(-1.30,1.615),(-.4,1.635),(.10,1.61),(.42,1.545),(1.16,1.095),(1.85,.97),(2.10,.86),(2.20,.66),(2.24,.55)],W=[(-2.2,.74),(-2.12,.83),(-1.8,.885),(-1.1,.92),(0,.925),(1.2,.92),(1.8,.88),(2.08,.79),(2.24,.62)],belt=[(-2.4,1.13),(-1.6,1.115),(0,1.065),(1.2,1.01),(2.4,.90)],kx=(1.36,-1.30),kr=.36,dol=.27,szyba_p=(.45,1.11),szyba_t=(-2.06,-1.745),okna=((.92,-.02),(-.09,-.84),(-.92,-1.62)),slup=1,lean=.33,dach_r=.13),
 kompakt=dict(L=(-2.10,2.10),H=[(-2.10,.60),(-2.08,.86),(-2.02,1.02),(-1.62,1.375),(-1.28,1.435),(-.4,1.47),(.05,1.455),(.36,1.40),(1.10,.985),(1.74,.86),(1.98,.75),(2.07,.60),(2.10,.50)],W=[(-2.1,.70),(-2.02,.79),(-1.75,.85),(-1.1,.89),(0,.895),(1.2,.89),(1.7,.85),(1.95,.76),(2.10,.60)],belt=[(-2.4,1.02),(-1.6,1.0),(0,.945),(1.1,.90),(2.4,.80)],kx=(1.29,-1.31),kr=.32,dol=.20,szyba_p=(.40,1.05),szyba_t=(-1.97,-1.645),okna=((.86,-.06),(-.13,-.82),(-.89,-1.46)),slup=1,lean=.40,dach_r=.13))
def auto(n,det):
    d=NAD[n]; h_=gl_(d['H'],.030); w_=gl_(d['W'],.05); b_=gl_(d['belt'],0); H=lambda x:float(interp(x,_X,h_)); W=lambda x:float(interp(x,_X,w_)); B=lambda x:float(interp(x,_X,b_)); x0,x1=d['L']; KZ=d['kr']+.0; RA=d['kr']+.055
    def fb(z,x): t=(z-d['dol'])/(B(x)-d['dol']); return float(interp(t,[0,.12,.45,.78,.90,1.],[.905,.965,.998,.992,1.0,.962]))
    def zd(x):
        z=d['dol']+.10*max(0,(x-(x1-.35))/.35)**1.5+.14*max(0,((x0+.35)-x)/.35)
        for k in d['kx']:
            if abs(x-k)<RA: z=max(z,KZ+math.sqrt(RA**2-(x-k)**2))
        return z
    def boky(x,z):
        b=B(x)
        return W(x)*fb(min(z,b),x) if z<=b else W(x)*fb(b,x)-.012-(z-b)*d['lean']-(z-b)**2*.22
    def przek(x):
        h=H(x); r=min(d['dach_r'],.55*max(.05,h-zd(x))); zt=max(zd(x)+.01,h-r); zs=min(B(x),zt); a=np.linspace(zd(x),zs,14 if det else 8); b=np.linspace(zs,zt,9 if det else 4); q=[(boky(x,z),z) for z in list(a)+list(b)[1:]]; y=q[-1][0]; ry=min(r*1.15,y*.5); kor=.030 if h>B(x) else .035
        for t in np.linspace(0,math.pi/2,8 if det else 4)[1:]: q.append((y-ry+ry*math.cos(t),zt+(h-kor*((y-ry)/.8)**2-zt)*math.sin(t)))
        q+=[((y-ry)*(1-t),h-kor*((y-ry)*(1-t)/.8)**2) for t in np.linspace(0,1,8 if det else 4)[1:]]; return q
    xs=np.linspace(x0,x1,150 if det else 44); 
    if 1: xs=np.concatenate([xs,np.linspace(x0,x0+.16,14 if det else 5),np.linspace(x1-.2,x1,14 if det else 5)]+[k+RA*np.cos(np.linspace(0,math.pi,34 if det else 11)) for k in d['kx']])
    xs=np.unique(np.round(xs,4)); PR=[przek(x) for x in xs]
    bm=bmesh.new(); VV=[]
    for s in(1,-1):
        V=[[bm.verts.new((x,s*y,z)) for y,z in r] for x,r in zip(xs,PR)]; VV.append(V)
        for i in range(len(V)-1):
            for j in range(len(V[0])-1): q=[V[i][j],V[i][j+1],V[i+1][j+1],V[i+1][j]]; bm.faces.new(q if s>0 else q[::-1])
        for V_,o in((V[0],1),(V[-1],-1)):   # czolo i tyl: domkniecie do osi
            c=[bm.verts.new((V_[0].co.x,0,v.co.z)) for v in V_]; [bm.faces.new([V_[j],c[j],c[j+1],V_[j+1]][::(o*s)]) for j in range(len(V_)-1)]
    bmesh.ops.remove_doubles(bm,verts=bm.verts[:],dist=.0006); bmesh.ops.dissolve_degenerate(bm,edges=bm.edges[:],dist=.0004); bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); T=BVHTree.FromBMesh(bm); zbm('nad',bm,'lak','m',kat=42)
    def rz(o,k,off):
        h=T.ray_cast(Vector(o),Vector(k))
        if h[0] is None: return None
        nn=h[1] if h[1].dot(Vector(k))<0 else -h[1]; return h[0]+nn*off
    def nakl(pol,os_,mt,off=.004,pier=5,gl=3):
        """wielokat 2D rzucony na nadwozie. os_: '+x' (y,z) z przodu, '-x' z tylu, 'z' (x,y) z gory, '+y'/'-y' (x,z) z boku"""
        p=np.array(pol,float)
        for _ in range(gl if det else 1): p=np.stack([.75*p+.25*np.roll(p,-1,0),.25*p+.75*np.roll(p,-1,0)],1).reshape(-1,2)
        n_=max(3,int(np.abs(p-np.roll(p,-1,0)).sum()/(.05 if det else .14)/max(1,len(p))+1)); 
        if gl==0 or not det: p=np.concatenate([p+(np.roll(p,-1,0)-p)*t for t in np.arange(n_)/n_]).reshape(n_,-1,2).transpose(1,0,2).reshape(-1,2)
        c=p.mean(0); R=[]
        for t in np.linspace(0,1,pier+1)[1:]:
            w=[]
            for a in c+(p-c)*t:
                o,k={'+x':((4,a[0],a[1]),(-1,0,0)),'-x':((-4,a[0],a[1]),(1,0,0)),'z':((a[0],a[1],4),(0,0,-1)),'+y':((a[0],4,a[1]),(0,-1,0)),'-y':((a[0],-4,a[1]),(0,1,0))}[os_]; w.append(rz(o,k,off))
            R.append(w)
        if any(v is None for w in R for v in w): return
        o,k={'+x':((4,c[0],c[1]),(-1,0,0)),'-x':((-4,c[0],c[1]),(1,0,0)),'z':((c[0],c[1],4),(0,0,-1)),'+y':((c[0],4,c[1]),(0,-1,0)),'-y':((c[0],-4,c[1]),(0,1,0))}[os_]; b=bmesh.new(); sr=b.verts.new(rz(o,k,off)); V=[[b.verts.new(v) for v in w] for w in R]; n=len(p)
        [b.faces.new([sr,V[0][i],V[0][(i+1)%n]]) for i in range(n)]; [b.faces.new([u[i],v[i],v[(i+1)%n],u[(i+1)%n]]) for u,v in zip(V,V[1:]) for i in range(n)]
        kr=b.verts; W2=[b.verts.new(v.co-Vector((-k[0],-k[1],-k[2]))*(off+.012)) for v in V[-1]]; [b.faces.new([V[-1][i],W2[i],W2[(i+1)%n],V[-1][(i+1)%n]]) for i in range(n)]
        b.normal_update(); s=sum((f.normal*f.calc_area() for f in b.faces),Vector()); (bmesh.ops.reverse_faces(b,faces=b.faces[:]) if s.dot(Vector(k))>0 else None); zbm('nk',b,mt,'m',gl=True,kat=50)
    def kr(pts,os_,w=.007,mt='a_spod',off=.002):
        if not det: return
        for a,b in zip(pts,pts[1:]):
            a,b=np.array(a,float),np.array(b,float); e=(b-a)/np.linalg.norm(b-a); q=np.array([-e[1],e[0]])*w/2; k=max(2,int(np.linalg.norm(b-a)/.05)); L=[]
            for t in np.linspace(0,1,k+1):
                r=[]
                for sg in(-1,1): c=a+(b-a)*t+q*sg; o,kk={'z':((c[0],c[1],4),(0,0,-1)),'+y':((c[0],4,c[1]),(0,-1,0)),'-y':((c[0],-4,c[1]),(0,1,0)),'-x':((-4,c[0],c[1]),(1,0,0)),'+x':((4,c[0],c[1]),(-1,0,0))}[os_]; r.append(rz(o,kk,off))
                L.append(r)
            if all(v is not None for r in L for v in r): powl(L,mt,kier={'z':(0,0,1),'+y':(0,1,0),'-y':(0,-1,0),'-x':(-1,0,0),'+x':(1,0,0)}[os_])
    # szyby: przednia, tylna, boczne z czarna obwodka
    def gora(xa,xb,mr,mt,off,nx=16,ny=13):
        L=[]
        for x in np.linspace(xa,xb,nx if det else 6): q=[r for r in przek(x)]; h=H(x); yk=boky(x,h-d['dach_r'])-d['dach_r']*.55-mr; L.append([Vector((x,y,h-.030*(y/.8)**2))+Vector((0,0,off)) for y in np.linspace(-yk,yk,ny if det else 5)])
        powl(L,mt,kier=(0,0,1))
    a,b=d['szyba_p']; gora(a-.03,b+.035,-.02,'a_plastik',.004); gora(a,b,.012,'a_szyba',.009); a,b=d['szyba_t']; gora(a-.02,b+.02,-.015,'a_plastik',.004); gora(a+.01,b,.02,'a_szyba',.009)
    for s in(1,-1):
        ok=d['okna']; 
        def bok(xa,xb,do,go,off,mt,sk=.0,nx=14,nz=6):
            L=[]
            for u in np.linspace(0,1,nx if det else 5):
                x_=xa+(xb-xa)*u; w=[]
                for v in np.linspace(0,1,nz if det else 3):
                    zl=B(x_)+do; zh=max(zl+.004,H(x_)-d['dach_r']*.80-go); z=zl+(zh-zl)*v; x=x_+sk*v*u; w.append(Vector((x,s*(boky(x,z)+off),z)))
                L.append(w)
            powl(L,mt,kier=(0,s,.4))
        xA,xZ=ok[0][0]+.10,ok[2][1]; bok(xA,xZ-.02,.004,.012,.003,'a_plastik',.10); bok(ok[0][0]+.02,ok[0][1],.030,.034,.0075,'a_szyba'); bok(ok[1][0],ok[1][1],.030,.034,.0075,'a_szyba'); bok(ok[2][0],ok[2][1]+.03,.034,.040,.0075,'a_szyba',.10)
        S='+y' if s>0 else '-y'; k1,k2=d['kx']; b=B(0); dn=d['dol']+.12
        if det:
            kr([(ok[0][0]+.06,b-.02),(k1-RA-.02,b-.14),(k1-RA-.03,dn+.02),(k1-RA-.06,dn)],S); kr([(-.055,b+.0),(-.055,dn),(k1-RA-.06,dn)],S); kr([(-.055,dn),(k2+RA+.10,dn),(k2+RA+.02,dn+.20),(ok[1][1]-.02,b-.06),(ok[1][1]-.03,b)],S)
            for x in(.12,-.68): p=rz((x,s*4,b-.105),(0,-s,0),0); miek((x-.085,p.y-.004,p.z-.014),(x+.085,p.y+.032,p.z+.014),'lak',.012,.004,3) if s>0 else miek((x-.085,p.y-.032,p.z-.014),(x+.085,p.y+.004,p.z+.014),'lak',.012,.004,3)
        nakl([(k1-RA-.02,d['dol']+.02),(k2+RA+.02,d['dol']+.02),(k2+RA+.02,d['dol']+.095),(k1-RA-.02,d['dol']+.095)],S,'a_plastik',.006,3,0)
        # nadkola
        for k in(k1,k2):
            A=[(k+RA*math.cos(a),KZ+RA*math.sin(a)) for a in np.linspace(-.12 if n!='suv' else -.2,math.pi+.12,26 if det else 9)]; Wk=min(boky(x,z) for x,z in A)
            powl([[Vector((x,s*(boky(x,max(z,zd(x)))-e),max(z,.14))) for e in(0,.34)] for x,z in A],'a_spod'); powl([[Vector((x,s*(Wk-.33),z_)) for z_ in(.12,max(.13,z))] for x,z in A],'a_spod')
            if n=='suv': powl([[Vector((k+(RA+e)*math.cos(a),s*(boky(k+(RA+e)*math.cos(a),KZ+(RA+e)*math.sin(a))+o),KZ+(RA+e)*math.sin(a))) for e,o in((-.004,-.01),(-.002,.014),(.045,.014),(.052,.0))] for a in np.linspace(.02,math.pi-.02,28 if det else 10)],'a_plastik',kier=(0,s,0))
        # lusterka
        xm=ok[0][0]+.02; ym=boky(xm,B(xm)+.07); rur([(xm-.02,s*(ym-.02),B(xm)+.03),(xm-.01,s*(ym+.10),B(xm)+.06)],.018,'a_plastik',seg=8) if det else 0; miek((xm-.075,min(s*(ym+.055),s*(ym+.235)),B(xm)+.030),(xm+.085,max(s*(ym+.055),s*(ym+.235)),B(xm)+.165),'lak',.05 if det else .02,.012,4 if det else 1)
        # lampy: przednie z zawinieciem na blotnik, tylne
        zf=dict(sedan=.665,suv=.80,kompakt=.69)[n]; hy=dict(sedan=(.40,.735),suv=(.43,.77),kompakt=(.40,.735))[n]
        nakl([(s*hy[0],zf-.045),(s*(hy[0]+.10),zf-.075),(s*hy[1],zf-.040),(s*hy[1],zf+.075),(s*(hy[0]+.12),zf+.045),(s*hy[0],zf+.005)],'+x','a_reflektor',.006,5)
        if det:
            for y,r in((hy[0]+.115,.036),(hy[0]+.225,.040)): nakl([(s*y+r*math.cos(t),zf+.0+r*math.sin(t)) for t in np.arange(12)*math.pi/6],'+x','a_soczewka',.011,2,0); 
            nakl([(s*(hy[0]+.03),zf-.045),(s*(hy[1]-.03),zf-.034),(s*(hy[1]-.03),zf-.022),(s*(hy[0]+.03),zf-.032)],'+x','a_soczewka',.010,2,0); nakl([(s*(hy[1]-.035),zf-.02),(s*(hy[1]-.012),zf-.02),(s*(hy[1]-.012),zf+.045),(s*(hy[1]-.035),zf+.045)],'+x','a_kierunek',.010,2,0)
        zt=dict(sedan=.90,suv=.99,kompakt=.92)[n]; yt=dict(sedan=(.40,.775),suv=(.50,.80),kompakt=(.47,.765))[n]
        nakl([(s*yt[0],zt-.045),(s*(yt[1]+.02),zt-.095),(s*(yt[1]+.02),zt+.070),(s*(yt[0]-.03),zt+.055)],'-x','a_lampa_t',.007,5,1); 
        if det: nakl([(s*(yt[0]+.05),zt-.030),(s*(yt[0]+.17),zt-.035),(s*(yt[0]+.17),zt-.005),(s*(yt[0]+.05),zt-.003)],'-x','a_chrom',.010,2,1)
        nakl([(s*.50,d['dol']+.21),(s*.66,d['dol']+.22),(s*.66,d['dol']+.29),(s*.50,d['dol']+.27)],'+x','a_plastik',.006,3,2)
    # przod: atrapa, wlot, tablice
    zf=dict(sedan=.655,suv=.79,kompakt=.68)[n]; gw=dict(sedan=.40,suv=.43,kompakt=.40)[n]; nakl([(-gw,zf-.035),(-gw+.06,zf-.085),(gw-.06,zf-.085),(gw,zf-.035),(gw-.02,zf+.045),(-gw+.02,zf+.045)],'+x','a_plastik',.005,5,2)
    if det: [nakl([(-gw+.05,z),(gw-.05,z),(gw-.05,z+.009),(-gw+.05,z+.009)],'+x','a_chrom',.012,2,0) for z in(zf-.050,zf-.015,zf+.020)]
    zl=d['dol']+.19; nakl([(-.46,zl+.0),(-.38,zl-.055),(.38,zl-.055),(.46,zl+.0),(.40,zl+.085),(-.40,zl+.085)],'+x','a_spod',.005,5,2); nakl([(-.70,d['dol']+.20),(.70,d['dol']+.20),(.70,d['dol']+.27),(-.70,d['dol']+.27)][::-1],'-x','a_plastik',.005,5,1); nakl([(-.62,d['dol']+.145),(.62,d['dol']+.145),(.62,d['dol']+.205),(-.62,d['dol']+.205)],'-x','a_spod',.004,4,1)
    def tab(o,z):
        s=1 if o=='+x' else -1; p=rz((4*s,0,z),(-s,0,0),0); x=p.x+s*.014; P((x-.006,-.26,z-.057),(x+.006,.26,z+.057),'a_tablica',f=.003 if det else 0); 
        if det: [P((x+s*.0055,y,z-.030),(x+s*.0075,y+w,z+.030),'a_znaki',f=0) for y,w in((-.20,.045),(-.13,.030),(-.075,.045),(.02,.012),(.06,.042),(.125,.042),(.185,.014))]
    tab('+x',d['dol']+.335 if n!='suv' else d['dol']+.36); tab('-x',dict(sedan=.78,suv=.83,kompakt=.76)[n] if n!='kompakt' else .70)
    # szwy maski i klapy, wycieraczki, antena, relingi
    xc=d['szyba_p'][1]+.03; kr([(xc,-.60),(x1-.42,-.64),(x1-.20,-.52),(x1-.155,0),(x1-.20,.52),(x1-.42,.64),(xc,.60)],'z'); 
    if n=='sedan': kr([(d['szyba_t'][0]-.03,-.62),(x0+.06,-.60)],'z'); kr([(d['szyba_t'][0]-.03,.62),(x0+.06,.60)],'z'); kr([(-.60,1.0),(-.62,.70),(.62,.70),(.60,1.0)],'-x')
    else: zk=1.02 if n=='suv' else .96; kr([(-.70,zk+.12),(-.72,zk-.10),(-.60,.56),(.60,.56),(.72,zk-.10),(.70,zk+.12)],'-x')
    if det:
        for y0,y1 in((-.52,.02),(.06,.56)): rur([(xc-.02,y0,H(xc-.02)+.006),(xc-.13,(y0+y1)/2,H(xc-.13)+.004),(xc-.20,y1,H(xc-.20)-.004)],.006,'a_plastik',seg=6)
        rur([(-.95 if n=='sedan' else -1.35,0,H(-.95 if n=='sedan' else -1.35)-.01),(-1.07 if n=='sedan' else -1.47,0,H(-1.0 if n=='sedan' else -1.4)+.07)],[.022,.004],'lak',seg=8)
        if n=='suv':
            for s in(1,-1): L=[(x,s*(boky(x,H(x)-.13)-.10),H(x)+.022+(0 if -1.35<x<.1 else -.03)) for x in np.linspace(-1.5,.22,12)]; rur(L,.014,'a_chrom',seg=8)
        rur([(x0+.05,-.48,d['dol']+.06),(x0+.30,-.48,d['dol']+.06)],.030,'a_chrom',seg=14)
    P((x0+.36,-.70,d['dol']-.03),(x1-.38,.70,d['dol']+.10),'a_spod',f=.01); P((x0+.10,-.60,d['dol']+.09),(x1-.10,.60,d['dol']+.17),'a_spod',f=.01); 
    q=MB_[-1]; q.k((x0+.02,-W(0),d['dol']),(x1-.02,W(0),B(0))); q.k((d['okna'][2][1]-.15,-W(0)+.12,B(0)),(d['szyba_p'][0]+.35,W(0)-.12,H(-.3))); q.dod['przy_scianie']=0; q.dod['kola']=[[*gd((k,s*(boky(k,KZ+RA+.01)-.115),d['kr'])),d['kr']] for k in d['kx'] for s in(1,-1)]
MB_=[]
for n in NAD:
    for det in(1,0):
        d=NAD[n]
        with Meb('_'+n+('' if det else '_d'),1.9,d['L'][1]-d['L'][0],1.7,n,n,'','',0,1500,'Ozdoba') as q: MB_.append(q); auto(n,det)
with Meb('_kolo',.24,.66,.66,'','','','',0,20,'Ozdoba') as q:    # os Y, promien 1 -> skala w grze; strona zewnetrzna +Y
    T=Matrix.Rotation(-math.pi/2,4,'X'); R=.33; tocb([(.215,-.095),(.29,-.108),(.318,-.098),(.329,-.080),(.330,-.052),(.322,-.050),(.322,-.044),(.330,-.042),(.330,-.004),(.322,-.002),(.322,.004),(.330,.006),(.330,.044),(.322,.046),(.322,.052),(.330,.054),(.329,.080),(.318,.098),(.29,.108),(.238,.100),(.225,.085)],'a_guma',T,56); tocb([(.236,.090),(.236,.105),(.224,.107),(.214,.094),(.208,.040),(.205,-.09)],'a_felga',T,48); toc([(.206,-.02),(.10,-.02),(0,-.02)],'a_spod',T=T,seg=32); toc([(.150,-.012),(.152,.0),(.07,.004),(0,.004)],'a_chrom',T=T,seg=32); toc([(0,.074),(.030,.074),(.036,.068),(.038,.03),(0,.03)],'a_felga',T=T,seg=24)
    for i in range(5):
        a=i*2*math.pi/5
        for e in(-.13,.13):
            c=lambda r,t,z:T@Matrix.Rotation(a,4,'Z')@Vector((r*math.cos(t),r*math.sin(t),z)); L=[]
            for r,t,wd,z in((.030,e*.9,.017,.066),(.10,e*1.15,.015,.074),(.17,e*1.25,.014,.080),(.213,e*1.32,.017,.086)): v=T@Matrix.Rotation(a+t,4,'Z'); L.append([v@Vector((r,y,zz)) for y,zz in((-wd,z-.035),(-wd,z-.004),(-wd*.7,z),(wd*.7,z),(wd,z-.004),(wd,z-.035))])
            powl(L,'a_felga',kier=tuple(T@Vector((0,0,1))),kat=40)
        v=T@Matrix.Rotation(a+.63,4,'Z'); toc([(0,0),(.007,0),(.007,.012),(0,.013)],'a_chrom',T=v@Matrix.Translation((.020,0,.066)),seg=8)
    q.dod['przy_scianie']=0
m('z_bialy',None,(.74,.74,.71),r=.35); m('z_czerw',None,(.46,.018,.014),r=.35); m('z_pomar',None,(.80,.28,.02),r=.15); m('z_szary',None,(.30,.31,.32),r=.4,me=.6)
with Meb('_zapora',1.72,.5,1.12,'','','','',0,20,'Ozdoba') as q:    # zapora drogowa zamykajaca chodnik: deski w pasy po obu stronach, stopy z gumy, lampka
    for y in(-.74,.74): miek((-.36,y-.10,0),(.36,y+.10,.085),'a_guma',.02,.010,2); P((-.022,y-.022,.05),(.022,y+.022,1.04),'z_szary',f=.004)
    for z in(.80,.36):
        P((-.034,-.86,z),(-.022,.86,z+.20),'z_bialy',f=.003); P((.022,-.86,z),(.034,.86,z+.20),'z_bialy',f=.003)
        for s in(1,-1):
            for i in range(-1,7):
                a=-.86+i*.30; Q=[(a,0),(a+.15,0),(a+.35,.20),(a+.20,.20)]; Q=[(min(max(y,-.86),.86),h) for y,h in Q]
                if Q[1][0]-Q[0][0]+Q[2][0]-Q[3][0]>.01: powl([[Vector((s*.0355,Q[0][0],z+.002)),Vector((s*.0355,Q[3][0],z+.198))],[Vector((s*.0355,Q[1][0],z+.002)),Vector((s*.0355,Q[2][0],z+.198))]],'z_czerw',kier=(s,0,0))
    toc([(0,0),(.055,0),(.055,.03),(.03,.045),(0,.045)],'a_plastik',T=Matrix.Translation((0,.74,1.04)),seg=20); toc([(0,.10),(.03,.095),(.068,.06),(.072,.0),(.068,-.055),(0,-.06)],'z_pomar',T=Matrix.Translation((0,.74,1.15))@Matrix.Rotation(math.pi/2,4,'Y')@Matrix.Scale(.55,4,(0,0,1)),seg=24)
    q.k((-.1,-.86,0),(.1,.86,1.05)); q.dod['przy_scianie']=0
_e=KOD[KOD.index('# ---------------- eksport'):].replace("'meble.bin'","'auta.bin'").replace("'meble.json'","'auta.json'").replace("'MEBLE'","'AUTA'").replace('Vector(n)*.004','Vector(n)*.026').replace('gest(o)','gest(o,.30)').replace('N=56','N=36')
if 'podglad' not in sys.argv: exec(_e)
else:
    sc=bpy.context.scene; sc.render.engine='CYCLES'; pr=bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type='OPTIX'; pr.get_devices(); [setattr(d,'use',d.type!='CPU') for d in pr.devices]; sc.cycles.device='GPU'; sc.cycles.samples=40; sc.cycles.use_denoising=True; sc.view_settings.view_transform='AgX'
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; e=w.node_tree.nodes.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load('D:/gra/groomer/assets_src/urban_street_01.hdr'); w.node_tree.links.new(e.outputs[0],w.node_tree.nodes['Background'].inputs[0]); w.node_tree.nodes['Background'].inputs[1].default_value=1.2
    KO=[(.02,.045,.11),(.42,.43,.44),(.30,.018,.014)]; bpy.ops.mesh.primitive_plane_add(size=80)
    for i,n in enumerate(NAD):
        mt=bpy.data.materials['lak'].copy(); mt.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(*KO[i],1); mt.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value=1
        for o in MB['_'+n].ob: o.location.y=(i-1)*2.7; o.material_slots[0].material=mt if o.material_slots[0].material.name=='lak' else o.material_slots[0].material
        for o in MB['_'+n+'_d'].ob: o.location=((-9,(i-1)*2.7,0))
        for kx in NAD[n]['kx']:
            for s in(1,-1):
                for o in MB['_kolo'].ob: c=o.copy(); sc.collection.objects.link(c); c.rotation_euler=(0,0,0 if s>0 else math.pi); c.scale=(NAD[n]['kr']/.33,)*3; c.location=(kx,(i-1)*2.7+s*.78,NAD[n]['kr'])
    for o in MB['_kolo'].ob: o.location=(0,0,-9)
    c=bpy.data.objects.new('kam',bpy.data.cameras.new('kam')); sc.collection.objects.link(c); sc.camera=c; c.data.lens=32; sc.render.resolution_x=1300; sc.render.resolution_y=640
    for i,(p,k,po) in enumerate((((6.2,-5.6,1.6),139,-5),((-5.2,-6.6,1.7),52,-6))): c.location=p; c.rotation_euler=(math.radians(90+po),0,math.radians(k-90)); sc.render.filepath=A_+'../pod/ka%d.png'%i; bpy.ops.render.render(write_still=True)
