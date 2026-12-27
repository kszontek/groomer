# Rzesy i brwi jako pojedyncze wloski (rurki 3-boczne) oraz wilgotna krawedz dolnej powieki; wszystko z morfami twarzy
from ludzie_baza import *
MN=None
def nr(v): return v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-9)
def rurki(P,R,mo,q=3):
    """P (n,K,3) punkty, R (n,K) promienie, mo {nazwa:(n,K,3)}"""
    n,K=P.shape[:2]; t=nr(np.gradient(P,axis=1)); a=nr(np.cross(t,np.array([.31,.17,.93]))); b=np.cross(t,a); fi=np.arange(q)*2*np.pi/q
    v=P[:,:,None]+(a[:,:,None]*np.cos(fi)[None,None,:,None]+b[:,:,None]*np.sin(fi)[None,None,:,None])*R[:,:,None,None]; v=v.reshape(-1,3); f=[]
    for i in range(n):
        for k in range(K-1):
            for j in range(q): o=(i*K+k)*q; f.append([o+j,o+(j+1)%q,o+q+(j+1)%q,o+q+j])
    return dict(v=v,f=f,uv=None,mo={k:np.repeat(x.reshape(-1,3),q,0) for k,x in mo.items()})
def wstazki(P,R,mo,rng):
    """osie wloskow: 2 wierzcholki w punkcie (szerokosc nadaje shader); nz = styczna, ao = promien/.0002, skalp = los"""
    n,K=P.shape[:2]; t=nr(np.gradient(P,axis=1)); d=lambda a:np.repeat(a.reshape(-1,a.shape[-1]),2,0); v=d(P); tt=np.linspace(0,1,K); f=[];uv=[]
    for i in range(n):
        for k in range(K-1): o=(i*K+k)*2; f.append([o,o+1,o+3,o+2]); uv.append([(0,tt[k]),(1,tt[k]),(1,tt[k+1]),(0,tt[k+1])])
    return dict(v=v,f=f,uv=uv,nz=d(t),ao=np.repeat(np.clip(np.asarray(R).reshape(-1)/.0002,0,1),2).astype(np.float32),skalp=np.repeat(rng.random(n),K*2).astype(np.float32),mo={k:d(x) for k,x in mo.items()})
def siatka_karty(m,fi):
    """karta rzes: zwraca (R,T) = indeksy dlugich bokow siatki 13x5"""
    il={}; be={}
    for k in fi:
        f=m['f'][k]
        for a in f: il[a]=il.get(a,0)+1
        for a,b in zip(f,f[1:]+f[:1]): be.setdefault((min(a,b),max(a,b)),[]).append(1)
    s={}
    for (a,b),x in be.items():
        if len(x)==1: s.setdefault(a,[]).append(b); s.setdefault(b,[]).append(a)
    ro=[a for a,c in il.items() if c==1]; st=ro[0]; L=[st]; pop=None; a=st
    while True:
        n=[x for x in s[a] if x!=pop]; pop,a=a,n[0]
        if a==st: break
        L.append(a)
    ix=[i for i,a in enumerate(L) if a in ro]+[len(L)]; B=[L[ix[i]:ix[i+1]]+[L[ix[i+1]%len(L)]] for i in range(len(ix)-1)]; B=sorted(B,key=len)[-2:]; return B
