# Wlosy jako prawdziwe Hair Curves: pole odleglosci glowy i ubrania, symulacja przewodnikow, interpolacja, wezly wlosow Blendera, AO
import bpy, math, pickle, os, sys, numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from mathutils.kdtree import KDTree
B='D:/gra/groomer_prace/C/blender/'; WEZLY='D:/5.3/datafiles/assets/nodes/procedural_hair_node_assets.blend'
def nrm(v): return v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-9)
def gl(a,b,x): t=np.clip((np.asarray(x,float)-a)/(b-a),0,1); return t*t*(3-2*t)
def drz(P):
    k=KDTree(len(P)); [k.insert(Vector(x),i) for i,x in enumerate(P)]; k.balance(); return k
class Glowa:
    def __init__(s,ID):
        W=pickle.load(open(B+'pod/wl_%s.pkl'%ID,'rb')); s.W=W; s.ID=ID; s.D=W['D']; s.H=H=W['H']; s.P=W['P']; s.V0=W['V0']; s.v=W['glowa']['v']; s.f=W['glowa']['f']; s.oko=(W['st']['l-eye']+W['st']['r-eye'])/2; s.kark=W['st']['neck']; s.M=bool(s.D['plec'])
        g=W['P'][(W['hw']>.9)&(np.arange(len(W['P']))<W['NV'])]; s.C=np.array([0,(g[:,1].min()+g[:,1].max())/2+.006,s.oko[2]+.014*H]); s.czubek=g[:,2].max(); s.broda=s.oko[2]-.068*H
        s.sdf()
        V0,P=s.V0,s.P; u=[i for i in range(min(13380,len(P))) if abs(V0[i,0])>.755 and 6.7<V0[i,1]<7.45 and 0<V0[i,2]<.62]; s.kdu=drz(P[u]) if u else None
        T=np.array([(q[0],q[i],q[i+1]) for q,k in zip(s.f,W['gf']) if s.WD[k] for i in range(1,len(q)-1)]); s.T=s.v[T]; s.ar=np.linalg.norm(np.cross(s.T[:,1]-s.T[:,0],s.T[:,2]-s.T[:,0]),axis=1); s.gfv=np.array(sorted({i for k in W['gf'] for i in W['F'][k]})); s.v0=V0[s.gfv]; s.TI=T
    def sdf(s):
        s.kr=.006; s.lo=np.array([-.30,s.C[1]-.27,s.kark[2]-.34]); hi=np.array([.30,s.C[1]+.33,s.czubek+.17]); s.n=np.ceil((hi-s.lo)/s.kr).astype(int)+1; pl=B+'pod/sdf_%s.npz'%s.ID; zr=B+'pod/wl_%s.pkl'%s.ID
        if os.path.exists(pl) and os.path.getmtime(pl)>os.path.getmtime(zr): s.S=np.load(pl)['S']; s.WD=np.load(pl)['WD']
        else:
            Fc=[q for q in s.W['F'] if max(q)<13380]; b0=BVHTree.FromPolygons([tuple(x) for x in s.P],Fc); kie=[Vector(x) for x in nrm(np.random.default_rng(0).normal(size=(120,3)))]; hw=s.W['hw']; F2=[]; WD=np.ones(len(s.W['F']),bool)
            for iq,q in enumerate(s.W['F']):
                if max(q)>=13380: continue                                 # bez wnetrza ust i nosa
                if hw[q].mean()<.3: F2.append(q); continue
                c=Vector(s.P[q].mean(0)); wid=0
                for d in kie:
                    h=b0.ray_cast(c+d*.5,-d,.6)
                    if h[0] is not None and (h[0]-c).length<.003: wid+=1
                if wid>=3: F2.append(q)
                else: WD[iq]=False
            print('SDF scian',len(Fc),'->',len(F2)); Fc=F2; bs=[BVHTree.FromPolygons([tuple(x) for x in s.P],Fc)]+[BVHTree.FromPolygons([tuple(x) for x in a],b) for a,b in s.W['cial'][:-1]]; X=np.stack(np.meshgrid(*[s.lo[i]+np.arange(s.n[i])*s.kr for i in range(3)],indexing='ij'),-1).reshape(-1,3); S=np.full(len(X),.09,np.float32)
            for ib,(b,(mv,mf)) in enumerate(zip(bs,[(s.P,Fc)]+[(a,q) for a,q in s.W['cial'][:-1]])):   # znak wg wygladzonej normalnej
                mv=np.asarray(mv,float); vn=np.zeros_like(mv)
                for q in mf: a,b_,c=mv[q[0]],mv[q[1]],mv[q[2]]; vn[q]+=np.cross(b_-a,c-a) if len(q)==3 else np.cross(mv[q[2]]-a,mv[q[3]]-b_)
                vn=nrm(vn); W4=np.array([list(q)+[q[-1]]*(4-len(q)) for q in mf]); R=[b.find_nearest(Vector(x),.09) for x in X]; ok=np.array([r[0] is not None for r in R]); io=np.nonzero(ok)[0]
                if not len(io): continue
                cc=np.array([R[i][0] for i in io]); fi=np.array([R[i][2] for i in io]); d=np.array([R[i][3] for i in io]); vi=W4[fi]; w=1/(np.linalg.norm(mv[vi]-cc[:,None],axis=2)+1e-4)**2; w[:,3]*=np.array([len(q)>3 for q in mf])[fi]; nn=(vn[vi]*w[...,None]).sum(1); zn=((X[io]-cc)*nn).sum(1)>=0; d=np.where(zn,d,-d if ib==0 else np.where(d<.012,-d,.09)); S[io]=np.minimum(S[io],d)
            s.S=S.reshape(s.n); np.savez(pl,S=s.S,WD=WD); s.WD=WD
        s.Gr=np.stack(np.gradient(s.S,s.kr),-1).astype(np.float32)
    def pr(s,A,p):                                     # probka trojliniowa
        q=np.clip((p-s.lo)/s.kr,0,np.array(s.n)-1.001); i=q.astype(int); f=q-i; o=0
        for a in(0,1):
            for b in(0,1):
                for c in(0,1):
                    w=(f[...,0] if a else 1-f[...,0])*(f[...,1] if b else 1-f[...,1])*(f[...,2] if c else 1-f[...,2]); x=A[i[...,0]+a,i[...,1]+b,i[...,2]+c]; o=o+(x*w[...,None] if x.ndim>w.ndim else x*w)
        return o
    def odl(s,p): return s.pr(s.S,p)
    def norm(s,p): return nrm(s.pr(s.Gr,p))
    def az(s,p): d=p-s.C; return np.degrees(np.arctan2(d[...,0],-d[...,1]))          # 0=przod, + lewa
    def el(s,p): d=nrm(p-s.C); return np.degrees(np.arcsin(np.clip(d[...,2],-1,1)))
    def linia(s,az):                                   # wysokosc linii wlosow (stopnie elewacji) dla azymutu
        a=np.abs(az); return np.interp(a,[0,18,34,46,55,63,70,78,88,108,122,140,180] if not s.M else [0,25,42,56,68,78,88,108,122,140,180],[29.5,29.5,28.5,25,18,8,-4,-15,-9,-19,-31,-36,-37] if not s.M else [39.5,41.5,43,38,17,-16,-9,-7,-17,-30,-34])
    def nad(s,p,z=1.):                                 # stopnie ponad linia wlosow, z naturalna nierownoscia
        a=s.az(p); r=np.radians(a); return s.el(p)-s.linia(a)+z*((1.4 if s.M else .6)*np.sin(r*6+1)+(1.0 if s.M else .8)*np.sin(r*13+2)+.8*np.sin(r*31+4)+(.35*np.exp(-(a/13)**2) if not s.M else -.6*np.exp(-(a/9)**2)))
    def ucho(s,p): return np.array([s.kdu.find(Vector(x))[2] for x in p]) if s.kdu else np.ones(len(p))
    def losuj(s,n,gest,rng):                           # korzenie wg gestosci 0..1; zwraca punkty i V0
        o=[];z=[];il=0
        while il<n:
            m=max(n*3,6000); k=rng.choice(len(s.T),m,p=s.ar/s.ar.sum()); a,b=np.sqrt(rng.random(m)),rng.random(m); w=np.stack([1-a,a*(1-b),a*b],1); q=(s.T[k]*w[...,None]).sum(1); v0=(s.v0[s.TI[k]]*w[...,None]).sum(1); d=gest(q,v0)>rng.random(m); o.append(q[d]); z.append(v0[d]); il+=int(d.sum())
            if not d.any(): raise Exception('pusta maska')
        return np.concatenate(o)[:n],np.concatenate(z)[:n]
