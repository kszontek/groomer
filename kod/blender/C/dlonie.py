# Dlonie z bliska: rekawiczki z prawdziwymi faldami w siatce i zwinietym mankietem, wloski na przedramieniu
from ludzie_baza import *
def szum(p,f,s=0):                                       # szum wartosci 3D, -1..1
    r=np.random.default_rng(100+s); T=r.uniform(-1,1,4096); q=np.asarray(p,float)*f+r.uniform(0,9,3); i=np.floor(q).astype(int); a=q-i; a=a*a*(3-2*a); o=0
    for x in(0,1):
        for y in(0,1):
            for z in(0,1): o=o+T[((i[...,0]+x)*73+(i[...,1]+y)*157+(i[...,2]+z)*311)%4096]*(a[...,0] if x else 1-a[...,0])*(a[...,1] if y else 1-a[...,1])*(a[...,2] if z else 1-a[...,2])
    return o
grzb=lambda x:(1-np.abs(np.sin(np.pi*x)))**2             # waskie grzbiety faldek
PAL=('thumb','index','middle','ring','pinky')
def petle(m):
    be={}
    for f in m['f']:
        for a,b in zip(f,f[1:]+f[:1]): k=(min(a,b),max(a,b)); be[k]=None if k in be else (a,b)
    nx={a:b for x in be.values() if x for a,b in[x]}; o=[]
    while nx:
        a=next(iter(nx)); l=[a]; b=nx.pop(a)
        while b!=a and b in nx: l.append(b); b=nx.pop(b)
        o.append(l)
    return [l for l in o if len(l)>8]
def rekawice(m,C,G,nad,lok,poz=2):
    m['v']=m['v'].astype(float); N=normalne(m['v'],m['f']); mk=gl(.92,.82,m['t']); m['v']=m['v']+N*(.0009+.0040*mk)[:,None]; m.pop('mo',None); m['mo']={}; m['uv']=None
    m=podziel(m); m=podziel(m) if poz>1 else m; v=m['v']; t=m['t']; N=normalne(v,m['f']); h=np.zeros(len(v)); cien=np.zeros(len(v)); n1,n2,n3=szum(v,170,1),szum(v,75,2),szum(v,38,3)
    for s in 'lr':
        st=v[:,0]*(1 if s=='l' else -1)>0; o=nad[s]-lok[s]; Lp=np.linalg.norm(o); o=o/Lp; d=v-nad[s]; al=d@o; e1=np.cross(o,[0,1.,0]); e1/=np.linalg.norm(e1); e2=np.cross(o,e1); fi=np.arctan2(d@e2,d@e1)
        for p in PAL:
            for k in(1,2,3):
                b='%s_%02d_%s'%(p,k,s)
                if b not in G or (p=='thumb' and k==1): continue
                a=np.array(C.K[b])-np.array(G[b]); a=a/np.linalg.norm(a); q=v-np.array(G[b]); u=q@a; rd=np.linalg.norm(q-u[:,None]*a,axis=1); w=.0125 if k==1 else .0085; ms=np.exp(-(u/w)**2)*gl(.019 if k==1 else .0145,.010,rd)*st
                g=grzb(u/(.0062 if k==1 else .0048)+.55*n1+.5*n2); A_=(.00050 if k==1 else .00062); h+=ms*(g-.25)*A_*(.7+.6*n2); cien+=ms*(1-g)*.25
        # nadgarstek: skosne faldy poprzeczne, dalej luzny mankiet
        ms=np.exp(-((al-.004)/.020)**2)*st; g=grzb(al/.0125+.55*n2+.30*np.sin(fi*2+1)+.6*n3); h+=ms*(g-.3)*.0021*(.65+.6*n3); cien+=ms*(1-g)*.30
        mm=gl(-.010,-.034,al)*st; g=grzb(fi*1.45+al*16*np.sin(fi+.7)+.55*n3+.3*n2); h+=mm*(np.maximum((g-.3)*.0024+.0010*n3,-.0004)+.0008); cien+=mm*(1-g)*.18
        # dlon: napiete fałdy od kciuka i luz na grzbiecie
        md=gl(.006,.030,al)*gl(.092,.070,al)*st; k_=d@e1*.7+d@e2*.7; g=grzb(k_/.021+al/.034+.9*n3+.35*n2); h+=md*(g-.3)*.0009*gl(-.15,.55,n3+n2*.4); cien+=md*(1-g)*.08*gl(-.15,.55,n3)
    h+=.00012*n1; m['v']=v+N*h[:,None]; m['zm']=cien
    # wywiniety brzeg mankietu: walek
    P_=petle(m); dod=[]
    for l in P_:
        x=m['v'][l].copy()
        for _ in range(10): x=x*.5+(np.roll(x,1,0)+np.roll(x,-1,0))*.25
        m['v'][l]=x; c=x.mean(0); T=nr_(np.roll(x,-1,0)-np.roll(x,1,0)); a=nr_(x-c); a=nr_(a-T*(a*T).sum(1,keepdims=True)); b=np.cross(T,a); q=7; n=len(l); r=.00105; vv=(x[:,None]+a[:,None]*.0004+(a[:,None]*np.cos(np.arange(q)*2*np.pi/q)[None,:,None]+b[:,None]*np.sin(np.arange(q)*2*np.pi/q)[None,:,None])*r).reshape(-1,3); dod.append((l,vv,[[i*q+j,i*q+(j+1)%q,((i+1)%n)*q+(j+1)%q,((i+1)%n)*q+j] for i in range(n) for j in range(q)],q))
    for l,vv,ff,q in dod:
        n0=len(m['v'])
        for k in list(m):
            if isinstance(m[k],np.ndarray) and len(m[k])==n0 and k!='v': m[k]=np.concatenate([m[k],np.repeat(m[k][l],q,0)])
        m['v']=np.concatenate([m['v'],vv]); m['f']=list(m['f'])+[[i+n0 for i in f] for f in ff]
    print('REKAWICE',len(m['v']),len(m['f']),'petli',len(P_),[len(x) for x in P_]); return m
