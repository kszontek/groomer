# Czapka z daszkiem i kask: siatki dopasowane do glowy (przod = -Y, lewa = +X, gora = +Z); linia brzegu wspolna z wlosami
import numpy as np, math
PAR=dict(czapka=(.056,-.33,.0095,.014),kask=(.062,-.20,.026,.034))   # wysokosc nad okiem z przodu, spadek ku tylowi, luz z bokow, luz z gory
def linia(typ,oko,y): a,b,_,_=PAR[typ]; return oko[2]+a+b*np.maximum(np.asarray(y)-oko[1],0)
def gl(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def _siatka(P,uv0,zamk=True):
    """P (R,A,3) pierscienie; uv0(r,a)->(u,v)"""
    R,A=P.shape[:2]; f=[];uv=[]
    for i in range(R-1):
        for j in range(A if zamk else A-1):
            k=(j+1)%A; f.append([i*A+j,i*A+k,(i+1)*A+k,(i+1)*A+j]); uv.append([uv0(i,j),uv0(i,j+1),uv0(i+1,j+1),uv0(i+1,j)])
    return dict(v=P.reshape(-1,3).copy(),f=f,uv=uv,mo={})
def zlacz(l):
    o=dict(v=np.concatenate([m['v'] for m in l]),f=[],uv=[],mo={}); n=0
    for m in l: o['f']+=[[i+n for i in q] for q in m['f']]; o['uv']+=m['uv']; n+=len(m['v'])
    return o
def _kopula(typ,gv,oko,H,A=96,R=26,pro=None):
    _,_,lb,lg=PAR[typ]; hv=gv[gv[:,2]>linia(typ,oko,gv[:,1])-.004]; ax=np.abs(hv[:,0]).max()+lb; y0,y1=hv[:,1].min()-lb,hv[:,1].max()+lb; zt=hv[:,2].max()+lg; yc=y0+(y1-y0)*.52; an=np.arange(A)/A*2*np.pi-np.pi   # 0 = przod
    P=np.zeros((R,A,3)); fr=np.linspace(0,1,R)
    ex=.66 if typ=='czapka' else .86
    for i,t in enumerate(fr):
        fi=t*np.pi/2; c=math.cos(fi)**ex if t<1 else 0.; s=math.sin(fi)**(.96 if typ=='czapka' else 1.)
        ca,sa=np.cos(an),np.sin(an); x=np.sign(sa)*np.abs(sa)**.94*ax*c; ry=np.where(ca>0,yc-y0,y1-yc); y=yc-np.sign(ca)*np.abs(ca)**.94*ry*c
        yb=yc-np.sign(ca)*np.abs(ca)**.94*ry; zl=linia(typ,oko,yb); P[i]=np.stack([x,y,zl+(zt-zl)*s],1)
    if pro is not None:                                    # czapka zawsze na zewnatrz glowy, potem wygladzenie
        c=np.array([0,yc,P[0][:,2].mean()-.01]); mi=lb*.75
        for it in range(5):
            for i in range(R):
                for j in range(A):
                    d=P[i,j]-c; l=np.linalg.norm(d); d/=l; r=pro(c,d)
                    if r is not None and l<r+mi: P[i,j]=c+d*(r+mi)
            if it<4: Q=P.copy(); Q[1:-1]=P[1:-1]*.4+(P[:-2]+P[2:]+np.roll(P,1,1)[1:-1]+np.roll(P,-1,1)[1:-1])*.15; Q[0]=P[0]*.4+(np.roll(P[0],1,0)+np.roll(P[0],-1,0))*.3; P=Q; P[-1]=P[-1].mean(0)
    if typ=='czapka':                                       # usztywniony przod stoi bardziej pionowo, material lekko pracuje
        for i,t in enumerate(fr): w=np.exp(-(an/.55)**2)*math.sin(math.pi*min(t*1.15,1)); P[i,:,1]-=w*.010; P[i,:,2]+=w*.006; P[i]+=(np.sin(an*7+t*5)*.0008+np.sin(an*3-t*9)*.0010)[:,None]*np.array([0,0,1])*math.sin(math.pi*t)
    return P,an,(ax,y0,y1,yc,zt)
def czapka(gv,oko,H,pro=None):
    P,an,(ax,y0,y1,yc,zt)=_kopula('czapka',gv,oko,H,pro=pro); R,A=P.shape[:2]; c=P.reshape(-1,3).mean(0)
    sz=np.min(np.abs(((an[:,None]-np.radians([0,60,120,180,-60,-120]))+np.pi)%(2*np.pi)-np.pi),1); 
    for i in range(1,R-1): P[i]-=((P[i]-c)/np.linalg.norm(P[i]-c,axis=1,keepdims=True))*(np.exp(-(sz/.035)**2)*.0012)[:,None]     # rowki szwow klinow
    t=np.linspace(0,1,R); u=lambda i,j:(j/A,.22+.78*t[i]); D=_siatka(P,u)
    # podwiniety brzeg (opaska potowa)
    W=np.stack([P[0],P[0]*np.array([1,1,1])+np.array([0,0,-.0015]),c+(P[0]-c)*np.array([.965,.965,1]),c+(P[0]-c)*np.array([.935,.935,1])+np.array([0,0,.020])]); O=_siatka(W[::-1],lambda i,j:(j/A,.205)); 
    # daszek: gora i spod, zaokraglony, wygiety po bokach
    M=41; b=np.radians(np.linspace(-66,66,M)); iu=(b+np.pi)/(2*np.pi)*A; i0=iu.astype(int); f=(iu-i0)[:,None]; K=P[0][i0]*(1-f)+P[0][(i0+1)%A]*f; N=12; G=np.zeros((N,M,3)); q=b/b[-1]; L=.093*H/1.75*np.sqrt(np.clip(1-np.abs(q)**2.6,0,1))+.001
    for i in range(N): s=i/(N-1); G[i]=K+np.stack([K[:,0]*.10*s,-L*s,-(.004*s+.015*s*s)-(.026*q*q)*s*np.sqrt(np.clip(1-np.abs(q)**4,0,1))],1)
    G[0]+=np.array([0,.004,.002]); gr=np.array([0,0,.0030]); Z=np.concatenate([G+gr*.5,(G[-1:]+np.array([0,-.0014,0])),(G-gr*.5)[::-1]]); nz=len(Z); V=_siatka(Z,lambda i,j:(j/(M-1),(.18*(1-i/(N-1)) if i<N else .18*(i-N)/(N-1)*.98+.002)),False)
    # guzik
    th=np.linspace(0,2*np.pi,14,endpoint=False); T=P[-1].mean(0); B=np.stack([T+np.stack([np.cos(th)*r,np.sin(th)*r,0*th+h],1) for r,h in((.0070,-.002),(.0068,.0018),(.0045,.0034),(.0001,.0038))]); B=_siatka(B,lambda i,j:(.02+.01*j/14,.30))
    return zlacz([D,O,V,B])
def kask(gv,oko,H,pro=None):
    P,an,(ax,y0,y1,yc,zt)=_kopula('kask',gv,oko,H,A=120,R=34,pro=pro); R,A=P.shape[:2]; c=np.array([0,yc,P[0][:,2].mean()])
    x=P[...,0]; h=(P[...,2]-P[0][None,:,2])/(zt-P[0][None,:,2]); zeb=sum(np.exp(-((x-k)/.0060)**4) for k in(-.030,0,.030)); P[...,2]+=zeb*gl(.45,.75,h)*.0045; d=(P-c)/np.linalg.norm(P-c,axis=2,keepdims=True); P+=d*(zeb*gl(.35,.6,h)*(1-gl(.6,.9,h))*.003)[...,None]
    t=np.linspace(0,1,R); D=_siatka(P,lambda i,j:(j/A,.1+.9*t[i]))
    # brzeg: rynienka i krotki daszek z przodu
    ro=.007+.034*np.exp(-(an/.62)**4); e=np.stack([np.sin(an),-np.cos(an),0*an],1); p=P[0]; Q=np.stack([p+np.array([0,0,.001]),p+e*(ro*.5)[:,None]+np.array([0,0,-.0035]),p+e*ro[:,None]+np.stack([0*an,0*an,-.005-.16*(ro-.007)],1),p+e*(ro+.0012)[:,None]+np.stack([0*an,0*an,-.0075-.16*(ro-.007)],1),p+e*(ro-.002)[:,None]+np.stack([0*an,0*an,-.0072-.16*(ro-.007)],1),p-e*.003+np.array([0,0,-.004]),c+(p-c)*np.array([.86,.86,1])+np.array([0,0,.020])])
    B=_siatka(Q[::-1],lambda i,j:(j/A,.05)); 
    # wiezba: opaska na czole i pasek z tylu
    W=np.stack([c+(p-c)*np.array([s,s,1])+np.array([0,0,z]) for s,z in((.915,-.004),(.905,-.004),(.90,.026),(.91,.026),(.915,-.004))]); W=_siatka(W,lambda i,j:(j/A,.02))
    return zlacz([D,B]),W
