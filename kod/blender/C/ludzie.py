# Groomerka i klienci: blender -b --factory-startup -P ludzie.py -- <id> -> web/dane/postac_<id>.json/.bin + blender/pod/uv_<id>.json
import sys; sys.path.insert(0,'D:/gra/groomer_prace/C/blender')
from ludzie_baza import *
from obsada_groomer import OBSADA
from ludzie_wlosy import fryzura
from tkaniny import *
from wloski import rzesy_brwi
ID=sys.argv[sys.argv.index('--')+1]; D=OBSADA[ID]; OUT='D:/gra/groomer_prace/C/dane/ludzie/'; rng=np.random.default_rng(sum(map(ord,ID)))
C=Cialo(D); P,W,KI,H=C.P,C.W,C.KI,C.H; NB=len(C.KO); G=C.G; lok={s:G['lowerarm_'+s] for s in 'lr'}; nad={s:G['hand_'+s] for s in 'lr'}; bar={s:G['upperarm_'+s] for s in 'lr'}
DL=('hand','index','middle','ring','pinky','thumb'); NOWE=[]
def kosc(n,rodzic,p): KI[n]=len(C.KO); C.KO.append(n); C.rod[n]=rodzic; C.G[n]=p; NOWE.append(n)
for s in 'lr': kosc('oko_'+s,'head',C.st(s+'-eye')); kosc('skret_'+s,'lowerarm_'+s,(lok[s]+nad[s])/2); kosc('bark0_'+s,'clavicle_'+s,bar[s])
def poszerz(w):
    return np.concatenate([w,np.zeros((len(w),len(C.KO)-w.shape[1]),np.float32)],1) if w.shape[1]<len(C.KO) else w
def skrety(m):                                          # rozlozenie skretu przedramienia i ramienia
    w=m['w']=poszerz(m['w']).copy(); v=m['v']
    for s in 'lr':
        ax=nad[s]-lok[s]; t=(v-lok[s])@ax/(ax@ax); k=gl(.05,.95,t); a=w[:,KI['lowerarm_'+s]].copy(); w[:,KI['skret_'+s]]+=a*k; w[:,KI['lowerarm_'+s]]=a*(1-k)
        ax=lok[s]-bar[s]; t=(v-bar[s])@ax/(ax@ax); k=gl(.75,.02,t); a=w[:,KI['upperarm_'+s]].copy(); w[:,KI['bark0_'+s]]+=a*k; w[:,KI['upperarm_'+s]]=a*(1-k)
    return m
SI=[]                                                   # [nazwa, material, siatka, w glowie?, opcje]
def dodaj(n,mt,m,glowa=0,sub=0,**o):
    for _ in range(sub): m=podziel(m)
    skrety(m); SI.append((n,mt,m,glowa,o)); return m
# ---- ubrania
ubr=[]; ukryte=set(); czesci=[]
for kat,cz in D['ubrania']:
    m=C.ubierz('clothes/'+kat); sk=skladowe(m); sr=[np.concatenate([m['v'][m['f'][k]] for k in q])[:,2].mean() for q in sk]; but=kat.startswith('shoes')
    for nazwa,ktore in cz.items():
        fi=[k for i in (range(len(sk)) if ktore=='*' else ktore) if i<len(sk) for k in sk[i]]; x=wybierz(m,fi); x['ob']=[]; x.pop('ob')
        if nazwa=='gora' and D.get('luz'):
            N=normalne(x['v'],x['f']); x['v']=x['v']+N*D['luz']*gl(C.G['neck_01'][2]-.02,C.G['neck_01'][2]-.12,x['v'][:,2])[:,None]
        if but: x=wybierz(x,[k for k,q in enumerate(x['f']) if x['v'][q][:,2].max()<D.get('but_z',.105)*H])
        if kat=='female_elegantsuit01' and nazwa=='dol':   # spodnica: plynny podzial miedzy uda
            zb=G['thigh_l'][2]; vz=x['v']; s_=np.clip(vz[:,0]/(.115*H),-1,1)*.5+.5; s_=s_*s_*(3-2*s_); ud=gl(zb+.06*H,zb-.16*H,vz[:,2])*.94; g_=np.zeros_like(x['w']); g_[:,KI['pelvis']]=1-ud; g_[:,KI['thigh_l']]=ud*s_; g_[:,KI['thigh_r']]=ud*(1-s_); k_=gl(zb+.12*H,zb+.04*H,vz[:,2])[:,None]; x['w']=(x['w']*(1-k_)+g_*k_).astype(np.float32)
        ubr.append((kat,nazwa,x)); 
    if but: m['dv']={v for v in m['dv'] if v<C.NV and P[v,2]<.060*H}
    if len({n for n in cz})>=1 and not D.get('nie_kryj'): ukryte|=m['dv'] if len(cz)>1 or ktore=='*' else {v for v in m['dv'] if v<C.NV and ((P[v,2]>G['spine_01'][2]+.03)==(next(iter(cz))!='dol'))}
if D.get('fartuch'):                                    # spodnie nie moga wystawac spod koszulki
    pass
# ---- cialo
body=[i for i,g in enumerate(C.FG) if g=='body']; cb=dict(v=P,f=C.F,uv=[[tuple(C.VT[t]) for t in q] for q in C.FT],w=W,mo={k:bb(m) for k,m in C.MOR.items()},v0=C.V0.copy())
glW=C.wk(W,'head')+.0; szW=C.wk(W,'neck'); dlW=C.wk(W,*DL); vis=[i for i in body if not all(v in ukryte for v in C.F[i])]
tt=np.full(C.NV,-9.)
for s in 'lr':
    ax=nad[s]-lok[s]; t=(P-lok[s])@ax/(ax@ax); ok=(np.sign(P[:,0])==(1 if s=='l' else -1))&(C.wk(W,'lowerarm_'+s,'hand_'+s,'index','middle','ring','pinky','thumb')>.5); tt=np.where(ok,t,tt)
