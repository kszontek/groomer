# usta.py: domykanie warg (rowniez w morfach mimiki) i usmiech obejmujacy policzki i oczy. Uklad bazy MakeHuman: dm, y w gore, z do przodu
import numpy as np, bpy
from mathutils import Vector
from mathutils.kdtree import KDTree
def gl(a,b,x): t=np.clip((np.asarray(x,float)-a)/(b-a),0,1); return t*t*(3-2*t)
class Usta:
    def __init__(s,V0,F,sk):
        s.V0=V0; s.sk=sk; n=13380; X,Y,Z=V0[:,0],V0[:,1],V0[:,2]; s.R=R=np.where((np.arange(len(V0))<n)&(np.abs(X)<.60)&(Y>6.1)&(Y<7.1)&(Z>.75))[0]; inn=set(R.tolist()); N={i:set() for i in inn}
        for f in F:
            for a,b in zip(f,f[1:]+f[:1]):
                if a in inn and b in inn: N[a].add(b); N[b].add(a)
        s.N=N; kd=KDTree(len(R)); [kd.insert(Vector(V0[i]),int(i)) for i in R]; kd.balance(); par={}
        def blisko(i,g):
            o={i}; b={i}
            for _ in range(g): b=set().union(*[N[j] for j in b])-o; o|=b
            return o
        for i in R:
            if abs(X[i])>.27 or not 6.53<Y[i]<6.68 or Z[i]<1.25: continue
            t=blisko(i,5); q=[(d,j) for _,j,d in kd.find_range(Vector(V0[i]),.045) if j not in t]
            if q: par[int(i)]=min(q)[1]
        # strony: gorna / dolna warga
        s.par=[(i,j) if Y[i]>Y[j] else (j,i) for i,j in par.items()]; s.par=sorted(set(s.par)); U=sorted({a for a,_ in s.par}); L=sorted({b for _,b in s.par}); s.U,s.L=[u for u in U if u not in L],[l for l in L if l not in U]
        # odleglosc po siatce od ziaren kazdej strony
        import heapq
        def dl(z):
            D={i:9. for i in inn}; h=[]
            for i in z: D[i]=0.; h.append((0.,i))
            heapq.heapify(h)
            while h:
                d,i=heapq.heappop(h)
                if d>D[i]: continue
                for j in N[i]:
                    e=d+np.linalg.norm(V0[i]-V0[j])
                    if e<D[j]: D[j]=e; heapq.heappush(h,(e,j))
            return np.array([D[i] for i in R])
        s.dU,s.dL=dl(s.U),dl(s.L)
    def domknij(s,V,ile=1.,zakres=.20,luz=-.004):       # luz<0: wargi lekko docisniete
        V=V.copy(); 
        for _ in range(3):
            dA={}; 
            for u,l in s.par:
                d=(V[u]-V[l])-(s.V0[u]-s.V0[l])*s.sk; d[0]=0; d[1]=max(d[1]-luz*s.sk,0.) if d[1]>-.01 else d[1]*.0; d[2]*=.5; dA.setdefault(u,[]).append(-.5*d); dA.setdefault(l,[]).append(.5*d)
            for zi,dd in((s.U,s.dU),(s.L,s.dL)):
                z=[i for i in zi if i in dA]; P=s.V0[z]; D=np.array([np.mean(dA[i],0) for i in z]); q=s.V0[s.R]; w=np.exp(-(((q[:,None,0]-P[None,:,0])/.035)**2)-(((q[:,None,1]-P[None,:,1])/.12)**2)); w/=np.maximum(w.sum(1,keepdims=True),1e-9); inna=s.dL if zi is s.U else s.dU; k=gl(zakres,.0,dd)*(dd<=inna+1e-6); V[s.R]+=(w@D)*k[:,None]*ile
        return V
def usmiech(V0,sk,c,U='expression/units/caucasian/'):
    """uniesione policzki, bruzda nosowo-wargowa, kaciki na boki i w gore, dolne powieki"""
    X,Y,Z=V0[:,0],V0[:,1],V0[:,2]; ax=np.abs(X); sx=np.sign(X); pr=gl(.55,.9,Z)*(np.arange(len(V0))<13380); G=lambda cx,cy,rx,ry:np.exp(-((ax-cx)/rx)**2-((Y-cy)/ry)**2)*pr
    d=c(U+'mouth-corner-puller')*.27+c(U+'mouth-retraction')*.36+(c(U+'eye-left-slit')+c(U+'eye-right-slit'))*.11
    kat=G(.27,6.62,.12,.11); d+=np.stack([sx*.026*kat,.012*kat,-.022*kat],1)
    # wargi napiete: ciensze, plaskie, dolna uklada sie w lagodny luk
    wa=gl(.36,.24,ax)*gl(.21,.10,np.abs(Y-6.60))*gl(1.0,1.2,Z)*pr; dy=Y-6.60; d+=np.stack([X*.05*wa,-dy*.24*wa+.010*wa*(ax/.25)**2,-.020*wa*gl(.02,.09,np.abs(dy))],1)
    pol=G(.40,6.93,.17,.14); d+=np.stack([sx*.030*pol,.050*pol,.045*pol],1)
    t=np.clip((6.95-Y)/.42,0,1); nl=.155+.185*t**1.1; br=np.exp(-((ax-nl)/.022)**2)*gl(0,.15,t)*gl(1.,.72,t)*pr; d+=np.stack([sx*.004*br,0*br,-.026*br],1)
    pow_=G(.30,7.17,.14,.055); d+=np.stack([0*pow_,.022*pow_,.012*pow_],1); return d*sk