def nr_(v): return v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-9)
def wlosy_rak(C,D,sk,tt,G,nad,lok,rng,wstazki):
    """sk = odslonieta skora (v,f,w,t): krotkie wloski na przedramieniu (i grzbiecie dloni u mezczyzn)"""
    M_=D['plec']; v=sk['v']; F=np.array([(q[0],q[i],q[i+1]) for q in sk['f'] for i in range(1,len(q)-1)]); t=sk['t']; Tt=t[F].min(1); F=F[(Tt>.10)&(t[F].max(1)<(1.55 if M_ else .98))]
    if len(F)<20: return None
    Nn=normalne(v,sk['f']); p=v[F]; ar=np.linalg.norm(np.cross(p[:,1]-p[:,0],p[:,2]-p[:,0]),axis=1); n=int((2300 if M_ else 1500)*D.get('wloski_rak',1.)); k=rng.choice(len(F),n*2,p=ar/ar.sum()); a,b=np.sqrt(rng.random(n*2)),rng.random(n*2); bc=np.stack([1-a,a*(1-b),a*b],1); x=(p[k]*bc[...,None]).sum(1); N=nr_((Nn[F[k]]*bc[...,None]).sum(1)); T_=(t[F[k]]*bc).sum(1); W=(sk['w'][F[k]]*bc[...,None]).sum(1)
    s=np.where(x[:,0]>0,1,-1); ax=np.where((s>0)[:,None],nr_((nad['l']-lok['l'])[None]),nr_((nad['r']-lok['r'])[None])); zew=nr_(np.stack([s*1.,.55+0*s,.35+0*s],1)); g=gl(-.75,.55,(N*zew).sum(1))*(1-.75*gl(.97,1.02,T_)); ok=np.nonzero(rng.random(n*2)<.10+.9*g)[0][:n]; x,N,W,ax,zew,T_=x[ok],N[ok],W[ok],ax[ok],zew[ok],T_[ok]; n=len(x)
    d=nr_(ax*.8+zew*.35+np.array([0,.25,-.35])+rng.normal(size=(n,3))*.28); d=nr_(d-N*(d*N).sum(1,keepdims=True)); K=5; u=np.linspace(0,1,K); L=rng.uniform(.0055,.0105,n)*(1.35 if M_ else .85); P=x[:,None]+(d[:,None]*u[None,:,None]+N[:,None]*(.42*u-.30*u**2)[None,:,None])*L[:,None,None]
    r=wstazki(P,np.broadcast_to((.000040 if M_ else .000024)*np.array([1,.95,.8,.55,.15]),(n,K)),{},rng); r['w']=np.repeat(W,K*2,0).astype(np.float32); return r