REK=D.get('rekawiczki'); reka_f=[i for i in body if min(tt[v] for v in C.F[i])>.80] if REK else []
if REK: rz=[i for i in vis if min(tt[v] for v in C.F[i])>.85]; rzs=set(rz); vis=[i for i in vis if i not in rzs]
# ---- symulacja tkanin (kolejnosc: spodnie, gora, kurtka)
def pin_ubr(n,kat,v):
    zn=G['neck_01'][2]; zb=G['spine_01'][2]
    if n=='dol':
        no=0 if kat=='female_elegantsuit01' else gl(v[:,2].min()+.022,v[:,2].min()+.006,v[:,2])*.95      # nogawka opiera sie na bucie
        return np.maximum(no,(gl(zn-.20*H,zn-.10*H,v[:,2]) if D['plec']==0 else np.maximum(gl(zb-.02*H,zb+.05*H,v[:,2]),gl(.075*H,.045*H,np.abs(v[:,0]))*gl(G['thigh_l'][2]-.17*H,G['thigh_l'][2]-.11*H,v[:,2]))) if kat=='male_worksuit01' else gl(v[:,2].max()-.045,v[:,2].max()-.012,v[:,2]))
    r=np.hypot(v[:,0],v[:,1]-G['neck_01'][1]); p=gl(.115*H,.080*H,r)*gl(zn-.13*H,zn-.07*H,v[:,2])
    if kat not in('male_casualsuit03','female_elegantsuit01') and n=='gora':   # rabek koszulki trzyma sie bioder, nadmiar uklada sie w faldy w talii
        zl=v[np.abs(v[:,0])<.05,2].min(); p=np.maximum(p,gl(zl+.030,zl+.008,v[:,2])*(np.abs(v[:,0])<.13*H)*.9)
    if kat in('male_casualsuit03','female_elegantsuit01'): p=np.maximum(p,gl(.055,.026,np.abs(v[:,0]))*(v[:,1]<G['spine_02'][1]-.02)*.97)   # zapieta plisa guzikow
    return p
kolej={'dol':0,'gora':1,'kurtka':2} if not any(u[0]=='male_worksuit01' for u in ubr) else {'gora':0,'dol':1}; CB=wybierz(cb,body); CB=dict(v=CB['v'],f=CB['f']); KOL=[CB]; ubr2=[]; BC_=bvh(CB)
for kat,n,m in ubr:
    KUR=any(u[1]=='kurtka' for u in ubr)
    if not kat.startswith('shoes'): m=podziel(podziel(m if KUR and n!='dol' else oczysc(m,BC_,(lambda c:abs(c[0])>.24*H) if kat in('male_casualsuit03','female_elegantsuit01') and n=='gora' else None)))
    ubr2.append((kat,n,m))
ubr=ubr2
if not D.get('bez_sym'):
    for kat,n,m in sorted([u for u in ubr if not u[0].startswith('shoes')],key=lambda u:kolej[u[1]]):
        if n!='dol' and any(u[1]=='kurtka' for u in ubr): KOL.append(dict(v=m['v'],f=m['f'])); continue
        if n=='gora' and D['plec']==0:
            zp_=G['neck_01'][2]-.05*H; ra=1-C.wk(m['w'],'upperarm','lowerarm','hand'); m['v']=zwis(m['v'],G['spine_02'][1],G['pelvis'][2]-.10*H,zp_,gl(.35,.85,ra)*gl(zp_,zp_-.05*H,m['v'][:,2]))
        v=m['v']; nad_={'dol':(1.014,1.014,1.085),'gora':(1.055,1.055,1.115),'kurtka':(1.02,1.02,1.03)}[n]; nad_=D.get('nadmiar',{}).get(n,nad_)
        if kat=='female_elegantsuit01' and n=='dol': nad_=(1.0,1.0,1.02)
        m['v']=symuluj(m,KOL,pin_ubr(n,kat,v),nadmiar(m,nad_),klatek=30,masa={'dol':.45,'gora':.18,'kurtka':.5}[n],rozc={'dol':30,'gora':14,'kurtka':30}[n],zgin={'dol':.9,'gora':.08,'kurtka':1.5}[n]); gladki_brzeg(m,14); wygladz(m,1,.35,True); KOL.append(dict(v=m['v'],f=m['f']))
SPD=any(k=='female_elegantsuit01' and 'dol' in c for k,c in D['ubrania'])
if SPD: hz=min(m['v'][:,2].min() for k,n,m in ubr if n=='dol'); vis=[i for i in vis if not(hz+.035<P[C.F[i]][:,2].mean()<G['spine_01'][2] and C.wk(W,'thigh','pelvis','calf')[C.F[i]].mean()>.5)]
gf=[i for i in vis if P[C.F[i]][:,2].mean()>G['neck_01'][2]+.012*H and C.wk(W,'head','neck')[C.F[i]].mean()>.45]; gs=set(gf)
glowa=wybierz(cb,gf); reszta=wybierz(cb,[i for i in vis if i not in gs]); reszta['mo']={}
torso=bvh(*[u[2] for u in ubr],reszta,glowa)
# ---- AO w pozie spoczynkowej
KAPT=[]
def ao(m,n=28,zas=.30,osl=()):
    B=[torso]+list(osl); N=normalne(m['v'],m['f']); r=np.random.default_rng(3); o=np.ones(len(m['v']))
    ds=r.normal(size=(n,3)); ds/=np.linalg.norm(ds,axis=1,keepdims=True)
    for i,(p,q) in enumerate(zip(m['v'],N)):
        z=0; p0=Vector(p+q*.006)
        for d in ds:
            e=d+q; 
            if e@e<1e-4: continue
            for b in B:
                h=b.ray_cast(p0,Vector(e),zas)
                if h[0]: z+=1-h[3]/zas*.6; break
        o[i]=1-z/n
    m['ao']=np.clip(o,.12,1).astype(np.float32); return m