def rzesy_brwi(C,D,glowa,oc,rng):
    KI=C.KI; o=[]; M_=D['plec']; H=C.H; B=bvh(glowa); star=D['wiek']>.8
    def gl_w(m): w=np.zeros((len(m['v']),len(C.KO)),np.float32); w[:,KI['head']]=1; m['w']=w; return m
    def probka(A,u): # A (13,3), u (n,) 0..1
        x=u*(len(A)-1); i=np.clip(x.astype(int),0,len(A)-2); f=(x-i)[:,None]; return A[i]*(1-f)+A[i+1]*f
    m=C.ubierz('eyelashes/eyelashes02',True); cz=[]; lz=[]
    for q in skladowe(m):
        a,b=siatka_karty(m,q); va,vb=m['v'][a],m['v'][b]; e=C.st('l-eye' if va[:,0].mean()>0 else 'r-eye'); 
        if np.linalg.norm(va-e,axis=1).mean()>np.linalg.norm(vb-e,axis=1).mean(): a,b=b,a
        if np.linalg.norm(m['v'][a[0]]-m['v'][b[0]])>np.linalg.norm(m['v'][a[0]]-m['v'][b[-1]]): b=b[::-1]
        R,T=m['v'][a],m['v'][b]; gora=T[:,2].mean()>R[:,2].mean(); boc=np.sign(e[0]); ku_n=(R[:,0]*boc); 
        if ku_n[0]>ku_n[-1]: a,b=a[::-1],b[::-1]; R,T=m['v'][a],m['v'][b]   # u=0 przy nosie
        n=int((125 if gora else 62)*(.62 if M_ else 1)*(.7 if star else 1)); u=np.sort(np.clip((np.arange(n)+rng.random(n))/n*.93+.05,0,1)); K=6; t=np.linspace(0,1,K)
        ut=np.clip(u+rng.normal(size=n)*.012+(np.round(u*n/2.6)*2.6/n-u)*.7,0,1); r=probka(R,u); d=nr(probka(T,ut)-r+rng.normal(size=(n,3))*.0009); L=((.0078*np.interp(u,[0,.25,.7,1],[.50,.82,1.05,.85]) if gora else .0040*np.interp(u,[0,.4,.8,1],[.5,.85,1.1,.9]))*(.72 if M_ else 1)*rng.uniform(.68,1.08,n))[:,None,None]
        zg=np.array([0,-.10,.62 if not M_ else .25]) if gora else np.array([0,-.35,.18]); r=r+nr(e-r)*.0003; d0=nr(d+np.array([0,-.30,-.22 if gora else .0])); P=r[:,None]+(d0[:,None]*t[None,:,None]+zg*(t[None,:,None]**2)*.75)*L
        mo={}
        for k,x in m['mo'].items(): dr,dt=probka(x[a],u),probka(x[b],ut); mo[k]=dr[:,None]+(dt-dr)[:,None]*np.minimum(t[None,:,None]*.8,1)
        cz.append(wstazki(P,np.broadcast_to((.000105 if not M_ else .000065)*(1-t**1.5*.75),(n,K))*1.0,mo,rng))
        if not gora:
            u=np.linspace(.0,1,34); r=probka(R,u); r=r+nr(e-r)*.00055+np.array([0,0,-.0001]); lz.append(rurki(r[None],np.full((1,34),.00050)*np.interp(u,[0,.06,.94,1],[1.5,1,1,.5]),{k:probka(x[a],u)[None] for k,x in m['mo'].items()},6))
    def zl(l):
        r=dict(v=np.concatenate([x['v'] for x in l]),f=[],uv=[u for x in l for u in x['uv']] if l[0].get('uv') else None,**{q:np.concatenate([x[q] for x in l]) for q in('nz','ao','skalp') if q in l[0]},mo={k:np.concatenate([x['mo'][k] for x in l]) for k in l[0]['mo']}); n=0
        for x in l: r['f']+=[[i+n for i in q] for q in x['f']]; n+=len(x['v'])
        return gl_w(r)
    o.append(('rzesy','rzesa',zl(cz))); o.append(('lzy','lza',zl(lz)))
    # brwi: gestosc z alfy tekstury, kierunek zalezny od miejsca
    kt='eyebrows/'+D['brwi']; m=C.ubierz(kt,True); im=bpy.data.images.load(glob.glob(A+kt+'/*.png')[0]); W,Hh=im.size; px=np.zeros(W*Hh*im.channels,np.float32); im.pixels.foreach_get(px); al=px.reshape(Hh,W,-1)[...,3 if im.channels==4 else 0]; cz=[]
    for q in skladowe(m):
        T=[];U=[]
        for k in q:
            f=m['f'][k]; uu=m['uv'][k]
            for i in range(1,len(f)-1): T.append((f[0],f[i],f[i+1])); U.append((uu[0],uu[i],uu[i+1]))
        T=np.array(T);U=np.array(U); p=m['v'][T]; ar=np.linalg.norm(np.cross(p[:,1]-p[:,0],p[:,2]-p[:,0]),axis=1); N=9000; k=rng.choice(len(T),N,p=ar/ar.sum()); s=np.sqrt(rng.random(N)); r2=rng.random(N); bc=np.stack([1-s,s*(1-r2),s*r2],1); uv=(U[k]*bc[...,None]).sum(1); a_=al[np.clip((uv[:,1]*Hh).astype(int),0,Hh-1),np.clip((uv[:,0]*W).astype(int),0,W-1)]
        gest=D.get('brwi_gest',1.); ok=np.nonzero(rng.random(N)<np.clip((a_-.10)*1.3,0,1))[0][:int((760 if M_ else 560)*gest*(.75 if star else 1))]; k,bc=k[ok],bc[ok]; n=len(k); x=(p[k]*bc[...,None]).sum(1); boc=np.sign(x[:,0].mean()); X=np.abs(x[:,0]); x0,x1=np.quantile(X,[.01,.99]); w=np.clip((X-x0)/(x1-x0),0,1)
        # linia srodka brwi
        ks=np.linspace(0,1,9); zs=np.array([np.average(x[:,2],weights=np.exp(-((w-c)/.09)**2)+1e-9) for c in ks]); dz=x[:,2]-np.interp(w,ks,zs); x[:,2]-=np.interp(w,ks,(zs-np.interp(ks,[0,1],[zs[0],zs[-1]]))*(0 if M_ else D.get('luk',.45))); kat=np.radians(np.interp(w,[0,.15,.45,.75,1],[82,58,28,-2,-24]))-np.clip(dz/.0035,-1,1)*np.radians(20)*gl(.1,.4,w)+rng.normal(size=n)*.13; d=np.stack([np.cos(kat)*boc,-np.ones(n)*.10,np.sin(kat)],1); K=5; t=np.linspace(0,1,K); L=rng.uniform(.0052,.0092,n)*np.interp(w,[0,.2,1],[.85,1,.72])*(1.15 if M_ else 1)*(1.15 if star else 1); P=np.zeros((n,K,3))
        for i in range(n):
            c,nn,_,_=B.find_nearest(Vector(x[i])); pp=np.array(c); 
            for j in range(K):
                c,nn,_,_=B.find_nearest(Vector(pp)); nn=np.array(nn); P[i,j]=np.array(c)+nn*(.00010+.0011*math.sin(t[j]*2.2)*(.5+.5*((i*7919)%97)/97)); dd=d[i]-nn*(d[i]@nn); dd/=np.linalg.norm(dd); pp=np.array(c)+dd*L[i]/(K-1)
        mo={g:np.repeat((xm[T][k]*bc[...,None]).sum(1)[:,None],K,1) for g,xm in m['mo'].items()}; cz.append(wstazki(P,np.broadcast_to((.000085 if not M_ else .000105)*np.array([.6,1,.9,.65,.2]),(n,K)),mo,rng))
    o.append(('brwi','brew',zl(cz))); return o