def symuluj(g,q,d0,L,K,off,sztyw=.25,koren=.9,it=140,graw=.0016,dodatek=None,gorny=1.,ramp=.045,start=None,tlum=.86):
    """przewodniki: rosna w kierunku d0, opadaja, opieraja sie o glowe/ubranie w odleglosci off (warstwy)"""
    n=len(q); L=np.broadcast_to(np.asarray(L,float),(n,)); ds=(L/(K-1))[:,None]; s=np.linspace(0,1,K)[None]*L[:,None]; off=np.broadcast_to(np.asarray(off,float),(n,)); O=.0006+(off[:,None]-.0006)*gl(0,ramp,s); O[:,0]=-1
    if start is None:
        p=np.zeros((n,K,3)); p[:,0]=q; d=d0.copy()
        for k in range(1,K):
            x=p[:,k-1]+d*ds; sd=g.odl(x); m=np.maximum(O[:,k]-sd,0); x=x+g.norm(x)*m[:,None]; d=nrm(nrm(x-p[:,k-1])*.80+np.array([0,0,-1.])*.20); p[:,k]=x
    else: p=start.copy()
    sm=np.arange(K)*float(ds.mean()); b=np.maximum(sztyw,koren*np.exp(-(sm-sm[1])/.011)); b[1]=koren; pp=p.copy()
    for i in range(it):
        v=(p-pp)*tlum; pp=p.copy(); p=p+v; p[...,2]-=graw*(1-.5*i/it)
        if dodatek is not None: p=dodatek(p)
        sd=g.odl(p); OO=O*(gorny+(1-gorny)*gl(78,40,g.el(p))) if gorny<1 else O; m=np.maximum(OO-sd,0); p=p+g.norm(p)*m[...,None]*.9; pp=np.where((m>0)[...,None],pp+(p-pp)*.45,pp); p[:,0]=q; pd=d0
        for k in range(1,K):
            t=nrm(p[:,k]-p[:,k-1]); t=nrm(t*(1-b[k])+pd*b[k]); p[:,k]=p[:,k-1]+t*ds; pd=t
    for _ in range(3):
        p[:,2:-1]=p[:,2:-1]*.5+(p[:,1:-2]+p[:,3:])*.25; sd=g.odl(p[:,1:]); OO=O[:,1:]*(gorny+(1-gorny)*gl(78,40,g.el(p[:,1:]))); p[:,1:]+=g.norm(p[:,1:])*np.maximum(OO-sd,0)[...,None]*.7
    return p