# ---- fartuch
def panel(fn,nu,nv):                                     # fn(i,j)->p ; uv 0..1
    v=[fn(i,j) for i in range(nv+1) for j in range(nu+1)]; f=[[i*(nu+1)+j,(i+1)*(nu+1)+j,(i+1)*(nu+1)+j+1,i*(nu+1)+j+1] for i in range(nv) for j in range(nu)]; u=lambda i:((i%(nu+1))/nu,1-(i//(nu+1))/nv); return dict(v=np.array(v),f=f,uv=[[u(i) for i in q] for q in f],mo={})
def wagi_od(v,zrod):                                     # wagi z najblizszego wierzcholka ubran
    kd=KDTree(sum(len(z['v']) for z in zrod)); ww=np.concatenate([poszerz(z['w']) for z in zrod]); k=0
    for z in zrod:
        for p in z['v']: kd.insert(Vector(p),k); k+=1
    kd.balance(); o=np.zeros((len(v),ww.shape[1]),np.float32)
    for i,p in enumerate(v):
        for _,j,d in kd.find_n(Vector(p),4): o[i]+=ww[j]/(d+.004)
    return o/o.sum(1,keepdims=True)
def wstega(pts,szer,nor,grub=.0016):                     # tasma wzdluz krzywej, 4 wierzcholki w przekroju
    pts=np.array(pts,float); n=len(pts); t=np.gradient(pts,axis=0); t/=np.linalg.norm(t,axis=1,keepdims=True)+1e-9; nor=np.broadcast_to(np.array(nor,float),pts.shape); b=np.cross(t,nor); b/=np.linalg.norm(b,axis=1,keepdims=True)+1e-9; no=np.cross(b,t); szer=np.broadcast_to(np.array(szer,float),(n,)); v=[];f=[];uv=[]; l=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=1))])
    pr=[(-1,-1),(-.55,-1.0),(0,-1),(.55,-1),(1,-1),(1,1),(.55,1),(0,1),(-.55,1),(-1,1)]; m=len(pr)
    for i in range(n):
        for a,c in pr: v.append(pts[i]+b[i]*a*szer[i]/2+no[i]*c*grub/2)
    for i in range(n-1):
        for j in range(m): a,b_=i*m+j,i*m+(j+1)%m; f.append([a,b_,b_+m,a+m]); uv.append([(pr[j][0]*.5+.5,l[i]*8),(pr[(j+1)%m][0]*.5+.5,l[i]*8),(pr[(j+1)%m][0]*.5+.5,l[i+1]*8),(pr[j][0]*.5+.5,l[i+1]*8)])
    f+=[list(range(m)),[n*m-1-j for j in range(m)]]; uv+=[[(0,0)]*m]*2; return dict(v=np.array(v),f=f,uv=uv,mo={})
def gladka(pts,n):
    pts=np.array(pts,float); q=np.concatenate([[2*pts[0]-pts[1]],pts,[2*pts[-1]-pts[-2]]]); o=[]; m=len(pts)-1
    for k in range(n):
        x=k/(n-1)*m; i=min(int(x),m-1); t=x-i; a,b,c,d=q[i:i+4]; o.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    return np.array(o)
def rzutuj(pts,off,B,wyg=3):
    for _ in range(wyg):
        for i,p in enumerate(pts):
            c,n,_,d=B.find_nearest(Vector(p)); n=np.array(n); c=np.array(c); s=(p-c)@n
            if abs(s)<.05: pts[i]=c+n*off
        pts[1:-1]=pts[1:-1]*.5+(pts[:-2]+pts[2:])*.25
    return pts
def zlacz_l(l):
    o=dict(v=np.concatenate([m['v'] for m in l]),f=[],uv=[],mo={}); n=0
    for m in l: o['f']+=[[i+n for i in q] for q in m['f']]; o['uv']+=m['uv']; n+=len(m['v'])
    return o
