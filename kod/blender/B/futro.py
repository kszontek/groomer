# Uklada siersc jako prawdziwe pasma: przewodniki (os kosmyka, fala S, polozenie przy ciele) -> wlosy pochodne (interpolacja, zbicie w kosmyk, skret, szum) -> AO miedzy kosmykami.
# Wynik: punkty kazdego wlosa w pozie spoczynkowej; to samo rysuje Cycles (cyk.py, Hair Curves) i gra (futro.glsl).
import numpy as np, math
from mathutils.kdtree import KDTree
def gl(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def jed(v): return v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-9)
def szum(P,f,sd):
    r=np.random.default_rng(sd); k=r.normal(size=(12,3))*f; o=r.uniform(0,6.28,(12,)); return np.sin(P@k.T+o).sum(1)/3.5
def kd_(P): k=KDTree(len(P)); [k.insert(p,i) for i,p in enumerate(P.tolist())]; k.balance(); return k
def poisson(R,odl,rng,g=None,wzd=1.):                    # srodki kosmykow; odstep wzdluz pola czesania wzd razy wiekszy niz w poprzek
    kr=float(odl.max())*wzd; kom=np.floor(R/kr).astype(int).tolist(); Rl=R.tolist(); gl_=(g if g is not None else R*0).tolist(); o2=(odl**2).tolist(); s={}; w=[]; S=[(a,b,c) for a in(-1,0,1) for b in(-1,0,1) for c in(-1,0,1)]; kw=1-1/wzd**2
    for i in range(len(R)):
        k=kom[i]; x,y,z=Rl[i]; r2=o2[i]; gx,gy,gz=gl_[i]; ok=True
        for a,b,c in S:
            for q in s.get((k[0]+a,k[1]+b,k[2]+c),()):
                dx,dy,dz=x-q[0],y-q[1],z-q[2]; al=dx*gx+dy*gy+dz*gz
                if dx*dx+dy*dy+dz*dz-kw*al*al<r2: ok=False; break
            if not ok: break
        if ok: s.setdefault(tuple(k),[]).append((x,y,z)); w.append(i)
    return np.array(w)