def marsz(g,q,pole,L,K,a0,a1,off,szum=None,wyk=1.):
    """wlosy ulozone: ida wzdluz pola uczesania po glowie, kat uniesienia zmienia sie od a0 (nasada) do a1 (koniec)"""
    n=len(q); p=np.zeros((n,K,3)); p[:,0]=q; ds=(np.broadcast_to(L,(n,))/(K-1))[:,None]; f=lambda a,k:np.radians(np.broadcast_to(a,(n,)))[:,None]
    for k in range(1,K):
        x=p[:,k-1]; N=g.norm(x); d=pole(x) if szum is None else nrm(pole(x)+szum*(.4+.6*k/(K-1))); t=nrm(d-N*(d*N).sum(1,keepdims=True)); u=((k-1)/(K-2))**wyk; a=f(a0,k)*(1-u)+f(a1,k)*u; y=x+(t*np.cos(a)+N*np.sin(a))*ds; sd=g.odl(y); p[:,k]=y+g.norm(y)*np.maximum(off*min(1,k/3)-sd,0)[:,None]
    p[:,2:-1]=p[:,2:-1]*.5+(p[:,1:-2]+p[:,3:])*.25; return p
def dlug(p): return np.concatenate([np.zeros((len(p),1)),np.cumsum(np.linalg.norm(np.diff(p,axis=1),axis=2),1)],1)
def utnij(p,L,K=None,wyk=1.0):                          # przyciecie do dlugosci L i nowy rozklad punktow (wyk>1: gesciej przy nasadzie)
    s=dlug(p); K=K or p.shape[1]; u=np.linspace(0,1,K)**wyk; L=np.minimum(np.broadcast_to(L,(len(p),)),s[:,-1]); o=np.zeros((len(p),K,3))
    for i in range(len(p)):
        for j in range(3): o[i,:,j]=np.interp(u*L[i],s[i],p[i,:,j])
    return o