if D.get('fartuch'):
    tw=[]
    for _,n,m in ubr:
        if n in('gora','dol'): r_=C.wk(m['w'],'upperarm','lowerarm','hand'); tw.append(wybierz(m,[k for k,f in enumerate(m['f']) if r_[f].mean()<.35]))
    TB=bvh(*tw); yc=G['spine_02'][1]; zt,zd=G['neck_01'][2]-.135*H,G['calf_l'][2]+.02*H; zp=G['spine_01'][2]+.045*H; NZ=108; NA=181; Zs=np.linspace(zt,zd,NZ+1); an=np.radians(np.linspace(-178,178,NA)); R=np.zeros((NZ+1,NA))
    for i,z in enumerate(Zs):
        for j,a in enumerate(an):
            d=Vector((math.sin(a),-math.cos(a),0)); o=Vector((0,yc,z)); r=0; q=o.copy(); l=0
            for _ in range(8):
                h=TB.ray_cast(q,d,.34-l)
                if not h[0]: break
                l+=h[3]+.0005; r=l; q=o+d*l
            R[i,j]=r
    R=np.maximum(R,.055)
    def otoczka(r):                                      # material napiety miedzy wypuklosciami
        p=np.stack([np.sin(an)*r,-np.cos(an)*r],1); q=r.copy()
        for k in range(NA):
            for s in(3,7,13,22,34):
                a,b=p[max(0,k-s)],p[min(NA-1,k+s)]; e=np.array([math.sin(an[k]),-math.cos(an[k])]); d=b-a; de=e[0]*d[1]-e[1]*d[0]
                if abs(de)>1e-6: x=(a[0]*d[1]-a[1]*d[0])/de; q[k]=max(q[k],min(x,q[k]+.06)) if x>0 else q[k]
        return q
    R=np.stack([otoczka(r) for r in R]); dz=Zs[0]-Zs[1]; RR=R.copy()
    for i in range(1,NZ+1): zan=.62 if Zs[i]>zp else (.06 if Zs[i]<zp-.05 else .30); RR[i]=np.maximum(R[i],RR[i-1]-zan*dz)
    for _ in range(5): RR=np.maximum((np.pad(RR,((1,1),(0,0)),'edge')[:-2]+np.pad(RR,((1,1),(0,0)),'edge')[2:]+np.pad(RR,((0,0),(1,1)),'edge')[:,:-2]+np.pad(RR,((0,0),(1,1)),'edge')[:,2:]+2*RR)/6,R)
    NU=112
    def polszer(z): # pol szerokosci po luku: gora, pacha, talia, dol
        return float(np.interp(z,[zd,zp-.12*H,zp-.02*H,zp+.06*H,zt-.10*H,zt-.03*H,zt],np.array([.33,.315,.30,.235,.150,.118,.112])*H))
    ph=rng.uniform(0,6.28,6)
    def pf(i,j):
        z=Zs[i]; r=RR[i]; p=np.stack([np.sin(an)*r,-np.cos(an)*r],1); l=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]); l-=l[NA//2]; u=(j/NU*2-1); s=u*polszer(z); a=np.interp(s,l,an); rr=np.interp(a,an,r)
        dol=gl(zp-.02,zd,z); rr+=.0065+dol*.012+(.007*dol)*(math.sin(a*6+ph[0]+z*3)+.6*math.sin(a*11+ph[1]-z*4))+.0016*math.sin(a*9+z*40+ph[2])*gl(zp+.14,zp,z)+.0025*math.sin((z-zp)*95+a*3+ph[3])*math.exp(-((z-zp-.03)/.05)**2)
        return np.array([math.sin(a)*rr,yc-math.cos(a)*rr,z])
    F_=panel(pf,NU,NZ)
    def wagi_f(v):
        w=wagi_od(v,tw); zb=G['thigh_l'][2]; x=np.clip(v[:,0]/(.085*H),-1,1)*.5+.5; x=x*x*(3-2*x); k=gl(zb+.09*H,zb-.03*H,v[:,2]); ud=gl(zb+.05*H,zb-.085*H,v[:,2])*.97; g=np.zeros_like(w); g[:,KI['pelvis']]=1-ud; g[:,KI['thigh_l']]=ud*x; g[:,KI['thigh_r']]=ud*(1-x); return (w*(1-k[:,None])+g*k[:,None]).astype(np.float32)
    u_=np.tile(np.linspace(-1,1,NU+1),NZ+1); w_=np.repeat(np.arange(NZ+1),NU+1); iz_=int(np.argmin(np.abs(Zs-zp))); pin=np.maximum(np.maximum(gl(.55,.93,np.abs(u_)),.45)*np.exp(-(w_/2.6)**2),gl(.93,.985,np.abs(u_))*np.exp(-((w_-iz_)/2.2)**2)); pin=np.maximum(pin,(w_<=1)*.0)
    if not D.get('bez_sym'):
        F_['v']=symuluj(F_,KOL,pin,F_['v']*np.stack([1+.030*gl(zp+.02,zp-.10,F_['v'][:,2])]*2+[np.full(len(F_['v']),1.010)],1),klatek=42,masa=.42,rozc=35,zgin=1.6,grub=.003,tarcie=6); gladki_brzeg(F_,3); wygladz(F_,1,.4,True)
    if not D.get('bez_sym'):                            # ubranie pod fartuchem lekko cofniete, zeby nie przebijalo w ruchu
        FB=bvh(F_)
        for _,n_,m_ in ubr:
            if n_ not in('gora','dol'): continue
            N_=normalne(m_['v'],m_['f']); c_=np.zeros(len(m_['v']),np.float32)
            for i,(p,q) in enumerate(zip(m_['v'],N_)):
                h=FB.ray_cast(Vector(p-q*.004),Vector(q),.075)
                if h[0]: c_[i]=1
            mt_=dict(v=m_['v'],f=m_['f'],c=np.repeat(c_[:,None],3,1)); wygladz(mt_,5,.6,True,'c'); m_['v']=m_['v']-N_*(gl(.35,1.,mt_['c'][:,0])*np.where(m_['v'][:,2]<zp,.0095,.004))[:,None]
    F_['w']=wagi_f(F_['v']); wygladz(F_,14,.5,True,'w'); KAPT.append(bvh(F_)); F_['w']/=F_['w'].sum(1,keepdims=True)
    # kieszenie: dwie laty odsuniete
    def lata(u0,u1,v0,v1,nu=14,nv=12):
        def q(i,j):
            y=(v0+(v1-v0)*i/nv)*NZ; x=(u0+(u1-u0)*j/nu)*NU; a,b=int(min(y,NZ-1)),int(min(x,NU-1)); fy,fx=y-a,x-b; V=F_['v'].reshape(NZ+1,NU+1,3); p=(V[a,b]*(1-fx)+V[a,b+1]*fx)*(1-fy)+(V[a+1,b]*(1-fx)+V[a+1,b+1]*fx)*fy; n=np.cross(V[a,b+1]-V[a,b],V[a+1,b]-V[a,b]); n/=np.linalg.norm(n); n=-n if n@(p-np.array([0,yc,p[2]]))<0 else n
            e=min(1,min(i if 0 else 9,nv-i,j,nu-j)/1.0); return p+n*(.0006+.0035*e+(.004*math.sin(j/nu*3.14) if i==0 else 0))
        m=panel(q,nu,nv); m['uv']=[[(x*.5+.25,y*.4+.02) for x,y in k] for k in m['uv']]; m['w']=wagi_f(m['v']); return m
    # tasmy
    TT=bvh(*tw,reszta,glowa); nz=G['neck_01'][2]; V=F_['v'].reshape(NZ+1,NU+1,3); TA=[]
    ca,cb_=V[1,1],V[1,NU-1]; bark=lambda s:np.array([s*.072*H,G['neck_01'][1]-.012,nz+.012*H])
    if ca[0]>0: ca,cb_=cb_,ca
    pk=gladka([ca+np.array([.004,-.002,-.02]),ca+np.array([.004,.012,.035]),bark(-1),np.array([-.058*H,G['neck_01'][1]+.040,nz+.034*H]),np.array([0,G['neck_01'][1]+.085,nz+.030*H]),np.array([.058*H,G['neck_01'][1]+.040,nz+.034*H]),bark(1),cb_+np.array([-.004,.012,.035]),cb_+np.array([-.004,-.002,-.02])],90); kon=(pk[:4].copy(),pk[-4:].copy()); pk=rzutuj(pk,.0052,TT,4)
    for _ in range(14): pk[1:-1]=pk[1:-1]*.5+(pk[:-2]+pk[2:])*.25
    for _ in range(3):
        for i,p in enumerate(pk):
            c,n,_,d=TT.find_nearest(Vector(p)); sg=(p-np.array(c))@np.array(n)
            if sg<.0042: pk[i]=p+np.array(n)*(.0042-sg)
        pk[1:-1]=pk[1:-1]*.5+(pk[:-2]+pk[2:])*.25
    pk[:4]=kon[0]*.5+pk[:4]*.5; pk[-4:]=kon[1]*.5+pk[-4:]*.5
    nk=np.array([np.array(TT.find_nearest(Vector(p))[1]) for p in pk])
    for _ in range(16): nk[1:-1]=nk[1:-1]*.5+(nk[:-2]+nk[2:])*.25
    TA.append(wstega(pk,.027*H,nk))
    iz=int(np.argmin(np.abs(Zs-zp))); tyl=np.array([0,yc+np.interp(math.pi*.985,an,RR[iz])+.010,zp-.004])
    for j,s in((0,-1),(NU,1)):
        p0=V[iz,j]; s=1 if p0[0]>0 else -1; a0=math.atan2(p0[0],-(p0[1]-yc)); aa=np.linspace(a0,s*math.pi*.995,26); pp=[]
        for k,a in enumerate(aa): r=np.interp(abs(a),an,np.maximum(R[iz],R[iz-1]))+.0065+.003*(k/25); pp.append([math.sin(a)*r,yc-math.cos(a)*r,zp-.004*k/25+.004*math.sin(k*.4)])
        pp=np.array(pp); pp[0]=p0+(pp[1]-p0)*-.05; n_=np.stack([pp[:,0],pp[:,1]-yc,pp[:,2]*0],1); TA.append(wstega(pp,np.linspace(.030,.020,26)*H,n_))
    t0=tyl+np.array([0,.004,0])
    for s,dl_,k in((1,.085,0),(-1,.078,1)):                 # petle kokardy
        q=gladka([t0,t0+np.array([s*.030,.012,.022]),t0+np.array([s*dl_*.80,.022,.018-.006*k]),t0+np.array([s*dl_,.020,-.012]),t0+np.array([s*dl_*.62,.010,-.024]),t0+np.array([s*.024,.006,-.010]),t0],34); TA.append(wstega(q,.021*H,np.array([0,.55,.83])))
    for s,l in((1,.29),(-1,.35)):                          # konce wiszace
        q=gladka([t0,t0+np.array([s*.014,.012,-.012]),t0+np.array([s*.030,.020,-.10*l/.3]),t0+np.array([s*.034+.006,.024,-.62*l]),t0+np.array([s*.044,.020,-l])],26); TA.append(wstega(q,.020*H,np.array([s*.5,1,0])))
    th=np.linspace(0,6.283,17); TA.append(wstega(np.stack([np.cos(th)*.010+t0[0],t0[1]+.006+.0*th,np.sin(th)*.011+t0[2]],1),.020*H,np.stack([np.cos(th),0*th,np.sin(th)],1),.003))
    def zlacz(l):
        o=dict(v=np.concatenate([m['v'] for m in l]),f=[],uv=[],mo={}); n=0
        for m in l: o['f']+=[[i+n for i in q] for q in m['f']]; o['uv']+=m['uv']; n+=len(m['v'])
        if all('w' in m for m in l): o['w']=np.concatenate([m['w'] for m in l])
        return o
    TAs=zlacz(TA); TAs['w']=wagi_od(TAs['v'],tw+[glowa]); wis=TAs['v'][:,2]<zp+.04; miedn=np.zeros_like(TAs['w']); miedn[:,KI['pelvis']]=.45; miedn[:,KI['spine_01']]=.55; TAs['buj']=(gl(zp-.01,zp-.30,TAs['v'][:,2])*(TAs['v'][:,1]>tyl[1]-.012)).astype(np.float32); TAs['w']=np.where((TAs['v'][:,1]>tyl[1]-.012)[:,None]&wis[:,None],miedn,TAs['w'])
    ao(TAs,18); TAs['ao']=.45+.55*TAs['ao']; dodaj('tasmy','tasma',TAs); 
    f2=dict(F_); f2['uv']=F_['uv']; f2=ao(f2,14,osl=()); f2['buj']=(gl(zp-.04,zd,F_['v'][:,2])*.85).astype(np.float32); f2['ao']=.35+.65*f2['ao']; fo=brzeg_wew(f2,.012,.0016); dodaj('fartuch','fartuch',fo); L_=zlacz([lata(.115,.335,.545,.80),lata(.665,.885,.545,.80)]); dodaj('kieszenie','fartuch',ao(L_,14))
# ---- rekawiczki
if REK:
    m=wybierz(cb,reka_f); m['mo']={}; m['t']=wybierz(dict(v=P,f=C.F,uv=None,mo={},t=tt.astype(np.float32)),reka_f)['t']; m['w']=poszerz(m['w']); wygladz(m,3,.45); import dlonie as DL_; m=DL_.rekawice(m,C,G,nad,lok,2 if ID=='groomer' else 1); m=ao(m,20); m['ao']=(np.maximum(m['ao'],.35)*(1-np.clip(m.pop('zm'),0,.4))).astype(np.float32); dodaj('rekawice','rekawica',m)
# ---- siatki ciala i ubran
for kat,n,m in ubr:
    ao(m,18,osl=KAPT); m=podziel(m) if kat.startswith('shoes') else m if (n!='dol' and any(u[1]=='kurtka' for u in ubr)) or (n=='gora' and kat in('male_casualsuit03','female_elegantsuit01')) else brzeg_wew(m)
    if 0 and n=='gora' and not kat.startswith('shoes'):         # drobne faldy geometrii
        N=normalne(m['v'],m['f']); v=m['v']; r=np.random.default_rng(8); kk=r.normal(size=(9,3))*np.array([26,26,13]); q=np.sin(v@kk.T+r.uniform(0,6.28,9)).mean(1); m['v']=v+N*(q*.0052*gl(G['neck_01'][2]-.02,G['neck_01'][2]-.12,v[:,2]))[:,None]
    dodaj(n+'_'+kat,'buty' if kat.startswith('shoes') else 'ubr_'+n,m)
RB=None
import pickle
WL=dict(id=ID,D={k:v for k,v in D.items() if k not in('twarz',)},H=H,P=P.copy(),V0=C.V0.copy(),NV=C.NV,gf=sorted(gs),F=[list(q) for q in C.F],hw=C.wk(C.W,'head').astype(np.float32),st={k:np.array(C.st(k)) for k in('l-eye','r-eye','neck')},G={k:np.array(v) for k,v in G.items()},glowa=dict(v=glowa['v'].copy(),f=[list(q) for q in glowa['f']],uv=glowa['uv']),cial=[(np.array(u[2]['v']),[list(q) for q in u[2]['f']]) for u in ubr]+[(reszta['v'].copy(),[list(q) for q in reszta['f']])])
FR=fryzura(C,glowa,D,rng,bvh(*[u[2] for u in ubr],reszta)); skp=np.zeros(C.NV,np.float32); skp[sorted({i for k in gf for i in C.F[k]})]=FR['skalp']
cz=wybierz(cb,vis); kb_=KDTree(0) if 0 else None; cz['skalp']=skp[sorted({i for k in vis for i in C.F[k]})]; ao(cz,26,osl=KAPT)
if any(u[0]=='female_elegantsuit01' for u in ubr):       # skora w szczelinie pod kolnierzem: cien zamiast jasnej plamy
    q_=cz['v']; z_=gl(G['neck_01'][1]+.002,G['neck_01'][1]+.014,q_[:,1])*gl(G['neck_01'][2]+.036,G['neck_01'][2]+.020,q_[:,2]); cz['ao']=(cz['ao']*(1-.94*z_)).astype(np.float32); cz['v']=q_-np.array([0,.013,0])*z_[:,None]
if 1: wg=[k in gs for k in vis]; cz=podziel(cz); cz['nz']=normalne(cz['v'],cz['f']); ig=[k for k,r in enumerate(cz['rodz']) if wg[r]]; ir=[k for k,r in enumerate(cz['rodz']) if not wg[r]]; oc=C.ubierz('eyes/low-poly'); RB=rzesy_brwi(C,D,glowa,oc,rng); vb_=[x_ for n_,m_,x_ in RB if n_=='brwi'][0]['v'][::3]; kb_=KDTree(len(vb_)); [kb_.insert(Vector(p),i) for i,p in enumerate(vb_)]; kb_.balance(); db_=np.array([kb_.find(Vector(p))[2] for p in cz['v']]); cz['skalp']=np.maximum(cz['skalp'],.26*gl(.0026,.0002,db_)).astype(np.float32); import dlonie as DL2; sk_=wybierz(dict(v=P,f=C.F,uv=None,mo={},w=W,t=tt.astype(np.float32)),vis); PU=DL2.wlosy_rak(C,D,sk_,tt,G,nad,lok,np.random.default_rng(77),__import__('wloski').wstazki); g2=wybierz(cz,ig); r2=wybierz(cz,ir); r2['mo']={}; be_={}
for k,q in enumerate(r2['f']):                          # dno szyi, widoczne tylko z 1. osoby (glowa ukryta)
    for i,(a,b) in enumerate(zip(q,q[1:]+q[:1])): be_.setdefault((min(a,b),max(a,b)),[]).append((k,i,a,b))
sz_=[x[0] for x in be_.values() if len(x)==1 and all(r2['v'][j][2]>G['neck_01'][2]-.05 and math.hypot(r2['v'][j][0],r2['v'][j][1]-G['neck_01'][1])<.10*H for j in x[0][2:])]
if sz_:
    iv_=sorted({j for x in sz_ for j in x[2:]}); n0_=len(r2['v']); c_=r2['v'][iv_].mean(0)-np.array([0,0,.012]); uc_=r2['uv'][sz_[0][0]][sz_[0][1]]
    for k in list(r2):
        if isinstance(r2[k],np.ndarray) and len(r2[k])==n0_: r2[k]=np.concatenate([r2[k],r2[k][iv_].mean(0,keepdims=True).astype(r2[k].dtype)])
    r2['v'][-1]=c_; r2['nz'][-1]=(0,0,1)
    if 'ao' in r2: r2['ao'][-1]=.30
    for k,i,a,b in sz_: r2['f'].append([b,a,n0_]); r2['uv'].append([uc_]*3)
    print('SZYJA',len(sz_))
PU is None or dodaj('puch','puch',PU); dodaj('glowa','skora',g2,1); dodaj('cialo','skora',r2)
oc=C.ubierz('eyes/low-poly'); oc['w']=np.zeros((len(oc['v']),len(C.KO)),np.float32); oc['w'][oc['v'][:,0]>0,KI['oko_l']]=1; oc['w'][oc['v'][:,0]<=0,KI['oko_r']]=1; dodaj('oczy','oko',podziel(podziel(oc)),1)
[dodaj(n_,m_,x_,1) for n_,m_,x_ in RB]; zb=C.ubierz('teeth/teeth_base',True); zb['v']=zb['v']+np.array([0,.0050,.0]); zc_=zb['v'].mean(0); zb['v']=zc_+(zb['v']-zc_)*np.array([.93,.96,.94]); zb['mo']={'usta':zb['mo']['usta']}; zb['ao']=(.10+.75*gl(.024,.010,np.abs(zb['v'][:,0]))*gl(.030,.012,zb['v'][:,1]-zb['v'][:,1].min())).astype(np.float32); dodaj('zeby','zeby',zb,1)
if D.get('okulary'):
    ey=C.st('l-eye'); V=[]
    BG=bvh(glowa); fy=min(glowa['v'][np.abs(glowa['v'][:,2]-ey[2])<.012][:,1].min(),ey[1]-.02); L=[]
    def rura(pts,r):
        pts=np.array(pts); t=np.gradient(pts,axis=0); t/=np.linalg.norm(t,axis=1,keepdims=True); a=np.cross(t,[.3,.2,.93]); a/=np.linalg.norm(a,axis=1,keepdims=True); b=np.cross(t,a); q=8; v=[p+(a[i]*math.cos(k*6.283/q)+b[i]*math.sin(k*6.283/q))*r for i,p in enumerate(pts) for k in range(q)]; f=[[i*q+k,i*q+(k+1)%q,(i+1)*q+(k+1)%q,(i+1)*q+k] for i in range(len(pts)-1) for k in range(q)]; L.append((np.array(v),f))
    # model: (pol szer., pol wys., wykladnik superelipsy, gorna szerzej, promien oprawki, promien zausznika, mostek z)
    sw,sh_,ex,gor,rg,rz,mz={'zlote':(.0232,.0180,2.15,.02,.00062,.00060,.0045),'proste':(.0258,.0148,3.6,.05,.00075,.00070,.0065),'rogowe':(.0262,.0212,2.5,.09,.00135,.00115,.0070)}[D.get('okulary_m','proste')]
    def obr(s,th,r=1.):
        cc,ss=np.cos(th),np.sin(th); x=np.sign(cc)*np.abs(cc)**(2/ex)*sw*r*(1+gor*ss); z=np.sign(ss)*np.abs(ss)**(2/ex)*sh_*r; return np.stack([c[0]+x,c[1]+.0045*x*s/sw+.0012*(1-r*r)*-1,c[2]+z],-1)
    th=np.linspace(0,2*math.pi,49); dal=0.
    for s in(1,-1):
        c=np.array([s*max(abs(ey[0])*1.05,sw+.0085),fy,ey[2]-.0035])
        for p_ in obr(s,th):
            h_=BG.ray_cast(Vector((p_[0],p_[1]-.2,p_[2])),Vector((0,1,0)),.4)
            if h_[0]: dal=max(dal,p_[1]-(h_[0][1]-.0022-rg))
    dal=min(dal,.012); SZ=[]
    for s in(1,-1):
        c=np.array([s*max(abs(ey[0])*1.05,sw+.0085),fy-dal,ey[2]-.0035]); rura(obr(s,th),rg); k=obr(s,np.array([.42 if s>0 else math.pi-.42]))[0]; rr=np.linspace(0,1,7)[1:]; th2=th[:-1]; m_=len(th2)
        vv=np.concatenate([obr(s,np.array([0.]),0.)]+[obr(s,th2,r) for r in rr]); ff=[[0,1+i,1+(i+1)%m_] for i in range(m_)]+[[1+(j-1)*m_+i,1+j*m_+i,1+j*m_+(i+1)%m_,1+(j-1)*m_+(i+1)%m_] for j in range(1,6) for i in range(m_)]; SZ.append((vv,ff))
        yk=ey[1]+.105; ch=.010 if ID=='a2' else 0.; ux2=max([abs(p[0]) for p in glowa['v'] if abs(p[2]-ey[2])<.012 and abs(p[1]-ey[1]-.0245)<.008 and p[0]*s>0]+[.05]); print('OKULARY',D.get('okulary_m'),round(dal,4),round(ux2,4))
        rura(gladka([k,np.array([s*max(abs(k[0])+.004,ux2*.955),k[1]+.011,k[2]+.001]),np.array([s*(ux2+.0015),ey[1]+.0245,ey[2]+.004]),np.array([s*(ux2+.0045-ch*1.6),yk-.028-ch*2,ey[2]+.004+.008*(ch==0)]),np.array([s*(ux2+.003-ch*1.6),yk-ch*3,ey[2]-.006*(ch==0)])],26),rz)
        if ID!='a2':                                  # noski
            nx=c[0]-s*(sw*.93); rura(gladka([np.array([nx,c[1]+.0006,c[2]-.001]),np.array([nx-s*.0012,c[1]+.0040,c[2]-.0035]),np.array([nx-s*.0002,c[1]+.0062,c[2]-.0070])],7),.0005)
    x0=max(abs(ey[0])*1.05,sw+.0085)-sw*.90; tb=np.linspace(-1,1,13); rura(np.stack([tb*x0,fy-dal-.0040-.0012*(1-tb**2)+.0005,ey[2]-.0035+mz+.0030*(1-tb**2)],1),max(rg,.0007))
    if D.get('okulary_m')=='proste': rura(np.stack([tb*(x0+.004),fy-dal-.0040+0*tb,ey[2]-.0035+sh_*.93+0*tb],1),.0006)
    vz=np.concatenate([a for a,_ in SZ]); fz=SZ[0][1]+[[i+len(SZ[0][0]) for i in q] for q in SZ[1][1]]; wz=np.zeros((len(vz),len(C.KO)),np.float32); wz[:,KI['head']]=1; dodaj('szkla','szklo',dict(v=vz,f=fz,uv=None,w=wz,mo={}),1); th=None; v=np.concatenate([a for a,_ in L]); f=[];n=0
    for a,b in L: f+=[[i+n for i in q] for q in b]; n+=len(a)
    w=np.zeros((len(v),len(C.KO)),np.float32); w[:,KI['head']]=1; dodaj('okulary','okulary',dict(v=v,f=f,uv=None,w=w,mo={}),1)
if D.get('nakrycie'):
    import nakrycia as NK
    oko_=(C.st('l-eye')+C.st('r-eye'))/2; g_=glowa['v'][glowa['v'][:,2]>oko_[2]-.02]; g_=g_[(np.abs(g_[:,0])<.080*H/1.7)|(g_[:,2]>oko_[2]+.03)]; GB_=bvh(glowa); pro_=lambda c,d:(lambda h:.35-h[3] if h[0] and np.linalg.norm(np.array(h[0])-c)>.03 else None)(GB_.ray_cast(Vector(c+d*.35),Vector(-d),.34)); r_=(NK.czapka if D['nakrycie']=='czapka' else NK.kask)(g_,oko_,H,pro_)
    for n_,m_ in ([('czapka',r_)] if D['nakrycie']=='czapka' else [('kask',r_[0]),('wiezba',r_[1])]):
        m_['w']=np.zeros((len(m_['v']),len(C.KO)),np.float32); m_['w'][:,KI['head']]=1; ao(m_,18); m_['ao']=(.35+.65*m_['ao']).astype(np.float32); dodaj(n_,n_,m_,1)
def tor(plasz,sr,katy,B,off,rozp=.45):                      # krzywa opasujaca ubranie w plaszczyznie (os0,os1)
    q=[]; 
    for a in katy:
        d=plasz[0]*math.cos(a)+plasz[1]*math.sin(a); o=Vector(sr); p_=o.copy(); l=0
        for _ in range(10):
            h=B.ray_cast(p_,Vector(d),rozp-l)
            if not h[0]: break
            l+=h[3]+.0006; p_=o+Vector(d)*l
        q.append(max(l,.03)+off)
    r=np.array(q); e=np.array([plasz[0]*math.cos(a)+plasz[1]*math.sin(a) for a in katy]); P_=np.array(sr)+e*r[:,None]; n=len(r); o=r.copy()
    for k in range(n):                                    # napiecie: tasma nie wchodzi w zaglebienia
        for s in(2,4,7,11):
            a,b=P_[max(0,k-s)],P_[min(n-1,k+s)]; ex=plasz[0]*math.cos(katy[k])+plasz[1]*math.sin(katy[k]); d=b-a; x0,y0=a@plasz[0]-np.array(sr)@plasz[0],a@plasz[1]-np.array(sr)@plasz[1]; dx,dy=d@plasz[0],d@plasz[1]; de=math.cos(katy[k])*dy-math.sin(katy[k])*dx
            if abs(de)>1e-6: x=(x0*dy-y0*dx)/de; o[k]=max(o[k],min(x,o[k]+.04)) if x>0 else o[k]
    for _ in range(4): o[1:-1]=np.maximum(o[1:-1]*.5+(o[:-2]+o[2:])*.25,r[1:-1])
    return np.array(sr)+e*o[:,None],e
if D.get('odblask'):
    tw=[u[2] for u in ubr if u[1] in('gora','dol')]; TB=bvh(*tw); X_,Y_,Z_=np.eye(3); yc=G['spine_02'][1]; zp=G['spine_01'][2]+.035*H; ZB=[]
    for s in(1,-1):
        x=s*.080*H; a=np.radians(np.linspace(-90-62,90+62,90)); zc=G['spine_02'][2]+.02*H; P_,e=tor((Z_,Y_),(x,yc,zc),a,TB,.0045); kk=(P_[:,2]>zp-.01); P_,e=P_[kk],e[kk]; ZB.append(wstega(P_,.044*H/1.75,e,.0018))
    a=np.radians(np.linspace(-180,180,120)); P_,e=tor((-Y_,X_),(0,yc,zp),a,TB,.0060); ZB.append(wstega(P_,.050*H/1.75,e,.0020)); zb_=zlacz_l(ZB); zb_['w']=wagi_od(zb_['v'],tw); ao(zb_,14); zb_['ao']=(.4+.6*zb_['ao']).astype(np.float32); dodaj('odblask','odblask',zb_)
if D.get('naszywka'):                                       # naszywki firmy: mala na piersi, duza na plecach
    tw=[u[2] for u in ubr if u[1]=='kurtka']; TB=bvh(*tw); ZB=[]
    for cx,cz,sx,sz,ky,uu in((.088*H,G['spine_03'][2]+.055*H,.046,.023,-1,(0,.5)),(0,G['spine_03'][2]+.030*H,.150,.075,1,(.5,1))):
        nu,nv=26,14; V_=[]
        for i in range(nv+1):
            for j in range(nu+1):
                x=cx+(j/nu-.5)*2*sx*(1 if ky<0 else -1); z_=cz+(.5-i/nv)*2*sz; h=TB.ray_cast(Vector((x,G['spine_03'][1]+ky*.45,z_)),Vector((0,-ky,0)),.6); V_.append([x,(h[0][1] if h[0] else G['spine_03'][1])+ky*.0022,z_])
        V_=np.array(V_).reshape(nv+1,nu+1,3)
        for _ in range(3): V_[1:-1,1:-1,1]=V_[1:-1,1:-1,1]*.4+(V_[:-2,1:-1,1]+V_[2:,1:-1,1]+V_[1:-1,:-2,1]+V_[1:-1,2:,1])*.15
        f=[];uv=[]
        for i in range(nv):
            for j in range(nu): f.append([i*(nu+1)+j,(i+1)*(nu+1)+j,(i+1)*(nu+1)+j+1,i*(nu+1)+j+1]); uv.append([(j/nu,uu[1]-(uu[1]-uu[0])*i/nv),(j/nu,uu[1]-(uu[1]-uu[0])*(i+1)/nv),((j+1)/nu,uu[1]-(uu[1]-uu[0])*(i+1)/nv),((j+1)/nu,uu[1]-(uu[1]-uu[0])*i/nv)])
        ZB.append(dict(v=V_.reshape(-1,3),f=f,uv=uv,mo={}))
    zb_=zlacz_l(ZB); zb_['w']=wagi_od(zb_['v'],tw); ao(zb_,14); dodaj('naszywka','naszywka',zb_)
WL['siatki']=[(n,mt,np.array(m['v'],np.float32),[list(q) for q in m['f']],m.get('uv')) for n,mt,m,gl_,o in SI]; pickle.dump(WL,open('D:/gra/groomer_prace/C/blender/pod/wl_%s.pkl'%ID,'wb'))
# ---- zapis (przod -> +X)
BIN=bytearray(); ob=lambda v:np.stack([-v[...,1],v[...,0],v[...,2]],-1)
def dop(a): a=np.ascontiguousarray(a); BIN.extend(b'\0'*(-len(BIN)%4)); o=len(BIN); BIN.extend(a.tobytes()); return [o,a.size,a.dtype.name]
kos=[dict(n=b,r=C.rod[b],p=ob(np.array(G[b])).tolist()) for b in C.KO]; J=dict(id=ID,kosci=kos,siatki=[],konce={b:ob(np.array(C.K[b])).tolist() for b in C.K},parametry={k:v for k,v in D.items() if k not in('twarz','ubrania')},oczy=[ob(C.st(s+'-eye')).tolist() for s in 'lr'],podeszwa=float(min(m['v'][:,2].min() for n,mt,m,_,_ in SI)))
uvs={}
for n,mt,m,gl_,o in SI:
    v,f,uv=m['v'],m['f'],m.get('uv'); N=m['nz'] if 'nz' in m else normalne(v,f); T=[(q[0],q[i],q[i+1]) for q in f for i in range(1,len(q)-1)]
    if uv:
        TU=[(u[0],u[i],u[i+1]) for u in uv for i in range(1,len(u)-1)]; d={}; ix=[]; wv=[]; wu=[]
        for a,b in zip(T,TU):
            for i,u in zip(a,b):
                k=(i,round(u[0],5),round(u[1],5)); 
                if k not in d: d[k]=len(wv); wv.append(i); wu.append(u)
                ix.append(d[k])
        ix=np.array(ix); wv=np.array(wv)
        if mt in('skora',) or mt.startswith('ubr') or mt=='buty': uvs.setdefault(n if mt!='skora' else 'skora',[]).append([[list(map(float,q)) for q in u] for u in uv[::1]])
    else: ix=np.array(T).ravel(); wv=np.arange(len(v)); wu=None
    w=poszerz(m['w'])[wv]; i4=np.argsort(-w,1)[:,:4]; q=np.take_along_axis(w,i4,1); q/=np.maximum(q.sum(1,keepdims=True),1e-6); q8=np.floor(q*255+.5); q8[:,0]+=255-q8.sum(1)
    e=dict(n=n,m=mt,g=gl_,p=dop(ob(v[wv]).astype(np.float32)),nr=dop((ob(N[wv])*127).round().astype(np.int8)),i=dop(ix.astype(np.uint32)),bi=dop(i4.astype(np.uint8)),bw=dop(q8.astype(np.uint8)))
    if wu is not None: e['uv']=dop(np.array(wu,np.float32))
    ka=np.zeros((len(wv),4),np.uint8); ka[:,0]=255*(np.clip(m['ao'][wv],0,1) if 'ao' in m else 1); ka[:,1]=255*np.clip(m['skalp'][wv],0,1) if 'skalp' in m else 0; ka[:,2]=255*np.clip(m['buj'][wv],0,1) if 'buj' in m else 0; ka[:,3]=255; e['k']=dop(ka)
    if m.get('mo'):
        e['mo']={}
        for k,x in m['mo'].items(): x=ob(x[wv]); s=float(max(np.abs(x).max(),1e-5)); q_=np.nonzero(np.abs(x).max(1)>s*.002)[0]; e['mo'][k]=[s,dop(q_.astype(np.uint32)),dop((x[q_]/s*32767).round().astype(np.int16))]
    J['siatki'].append(e)
J['wlosy']=[]
for s in FR['zestawy']:
    p=ob(s['p']); n_,K=p.shape[:2]; lo,hi=p.reshape(-1,3).min(0),p.reshape(-1,3).max(0); q=np.zeros((n_,K,4),np.uint16); q[...,:3]=((p-lo)/(hi-lo)*65535).round(); q[...,3]=np.clip(s['wt'],0,1)*65535
    J['wlosy'].append(dict(n=int(n_),k=int(K),lo=lo.tolist(),hi=hi.tolist(),p=dop(q),a=dop((np.clip(s['a'],0,1)*255).astype(np.uint8)),gr=s.get('gr',.0011),typ=s.get('typ','')))
J['wl_c']=ob(FR['C']).tolist(); J['bin']=len(BIN); open(OUT+'postac_%s.bin'%ID,'wb').write(BIN); json.dump(J,open(OUT+'postac_%s.json'%ID,'w')); json.dump(uvs,open('D:/gra/groomer_prace/C/blender/pod/uv_%s.json'%ID,'w')); print('ZAPIS',ID,round(len(BIN)/1e6,2),'MB',[(e['n'],e['i'][1]//3) for e in J['siatki']],[(w['n'],w['k']) for w in J['wlosy']])