def uloz(R,N,cechy,sdf,SK,FP,rng,seg=9,log=print):
    """R,N: nasady i normalne wlosow (losowe, rownomierne); cechy: L,U,g,fala,am,odst (tablice); sdf(P)->odleglosc od skory; SK: skala ciala.
    Kosmyk = smuga wzdluz pola czesania: wspolna os dluzsza niz wlos, wlosy wyrastaja po drodze i plyna wzdluz osi, wiec fala S jest ciagla."""
    n=len(R); c=dict(cechy); c['L']=np.maximum(c['L'],2.5e-4); WZ=FP.get('wzd',2.4); od=c['odst']; od=od*np.clip(1+.30*szum(R,60/SK,41)+.16*rng.normal(size=n),.62,1.6); gt_=jed(c['g']-N*(c['g']*N).sum(1,keepdims=True)); wi=c.get('wir',0)*(szum(R,11/SK,77)+.6*szum(R,32/SK,78)); gt_=gt_*np.cos(wi)[:,None]+np.cross(N,gt_)*np.sin(wi)[:,None]; per=rng.permutation(n)[:min(n,130000)]; w=per[poisson(R[per],od[per],rng,gt_[per],WZ)]; m=len(w); Gp,Gn=R[w],N[w]; q={k:v[w] for k,v in c.items()}; gt=gt_[w]; ob_=od[w]
    log('KOSMYKI',m); kd=kd_(Gp); KN=min(16,m)
    lok=np.empty(n,int); sas=np.empty((n,3),int); wg=np.empty((n,3)); Rl=(R+rng.normal(size=(n,3))*(od*.14)[:,None]).tolist(); kw=1-1/WZ**2
    for i in range(n):
        e=kd.find_n(Rl[i],KN); j=np.fromiter((x[1] for x in e),int); v=R[i]-Gp[j]; al=(v*gt[j]).sum(1); d=np.sqrt(np.maximum((v*v).sum(1)-kw*al*al,0)); d=d*(3.4-2.4*np.clip(Gn[j]@N[i],-.3,1)); o=np.argsort(d)[:3]
        if len(o)<3: o=np.resize(o,3)
        lok[i]=j[o[0]]; sas[i]=j[o]; wg[i]=1/(d[o]+1e-4)**2
    wg/=wg.sum(1,keepdims=True)
    # os: cofniecie o pol odstepu pod wlos, potem marsz po ciele wzdluz pola; wysokosc warstwy rosnie od nasady, koniec opada na sasiadow
    L=q['L']*(1+FP.get('los_dl',.14)*rng.uniform(-1,1,m)); U=q['U']; ha=np.minimum(ob_*WZ*.62,L*.8); Lg=2*ha+L*1.12; SG=seg*2; da=Lg/SG; e=.0035*SK; I3=np.eye(3)
    def grad(p): D=sdf(p); return D,np.stack([sdf(p+I3[a]*e)-D for a in range(3)],1)
    def pole(p,nn): j=np.fromiter((kd.find(x)[1] for x in p.tolist()),int); return gt[j]*np.clip((nn*Gn[j]).sum(1),0,1)[:,None]
    p=Gp.copy(); nn=Gn.copy()
    for _ in range(3): p=p-gt*(ha/3)[:,None]; D,gr=grad(p); nn=jed(jed(gr)*.8+nn*.2); p=p-nn*D[:,None]
    t=pole(p,nn)+gt*.35; t=jed(t-nn*(t*nn).sum(1,keepdims=True)); ka=FP.get('rozrzut',.22)*rng.normal(size=m).clip(-2,2)*q.get('roz',np.ones(m)); B0=np.cross(nn,t); t=jed(t*np.cos(ka)[:,None]+B0*np.sin(ka)[:,None])
    C=np.empty((m,SG+1,3)); NN=np.empty_like(C); TT=np.empty_like(C); warst=rng.uniform(FP.get('warst',.45),1.,m); hm=L*U*FP.get('grub',.42)*warst; gz=FP.get('ciez',.22); wolny=q.get('wisi',np.zeros(m)); C[:,0]=p; NN[:,0]=nn; TT[:,0]=t; u0=2*ha+.35*L
    for k in range(1,SG+1):
        x=k*da; wz=wolny*gl(0,1,(x-ha)/np.maximum(L,1e-4)*1.6); t=jed(t-np.array([0,0,1.])*(gz*gl(0,Lg,x)*.10)[:,None]); p=p+t*da[:,None]; D,gr=grad(p); nn=jed(jed(gr)*.8+nn*.2); cel=hm*(.30+.70*gl(0,u0,x))*(1-FP.get('opad',.35)*gl(.72*Lg,Lg,x)); pow_=gl(.045,.022,D); p=p+nn*(np.clip(cel-D,-.006*max(1,SK),.02)*pow_*(1-wz)*.8+np.maximum(.0012-D,0)*wz)[:,None]
        t=t+pole(p,nn)*FP.get('zgod',.30)*.6; t=jed(t-nn*(t*nn).sum(1,keepdims=True)*(1-wz)[:,None]-np.array([0,0,1.])*wz[:,None]*.45); C[:,k]=p; NN[:,k]=nn; TT[:,k]=t
    # fala S: faza zgodna w platach (sasiednie kosmyki faluja podobnie), skret w bok i lekko od skory
    a_=np.arange(SG+1)[None]*da[:,None]; lam=q['fala']; am=q['am']; lamj=lam*np.clip(1+.20*szum(Gp,30/SK,8)+.12*rng.normal(size=m),.65,1.6); fz=szum(Gp,FP.get('zgodf',22)/SK,3)*FP.get('szumf',2.0)+rng.uniform(-1,1,m)*FP.get('losf',.8)-2*math.pi*(Gp*gt).sum(1)/lam*FP.get('ciag',1.)
    BB=jed(np.cross(NN,TT)); f=2*math.pi*a_/lamj[:,None]+fz[:,None]; A=(am*lamj)[:,None]*(1+.25*np.sin(f*.37+fz[:,None]))*gl(0,.5*lamj[:,None],a_); fn=FP.get('fala_n',.62)
    W=(A*np.sin(f))[...,None]*BB+(A*fn*np.cos(f+.5))[...,None]*NN
    C=C+W; D=sdf(C.reshape(-1,3)).reshape(m,-1); C=C+NN*(np.maximum(.0012-D,0))[...,None]
    # wlosy: nasada na skorze, potem dolaczaja do swojej smugi
    dc=R-Gp[lok]; a0=np.clip((dc*gt[lok]).sum(1)+ha[lok],0,2*ha[lok]); lat=(dc*np.cross(Gn[lok],gt[lok])).sum(1); rl=od; ee=np.clip(np.abs(lat)/rl,0,1.2); dl=c['L']*np.clip((1.05-FP.get('klin',.25)*ee**1.5)*rng.uniform(.78,1.08,n),.3,1.15); s=np.linspace(0,1,seg+1)
    kep=FP.get('kep',.78)*(1-q['luz'][lok] if 'luz' in q else np.ones(n)); lz=rng.random(n)<FP.get('luzne',.05); kep=np.where(lz,kep*.35,kep); wyst=np.where(lz,rng.random(n)**1.5*FP.get('wyst',0.)*c.get('wys',1.)*np.minimum(c['L'],.05)*(c['U']>.2),0); wp=gl(.0,FP.get('wpad',.42),s); prof=(1-gl(.02,.60,s)*(1-FP.get('szer_k',.42)))*(1-FP.get('czub',.35)*gl(.62,1.,s))
    NS_=int(FP.get('pod',6)); su=lok*NS_+rng.integers(0,NS_,n); sr_=rng.random((m*NS_,4)); so=((sr_[:,0]-.5)*1.25)[su]*rl; sg=((sr_[:,1]-.5)*2*FP.get('pod_g',.35))[su]*rl; sph=((sr_[:,2]-.5)*2.6)[su]; pk_=FP.get('pod_k',.62); gru=rng.normal(size=n).clip(-1.6,1.6)*FP.get('plask',.18)*rl
    pr=rng.uniform(-1,1,(n,3)); fr=rng.uniform(0,6.28,(n,2)); X=np.empty((n,seg+1,3),np.float32)
    def pr_(T_,g,a): x=np.clip(a/da[g],0,SG-1e-3); i=x.astype(int); fk=(x-i)[:,None]; return T_[g,i]*(1-fk)+T_[g,i+1]*fk
    c00=[pr_(C,sas[:,b],np.clip((( R-Gp[sas[:,b]])*gt[sas[:,b]]).sum(1)+ha[sas[:,b]],0,2*ha[sas[:,b]])) for b in range(3)]; a00=[np.clip(((R-Gp[sas[:,b]])*gt[sas[:,b]]).sum(1)+ha[sas[:,b]],0,2*ha[sas[:,b]]) for b in range(3)]
    for k in range(seg+1):
        a=a0+s[k]*dl; own=pr_(C,lok,a); bb=pr_(BB,lok,a); nk=pr_(NN,lok,a); inter=sum((pr_(C,sas[:,b],a00[b]+s[k]*dl)-c00[b])*wg[:,b:b+1] for b in range(3)); kk=(kep*wp[k])[:,None]
        zs=pk_*gl(.10,.50,s[k]); wv=am[lok]*lamj[lok]*FP.get('pod_f',.38)*gl(.1,.5,s[k]); ff=2*math.pi*a/lamj[lok]+fz[lok]+sph; bok=(lat*(1-zs)+(so+lat*.22)*zs)*prof[k]+wv*np.sin(ff); gor=(gru+sg)*gl(0,.4,s[k])+wv*.5*np.cos(ff)
        F=R+inter+N*(hm[lok]*.55*gl(0,.45,s[k])+wyst*s[k]**1.4)[:,None]; Y=F*(1-kk)+(own+bb*bok[:,None]+nk*gor[:,None])*kk
        q_=FP.get('szum',.05)*np.minimum(c['L'],.05)*gl(.05,1.,s[k])*np.where(lz,2.6,1.); ph=s[k]*5.5; X[:,k]=Y+(pr*np.stack([np.sin(fr[:,0]+ph),np.sin(fr[:,1]+ph*1.13),np.cos(fr[:,0]+ph*.9)],1))*q_[:,None]
    zle=~np.isfinite(X).all((1,2)); dal=np.abs(X-R[:,None]).max((1,2))>4*c['L']+.03; zle|=dal
    if dal.any(): j=np.nonzero(dal)[0][:4]; log('DALEKO',int(dal.sum()),'L',c['L'][j],'U',c['U'][j],'hm',hm[lok[j]],'da',da[lok[j]],'Llok',L[lok[j]],'a0',a0[j],'od',od[j],'lamj',lamj[lok[j]],'R',R[j].round(3).tolist(),'C',np.abs(C[lok[j]]).max((1,2)),'am',am[lok[j]])
    zle=zle; X[zle]=R[zle][:,None]+N[zle][:,None]*(s[None,:,None]*.002); log('ZLE',int(zle.sum()))
    X=X-(X[:,:1]-(R-N*.0004)[:,None]).astype(np.float32); D=sdf(X[:,1:].reshape(-1,3)).reshape(n,-1); X[:,1:]+=(N[:,None]*np.maximum(.0006-D,0)[...,None]).astype(np.float32)
    dc=np.cross(Gn[lok],gt[lok])*lat[:,None]; log('WLOSY',n,'dl',float(c['L'].mean())); return dict(pt=sr_[:,3][su],X=X,lok=lok,dc=dc,ee=ee,m=m,s4=rng.random((m,4)),c=c,Gp=Gp,GC=C)