def do_z(p,zc):                                         # dlugosc luku, przy ktorej wlos schodzi pod zc
    s=dlug(p); m=p[...,2]<np.asarray(zc)[:,None]; m[:,:3]=False; k=np.where(m.any(1),m.argmax(1),p.shape[1]-1); i=np.arange(len(p)); return s[i,k]
def interpoluj(q,gq,gp,grupa=None,ggrupa=None,ile=4,rng=None):
    """dzieci: srednia wazona najblizszych przewodnikow tej samej strony przedzialka"""
    K=gp.shape[1]; o=np.zeros((len(q),K,3)); idx=np.zeros(len(q),int); gr=np.zeros(len(q),int) if grupa is None else grupa; gg=np.zeros(len(gq),int) if ggrupa is None else ggrupa; rel=gp-gp[:,:1]
    for w in np.unique(gr):
        ig=np.nonzero(gg==w)[0]; kd=drz(gq[ig]); ii=np.nonzero(gr==w)[0]
        for i in ii:
            r=kd.find_n(Vector(q[i]),ile); d=np.array([x[2] for x in r]); j=ig[[x[1] for x in r]]; ww=1/(d+.0012)**2; ww/=ww.sum(); o[i]=q[i]+(rel[j]*ww[:,None,None]).sum(0); idx[i]=j[0]
    return o,idx
# ---- wezly wlosow Blendera
def czysto(): bpy.ops.wm.read_factory_settings(use_empty=True)
def grupa_w(n):
    if n not in bpy.data.node_groups:
        with bpy.data.libraries.load(WEZLY) as (a,b): b.node_groups=[n]
    return bpy.data.node_groups[n]
def krzywe(n,p,R=None,atr={}):
    m,K=p.shape[:2]; c=bpy.data.hair_curves.new(n); c.add_curves([K]*m); c.points.foreach_set('position',np.asarray(p,np.float32).ravel()); o=bpy.data.objects.new(n,c); bpy.context.scene.collection.objects.link(o)
    if R is not None: a=c.attributes.get('radius') or c.attributes.new('radius','FLOAT','POINT'); a.data.foreach_set('value',np.asarray(R,np.float32).ravel())
    for k,x in atr.items():
        x=np.asarray(x); t='INT' if x.dtype.kind=='i' else 'FLOAT_COLOR' if x.ndim==2 else 'FLOAT'; a=c.attributes.new(k,t,'POINT' if len(x)==m*K else 'CURVE'); a.data.foreach_set('color' if x.ndim==2 else 'value',x.astype(np.int32 if t=='INT' else np.float32).ravel())
    return o
