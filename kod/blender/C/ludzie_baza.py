# Wspolna baza: cialo MPFB, dopasowanie ubran, podzial siatek (tylko odczyt z blender_wagon12)
import bpy,sys,os,json,gzip,glob,math
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from mathutils.kdtree import KDTree
ZR='D:/gra/blender_wagon12/postacie/baza/'; M=ZR+'mpfb/'; A=ZR+'assets/'
def gl(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def obj_wczytaj(p):
    v,t,f,ft,gr=[],[],[],[],[]; g=''
    for l in open(p,encoding='utf-8',errors='ignore'):
        s=l.split()
        if not s: continue
        if s[0]=='v': v.append([float(x) for x in s[1:4]])
        elif s[0]=='vt': t.append([float(x) for x in s[1:3]])
        elif s[0]=='g': g=s[1] if len(s)>1 else ''
        elif s[0]=='f':
            q=[c.split('/') for c in s[1:]]; f.append([int(c[0])-1 for c in q]); ft.append([int(c[1])-1 for c in q] if len(q[0])>1 and q[0][1] else None); gr.append(g)
    return np.array(v),np.array(t),f,ft,gr
def bb(V): return np.stack([V[...,0],-V[...,2],V[...,1]],-1)*.1
KOBIETA={'eyebrows/eyebrows-angle-up':.05,'mouth/mouth-angles-up':.30,'chin/chin-width-decr':.45,'chin/chin-jaw-drop-decr':.35,'head/head-scale-horiz-decr':.22,'cheek/*-cheek-volume-decr':.15,'torso/measure-shoulder-dist-decr':.40,'arms/*-upperarm-shoulder-muscle-decr':.45,'mouth/mouth-upperlip-volume-incr':.20,'mouth/mouth-lowerlip-volume-incr':.15,'eyes/*-eye-scale-incr':.20,'neck/neck-scale-horiz-decr':.30,'neck/neck-scale-depth-decr':.2,'nose/nose-scale-horiz-decr':.16}
class Cialo:
    def __init__(s,D):
        s.D=D; s.V0,s.VT,s.F,s.FT,s.FG=obj_wczytaj(M+'3dobjs/base.obj'); s.NV=len(s.V0); VB=s.V0.copy(); w_,pl=D['wiek'],D['plec']
        wiek={'old':(w_-.5)*2,'young':1-(w_-.5)*2} if w_>=.5 else {'young':(w_-.1875)/.3125,'child':1-(w_-.1875)/.3125}
        trzy=lambda x,a,b,c:{a:1-2*x,b:2*x} if x<.5 else {b:2-2*x,c:2*x-1}
        mi=trzy(D['miesnie'],'minmuscle','averagemuscle','maxmuscle'); wa=trzy(D['waga'],'minweight','averageweight','maxweight'); rasa=D.get('rasa','caucasian'); cele=[]
        for g,gw in(('male',pl),('female',1-pl)):
            for a,aw in wiek.items():
                cele.append(('macrodetails/%s-%s-%s'%(rasa,g,a),gw*aw))
                for m,mw in mi.items():
                    for q,qw in wa.items():
                        k=gw*aw*mw*qw; cele.append(('macrodetails/universal-%s-%s-%s-%s'%(g,a,m,q),k)); hw=(D['wzrost']-1.70)/.4
                        cele.append(('macrodetails/height/%s-%s-%s-%s-%sheight'%(g,a,m,q,'max' if hw>0 else 'min'),k*min(abs(hw),1)))
        for c,w in list({} if pl else {k_:v_*(D.get('kob',1) if k_.split('/')[0] in('chin','head','cheek','mouth','nose') else 1) for k_,v_ in KOBIETA.items()}.items())+list(D.get('twarz',{}).items()): cele+=[(c.replace('*',x),w) for x in(('l','r') if '*' in c else('',))]
        r_=np.random.default_rng(D.get('ziarno',5)); As=['asym-brown-1','asym-brown-2','asym-cheek-1','asym-cheek-2','asym-eye-1','asym-eye-3','asym-eye-6','asym-jaw-1','asym-jaw-2','asym-mouth-1','asym-mouth-2','asym-nose-1','asym-nose-2','asym-nose-4','asym-ear-1','asym-temple-1']
        for a_ in As: cele.append(('asym/%s-%s'%(a_,'lr'[r_.integers(2)]),float(np.clip(abs(r_.normal(0,.17)),0,.34))*D.get('asym',1)*(.25 if 'mouth' in a_ or 'jaw' in a_ else .7)))
        for sc,w in cele:
            if w>1e-4:
                if os.path.exists(M+'targets/'+sc+'.target.gz'): VB+=s.cel(sc)*w
                elif 'proportions' not in sc: print('BRAK CELU',sc)
        sk=D['wzrost']*10/(VB[:13380,1].max()-VB[:13380,1].min()); VB*=sk; VB[:,1]-=VB[:13380,1].min(); s.sk=sk; s.VB=VB; s.P=bb(VB); s.H=D['wzrost']/1.75
        s.GR=json.load(open(M+'mesh_metadata/basemesh_vertex_groups.json')); R=json.load(open(M+'rigs/standard/rig.game_engine.json')); R=R.get('bones',R); KO=s.KO=[]
        def kol(b):
            if b in KO: return
            if R[b]['parent']: kol(R[b]['parent'])
            KO.append(b)
        for b in R: kol(b)
        s.rod={b:R[b]['parent'] or None for b in KO}; s.KI=KI={b:i for i,b in enumerate(KO)}; s.W=np.zeros((s.NV,len(KO)),np.float32)
        for b,l in json.load(open(M+'rigs/standard/weights.game_engine.json'))['weights'].items():
            for i,w in l: s.W[i,KI[b]]=w
        s.W/=np.maximum(s.W.sum(1,keepdims=True),1e-6); s.G={}; s.K={}
        for b in KO:
            h,t=R[b]['head'],R[b]['tail']; s.G[b]=s.st(h['cube_name'][6:]); s.K[b]=s.st(t['cube_name'][6:]) if t['strategy']=='CUBE' else np.mean([s.P[i] for i in t['vertex_indices']],0)
        s.G['Root']=np.zeros(3); U='expression/units/caucasian/'; c=s.cel
        k2=lambda n:c(U+'eye'+n%'left')+c(U+'eye'+n%'right') if n[0]=='-' else c(U+'eyebrows-'+n%'left')+c(U+'eyebrows-'+n%'right'); s.MOR={'mrugnij':(c(U+'eye-left-closure')+c(U+'eye-right-closure'))*sk,'usta':c(U+'mouth-open')*sk*.55,'usmiech':(c(U+'mouth-corner-puller')*.75+c(U+'eye-left-slit')*.22+c(U+'eye-right-slit')*.22)*sk,'smutek':(c(U+'mouth-depression')*.6+c(U+'eyebrows-left-inner-up')*.7+c(U+'eyebrows-right-inner-up')*.7)*sk,
         'zlosc':(k2('%s-down')*1.0+c(U+'mouth-compression')*.55+c(U+'nose-compression')*.45+k2('-%s-slit')*.35+c(U+'mouth-depression')*.25)*sk,'brwi':(k2('%s-up')*.9+k2('-%s-opened-up')*.35)*sk,'oo':(c(U+'mouth-pursing')*.75+c(U+'mouth-protusion')*.45+c(U+'mouth-open')*.12)*sk,'ee':(c(U+'mouth-retraction')*.7+c(U+'mouth-part-later')*.35)*sk,'wargi':c(U+'mouth-compression')*sk*.8,'poliki':(k2('-%s-slit')*.45+c(U+'mouth-upward-retraction')*.10+c(U+'nose-left-elevation')*.15+c(U+'nose-right-elevation')*.15)*sk}
        import usta as US; s.UST=US.Usta(s.V0,s.F,sk); VB=s.UST.domknij(s.VB); MO=s.MOR; MO['usmiech']=US.usmiech(s.V0,sk,c); print('PARY WARG',len(s.UST.par))
        for m_ in('usmiech','smutek','zlosc','wargi','poliki'): MO[m_]=s.UST.domknij(VB+MO[m_])-VB
        s.VB=VB; s.P=bb(VB)
    def cel(s,sc):
        d=np.zeros((s.NV,3))
        for l in gzip.open(M+'targets/'+sc+'.target.gz','rt'):
            q=l.split()
            if len(q)==4 and q[0][0]!='#': d[int(q[0])]=[float(x) for x in q[1:]]
        return d
    def st(s,n): a,b=s.GR['joint-'+n][0]; return s.P[a:b+1].mean(0)
    def wk(s,X,*b): return X[...,[i for n,i in s.KI.items() if n.startswith(b)]].sum(-1)
    def mhclo(s,p):
        R=[];S=[1,1,1];c=False;dv=set();d=False
        for l in open(p,encoding='utf-8',errors='ignore'):
            q=l.split()
            if not q: continue
            if q[0] in('x_scale','y_scale','z_scale'): S['xyz'.index(q[0][0])]=(int(q[1]),int(q[2]),float(q[3]))
            elif q[0]=='verts': c=True;d=False
            elif q[0]=='delete_verts': c=False;d=True
            elif d and q[0][0].isdigit():
                i=0
                while i<len(q):
                    if i+2<len(q) and q[i+1]=='-': dv|=set(range(int(q[i]),int(q[i+2])+1)); i+=3
                    else: dv.add(int(q[i])); i+=1
            elif c and q[0].lstrip('-').isdigit() and len(q) in(1,9): R.append([int(q[0])]*3+[1,0,0,0,0,0] if len(q)==1 else [float(x) for x in q])
        R=np.array(R); return R[:,:3].astype(int),R[:,3:6],R[:,6:9],S,dv
    def ubierz(s,kat,morf=False):
        d=A+kat; I,b,of,S,dv=s.mhclo(glob.glob(d+'/*.mhclo')[0]); v,t,f,ft,_=obj_wczytaj(glob.glob(d+'/*.obj')[0])
        def dop(V): q=np.array([abs(V[a[0],i]-V[a[1],i])/a[2] if isinstance(a,tuple) else 1 for i,a in enumerate(S)]); return bb((V[I]*b[...,None]).sum(1)+of*q)
        w=np.maximum((s.W[I]*b[...,None]).sum(1),0); w/=np.maximum(w.sum(1,keepdims=True),1e-6); q=dop(s.VB)
        return dict(v=q,f=f,uv=[[tuple(t[i]) for i in x] for x in ft],w=w.astype(np.float32),mo={k:dop(s.VB+m)-q for k,m in s.MOR.items()} if morf else {},dv=dv)
def wybierz(m,fi):
    u=sorted({i for k in fi for i in m['f'][k]}); r={i:k for k,i in enumerate(u)}
    o={k:m[k][u] for k in m if isinstance(m[k],np.ndarray) and len(m[k])==len(m['v'])}; o.update(f=[[r[i] for i in m['f'][k]] for k in fi],uv=[m['uv'][k] for k in fi] if m.get('uv') else None,mo={k:x[u] for k,x in m.get('mo',{}).items()}); return o
def skladowe(m):
    n=len(m['v']); p=list(range(n))
    def zn(a):
        while p[a]!=a: p[a]=p[p[a]]; a=p[a]
        return a
    for f in m['f']:
        for a in f[1:]: p[zn(a)]=zn(f[0])
    g={}
    for k,f in enumerate(m['f']): g.setdefault(zn(f[0]),[]).append(k)
    return sorted(g.values(),key=lambda x:-len(x))
def podziel(m):
    """Catmull-Clark dla wszystkich atrybutow wierzcholkow; uv liniowo na scianie"""
    kl=[k for k in m if isinstance(m[k],np.ndarray)]; X=[m[k].reshape(len(m['v']),-1).astype(np.float64) for k in kl]+[x for x in m['mo'].values()]; sz=[x.shape[1] for x in X]; X=np.concatenate(X,1); n=len(X); F=m['f']; nf=len(F)
    FP=np.stack([X[f].mean(0) for f in F]); E={}; ef=[]
    for fi,f in enumerate(F):
        for a,b in zip(f,f[1:]+f[:1]):
            k=(a,b) if a<b else (b,a)
            if k not in E: E[k]=len(ef); ef.append([])
            ef[E[k]].append(fi)
    ne=len(ef); ev=np.array(list(E.keys())); cnt=np.array([len(x) for x in ef]); mid=X[ev].mean(1); fa=np.array([FP[x].mean(0) for x in ef]); brz=cnt!=2; EP=np.where(brz[:,None],mid,(mid+fa)/2)
    val=np.zeros(n); np.add.at(val,ev.ravel(),1); R=np.zeros_like(X); np.add.at(R,ev[:,0],mid); np.add.at(R,ev[:,1],mid); R/=np.maximum(val,1)[:,None]
    fv=np.zeros(n); Q=np.zeros_like(X); idx=np.array([i for f in F for i in f]); fid=np.array([k for k,f in enumerate(F) for _ in f]); np.add.at(Q,idx,FP[fid]); np.add.at(fv,idx,1); Q/=np.maximum(fv,1)[:,None]; v3=np.maximum(val,3)[:,None]; VP=(Q+2*R+(v3-3)*X)/v3
    bv=np.zeros(n); BS=np.zeros_like(X); eb=ev[brz]; np.add.at(BS,eb[:,0],X[eb[:,1]]); np.add.at(BS,eb[:,1],X[eb[:,0]]); np.add.at(bv,eb.ravel(),1); b=bv>0; VP[b]=np.where((bv[b]==2)[:,None],.75*X[b]+.125*BS[b],X[b]); VP[val==0]=X[val==0]
    Y=np.concatenate([VP,EP,FP]); f2,u2=[],[]
    for fi,f in enumerate(F):
        k=len(f); uv=m['uv'][fi] if m.get('uv') else [(0,0)]*k; c=(sum(q[0] for q in uv)/k,sum(q[1] for q in uv)/k); e=[n+E[(f[i],f[(i+1)%k]) if f[i]<f[(i+1)%k] else (f[(i+1)%k],f[i])] for i in range(k)]; um=[((uv[i][0]+uv[(i+1)%k][0])/2,(uv[i][1]+uv[(i+1)%k][1])/2) for i in range(k)]
        for i in range(k): f2.append([f[i],e[i],n+ne+fi,e[i-1]]); u2.append([uv[i],um[i],c,um[i-1]])
    o={'rodz':[fi for fi,f in enumerate(F) for _ in f]}; a=0
    for j,k in enumerate(kl+list(m['mo'])):
        x=Y[:,a:a+sz[j]]; a+=sz[j]
        if j<len(kl): o[k]=x.reshape((-1,)+m[k].shape[1:]).astype(m[k].dtype)
        else: o.setdefault('mo',{})[k]=x
    o.setdefault('mo',{}); o['f']=f2; o['uv']=u2 if m.get('uv') else None; return o
def normalne(v,f):
    N=np.zeros((len(v),3)); q=[(x[0],x[i],x[i+1]) for x in f for i in range(1,len(x)-1)]; q=np.array(q); p=v[q]; n=np.cross(p[:,1]-p[:,0],p[:,2]-p[:,0]); [np.add.at(N,q[:,i],n) for i in range(3)]; return N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-12)
def wygladz(m,n,k=.5,brzeg=False,klucz='v'):
    s=[set() for _ in m['v']]; be={}
    for f in m['f']:
        for a,b in zip(f,f[1:]+f[:1]): s[a].add(b); s[b].add(a); be[(min(a,b),max(a,b))]=be.get((min(a,b),max(a,b)),0)+1
    B=np.zeros(len(s),bool)
    for (a,b),c in be.items():
        if c==1: B[a]=B[b]=True
    ia=np.array([i for i,q in enumerate(s) for _ in q]); ib=np.array([j for q in s for j in q]); c=np.maximum(np.bincount(ia,minlength=len(s)),1)[:,None]
    x=m[klucz].astype(float)
    for _ in range(n):
        y=np.zeros_like(x); np.add.at(y,ia,x[ib]); y=x+(y/c-x)*k; x=y if brzeg else np.where(B[:,None],x,y)
    m[klucz]=x.astype(m[klucz].dtype); return B
def bvh(*ms):
    v,f,n=[],[],0
    for m in ms: v+=[Vector(x) for x in m['v']]; f+=[[i+n for i in q] for q in m['f']]; n+=len(m['v'])
    return BVHTree.FromPolygons(v,f)