def ao(X,sdf,SK,FP,wok=.0022,log=print):                 # widocznosc nieba w gestosci wlosow: ciemne szczeliny miedzy kosmykami, jasne wierzchy
    wok=wok*max(.35,SK); n,k,_=X.shape; lo=X.min((0,1))-wok*3; hi=X.max((0,1))+wok*3; d=np.ceil((hi-lo)/wok).astype(int); g=np.zeros(d.prod(),np.float32)
    for t in np.linspace(.12,1,3*(k-1)):
        x=t*(k-1); i=min(int(x),k-2); f=x-i; q=((X[:,i]*(1-f)+X[:,i+1]*f-lo)/wok).astype(int); g+=np.bincount(np.ravel_multi_index(q.T,d),minlength=len(g)).astype(np.float32)
    g/=np.percentile(g[g>0],75); g=g.reshape(d); kier=[(0,0,1),(.8,0,.6),(-.8,0,.6),(0,.8,.6),(0,-.8,.6),(.95,.0,-.1),(-.95,0,-.1),(0,.95,-.1),(0,-.95,-.1),(.0,.0,-1.)]; wa=[1.5,1.2,1.2,1.2,1.2,.8,.8,.8,.8,.35]; O=np.zeros((n,4),np.float32)
    for j,t in enumerate((.12,.42,.72,1.)):
        x=t*(k-1); i=min(int(x),k-2); f=x-i; P=X[:,i]*(1-f)+X[:,i+1]*f; su=0
        for v,w in zip(kier,wa):
            v=np.array(v)/np.linalg.norm(v); od=np.zeros(n,np.float32)
            for kr,dl in((1.2,1),(2.3,1.2),(3.8,1.6),(5.8,2.2),(8.5,3.)):
                q=((P+v*kr*wok-lo)/wok).astype(int); q=np.clip(q,0,d-1); od+=g[q[:,0],q[:,1],q[:,2]]*dl
            z=sdf(P+v*.012*max(.4,SK)); su=su+w*np.exp(-FP.get('ao_k',.16)*od)*gl(-.004,.004,z)
        O[:,j]=su/sum(wa)
    log('AO',O.mean(0).round(3)); return O