def wezel(o,n,**par):
    g=grupa_w(n); md=o.modifiers.new(n,'NODES'); md.node_group=g
    for it in g.interface.items_tree:
        if it.item_type!='SOCKET' or it.in_out!='INPUT': continue
        k=it.name.replace(' ','_')
        if k in par:
            w=par.pop(k)
            we=getattr(md.properties.inputs,it.identifier)
            if isinstance(w,str) and w.startswith('@'): we.type='ATTRIBUTE'; we.attribute_name=w[1:]
            else: we.value=w
    if par: raise Exception('brak wejsc '+str(par)+' w '+n)
    return md
def wynik(o,n,K):
    bpy.context.view_layer.update(); e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()); d=e.data; r=np.zeros(len(d.points)*3,np.float32); d.points.foreach_get('position',r); assert len(r)==n*K*3,(len(r),n,K); return r.reshape(n,K,3).astype(float)
def mapa_kep(q,ile,rng,grupa=None):                     # kepki: najblizszy srodek kepki (ta sama strona)
    m=len(q); gr=np.zeros(m,int) if grupa is None else grupa; o=np.zeros(m,int)
    for w in np.unique(gr):
        ii=np.nonzero(gr==w)[0]; s=rng.choice(ii,max(1,min(len(ii),int(ile*len(ii)/m))),replace=False); kd=drz(q[s]); o[ii]=s[[kd.find(Vector(q[i]))[1] for i in ii]]
    return o
def zderz(g,p,minim=.0007,it=2,ramp=.004):
    s=dlug(p); O=minim*gl(0,ramp,s)
    for _ in range(it): sd=g.odl(p); m=np.maximum(O-sd,0); m[:,0]=0; p=p+g.norm(p)*m[...,None]
    return p
# ---- zacienienie: zanik swiatla w chmurze wlosow w wielu kierunkach
class Chmura:
    def __init__(s,zest,kr=.005):
        A=np.concatenate([z['p'].reshape(-1,3) for z in zest]); s.kr=kr; s.lo=A.min(0)-kr*3; s.n=((A.max(0)+kr*3-s.lo)/kr).astype(int)+2; s.D=np.zeros(s.n)
        for z in zest:
            p=z['p']; l=np.linalg.norm(np.diff(p,axis=1),axis=2); m=(p[:,1:]+p[:,:-1])/2; i=((m-s.lo)/kr).astype(int).reshape(-1,3); np.add.at(s.D,(i[:,0],i[:,1],i[:,2]),(l*z['gr']*z.get('waga',1.)).ravel())
        s.D/=kr**3                                       # powierzchnia rzutu na objetosc = wspolczynnik oslabienia (1/m)
        for _ in range(1):
            for a in range(3): s.D=(np.roll(s.D,1,a)+np.roll(s.D,-1,a)+2*s.D)/4
    def ao(s,p,g=None,kier=20,kroki=9,sila=.8):
        r=np.random.default_rng(1); d=nrm(r.normal(size=(kier,3))); d[:,2]=np.abs(d[:,2])*1.0*np.where(np.arange(kier)%4==0,-1,1); o=np.zeros(p.shape[:-1]); w=0
        for q in d:
            t=np.zeros(p.shape[:-1]); x0=.004
            for k in range(kroki):
                h=.0045*1.32**k; x=p+q*(x0+h*.5); i=((x-s.lo)/s.kr).astype(int); ok=((i>=0)&(i<s.n)).all(-1); i=np.clip(i,0,s.n-1); t+=np.where(ok,s.D[i[...,0],i[...,1],i[...,2]],0)*h
                if g is not None: t+=np.where(g.odl(x)<-.002,3.,0)*(k<6)
                x0+=h
            ww=.5+.5*max(q[2],0)+.2; o+=np.exp(-t*sila)*ww; w+=ww
        return o/w
