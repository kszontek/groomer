# Symulacja tkanin w pozie spoczynkowej (Blender Cloth): prawdziwe faldy w geometrii
from ludzie_baza import *
def obiekt(n,v,f):
    me=bpy.data.meshes.new(n); me.from_pydata([tuple(x) for x in v],[],[list(q) for q in f]); me.update(); o=bpy.data.objects.new(n,me); bpy.context.scene.collection.objects.link(o); return o
def nadmiar(m,sk,zas=.05):
    """ksztalt spoczynkowy powiekszony o sk, ale przy rabkach (petle brzegowe) bez nadmiaru: przesuniecie stale dla calej petli"""
    v=m['v']; be={}
    for f in m['f']:
        for a,b in zip(f,f[1:]+f[:1]): k=(min(a,b),max(a,b)); be[k]=be.get(k,0)+1
    p={}
    def zn(a):
        while p[a]!=a: p[a]=p[p[a]]; a=p[a]
        return a
    for (a,b),c in be.items():
        if c==1: p.setdefault(a,a); p.setdefault(b,b); p[zn(a)]=zn(b)
    sk=np.array(sk)-1; d=v*sk
    if not p: return v+d
    q=sorted(p); kd=KDTree(len(q)); [kd.insert(Vector(v[i]),i) for i in q]; kd.balance(); L={}
    for i in q: L.setdefault(zn(i),[]).append(i)
    sr={k:v[x].mean(0)*sk for k,x in L.items()}
    for i in range(len(v)): _,k,r=kd.find(Vector(v[i])); w=float(gl(.006,zas,r)); d[i]=d[i]*w+sr[zn(k)]*(1-w)
    return v+d
def zwis(v,ys,zd,zg,maska,nach=.22):
    """koszula zwisa z najbardziej wysunietych miejsc i napina sie miedzy nimi, zamiast oblepiac cialo"""
    NA,NZ=96,64; az=np.arctan2(v[:,0],-(v[:,1]-ys)); r=np.hypot(v[:,0],v[:,1]-ys); x=(az+np.pi)/(2*np.pi)*NA; y=np.clip((v[:,2]-zd)/(zg-zd),0,1)*(NZ-1); m=maska>.02
    R=np.zeros((NZ,NA)); w=np.zeros((NZ,NA)); np.maximum.at(R,(np.round(y[m]).astype(int),np.round(x[m]).astype(int)%NA),r[m])
    for _ in range(30):                                 # dziury w siatce
        s=[np.roll(R,1,1),np.roll(R,-1,1),np.vstack([R[1:],R[-1:]]),np.vstack([R[:1],R[:-1]])]; c=sum((q>0)*1. for q in s); R=np.where(R>0,R,sum(s)/np.maximum(c,1))
    dz=(zg-zd)/(NZ-1); Q=R.copy(); A=np.arange(NA)/NA*2*np.pi-np.pi; T=np.stack([np.sin(A),np.cos(A)],1)
    for i in range(NZ):                                 # otoczka wypukla przekroju: promien przeciecia z odcinkami
        P=T*R[i][:,None]; best=R[i].copy()
        for k in range(2,20):
            a=np.roll(P,k//2,0); b=np.roll(P,k//2-k,0); d=b-a; t=a[:,0]*d[:,1]-a[:,1]*d[:,0]; u=T[:,0]*d[:,1]-T[:,1]*d[:,0]; best=np.maximum(best,np.where(np.abs(u)>1e-6,t/np.where(np.abs(u)>1e-6,u,1),0)*(np.abs(t/np.where(np.abs(u)>1e-6,u,1))<.4))
        Q[i]=best
    for i in range(NZ-2,-1,-1): Q[i]=np.maximum(Q[i],Q[i+1]-nach*dz)
    D_=Q-R
    for _ in range(4): D_=(np.roll(D_,1,1)+np.roll(D_,-1,1)+np.vstack([D_[1:],D_[-1:]])+np.vstack([D_[:1],D_[:-1]])+2*D_)/6
    j=np.floor(x).astype(int); fx=x-j; i=np.minimum(y.astype(int),NZ-2); fy=y-i; g=lambda a,b:D_[a,b%NA]; d=(g(i,j)*(1-fx)+g(i,j+1)*fx)*(1-fy)+(g(i+1,j)*(1-fx)+g(i+1,j+1)*fx)*fy; d=np.clip(d,0,.05)*maska; o=v.copy(); o[:,0]+=np.sin(az)*d; o[:,1]-=np.cos(az)*d; print('ZWIS max %.3f'%d.max()); return o
def gladki_brzeg(m,it=8):
    n=len(m['v']); be={}
    for f in m['f']:
        for a,b in zip(f,f[1:]+f[:1]): k=(min(a,b),max(a,b)); be[k]=be.get(k,0)+1
    E=np.array([k for k,c in be.items() if c==1]); 
    if not len(E): return
    v=m['v']; c=np.maximum(np.bincount(E.ravel(),minlength=n),1)[:,None]; q=np.unique(E); v0=v.copy()
    for _ in range(it): s=np.zeros_like(v); np.add.at(s,E[:,0],v[E[:,1]]); np.add.at(s,E[:,1],v[E[:,0]]); v=v.copy(); v[q]=v[q]*.4+(s/c)[q]*.6
    d=v-v0; A=np.array(list(be)); kk=np.maximum(np.bincount(A.ravel(),minlength=n),1)[:,None]; B=np.zeros(n,bool); B[q]=True; dd=d.copy()
    for _ in range(6): s=np.zeros_like(v); np.add.at(s,A[:,0],dd[A[:,1]]); np.add.at(s,A[:,1],dd[A[:,0]]); dd=np.where(B[:,None],d,s/kk*.96)
    m['v']=v0+dd
def oczysc(m,B,tylko=None):
    """zszycie szwow (wierzcholki w tym samym miejscu) i usuniecie podwinietych do srodka rabkow"""
    v=m['v']; kd=KDTree(len(v)); [kd.insert(Vector(p),i) for i,p in enumerate(v)]; kd.balance(); r=np.arange(len(v))
    for i,p in enumerate(v): r[i]=min(j for _,j,_ in kd.find_range(Vector(p),.0006))
    m=dict(m); f=[[int(r[i]) for i in q] for q in m['f']]; ok=[]
    for k,q in enumerate(f):
        if len(set(q))<len(q): continue
        p=v[q]; n=np.cross(p[2]-p[0],p[3 if len(q)>3 else 1]-p[1 if len(q)>3 else 0]); n/=np.linalg.norm(n)+1e-12; c,nn,_,_=B.find_nearest(Vector(p.mean(0))); d=p.mean(0)-np.array(c); d=d/(np.linalg.norm(d)+1e-9)
        ok.append((k,float(n@np.array(nn))))
    zle=sum(1 for _,x in ok if x<-.1); print('OCZYSC',len(v)-len(set(r)),'zszytych,',zle,'podwinietych scian z',len(f)); m['f']=f; m.pop('dv',None); D_=dict(ok); wol=lambda k:tylko is None or tylko(v[f[k]].mean(0)); zy={k for k,x in ok if x>=-.1 or not wol(k)}; us=0
    for _ in range(4):                                   # waskie obrzeze zawiniete na grubosc materialu
        be={}
        for k in zy:
            q=f[k]
            for a,b in zip(q,q[1:]+q[:1]): be.setdefault((min(a,b),max(a,b)),[]).append(k)
        zl={x[0] for x in be.values() if len(x)==1 and D_[x[0]]<.62 and wol(x[0])}
        if not zl: break
        zy-=zl; us+=len(zl)
    print('OBRZEZE',us); return wybierz(m,sorted(zy))
def symuluj(m,kol,pin,spocz,klatek=26,masa=.25,rozc=18,zgin=.4,grub=.0025,graw=1.,tarcie=8,jak=7,samo=False,wiatr=0,start=None):
    """m: siatka; kol: lista siatek przeszkod; pin: 0..1; spocz: polozenia dajace dlugosci spoczynkowe krawedzi (nadmiar materialu)"""
    sc=bpy.context.scene; sc.frame_start=1; sc.frame_end=klatek+2; sc.gravity=(0,0,-9.81*graw); V=start if start is not None else m['v']; o=obiekt('tk',V,m['f']); g=o.vertex_groups.new(name='pin')
    for i,w in enumerate(pin):
        if w>.001: g.add([i],float(w),'REPLACE')
    o.shape_key_add(name='Basis'); k=o.shape_key_add(name='spocz'); k.data.foreach_set('co',np.asarray(spocz,np.float32).ravel()); k.value=0
    md=o.modifiers.new('c','CLOTH'); s=md.settings; s.quality=jak; s.mass=masa; s.tension_stiffness=s.compression_stiffness=rozc; s.shear_stiffness=rozc*.5; s.bending_model='ANGULAR'; s.bending_stiffness=zgin; s.tension_damping=s.compression_damping=6; s.shear_damping=6; s.bending_damping=1.; s.air_damping=2.; s.vertex_group_mass='pin'; s.pin_stiffness=1.; s.rest_shape_key=k
    c=md.collision_settings; c.use_collision=True; c.collision_quality=4; c.distance_min=grub; c.friction=tarcie; c.use_self_collision=samo; c.self_distance_min=grub; md.point_cache.frame_start=1; md.point_cache.frame_end=klatek+2
    ks=[]
    for i,q in enumerate(kol):
        b=obiekt('k%d'%i,q['v'],q['f']); b.modifiers.new('k','COLLISION'); b.collision.thickness_outer=.0015; b.collision.thickness_inner=.02; b.collision.cloth_friction=tarcie; b.collision.damping=.6; ks.append(b)
    for f in range(1,klatek+1): sc.frame_set(f)
    e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); r=np.zeros(len(V)*3,np.float32); e.vertices.foreach_get('co',r); r=r.reshape(-1,3).astype(float)
    zle=~np.isfinite(r).all(1)|(np.linalg.norm(r-V,axis=1)>.30); r[zle]=V[zle]; print('TKANINA wierzch.',len(V),'odrzuc.',int(zle.sum()),'ruch sr. %.4f max %.4f'%(np.linalg.norm(r-V,axis=1).mean(),np.linalg.norm(r-V,axis=1).max()))
    for b in ks+[o]: bpy.data.objects.remove(b,do_unlink=True)
    return r
def brzeg_wew(m,gl_=.005,gr=.0018,ktore=None):
    """podwiniecie brzegow: pasek materialu do srodka (grubosc na rabkach)"""
    N=normalne(m['v'],m['f']); be={}
    for k,f in enumerate(m['f']):
        for i,(a,b) in enumerate(zip(f,f[1:]+f[:1])): be.setdefault((min(a,b),max(a,b)),[]).append((k,i,a,b))
    B=[x[0] for x in be.values() if len(x)==1]; kr={}; sr={}
    for k,i,a,b in B:
        c=np.mean([m['v'][j] for j in m['f'][k]],0)
        for q in(a,b): sr.setdefault(q,[]).append(c)
    n=len(m['v']); iv=sorted(sr); id1={q:n+j for j,q in enumerate(iv)}; id2={q:n+len(iv)+j for j,q in enumerate(iv)}; V1=[];V2=[]
    for q in iv: d=np.mean(sr[q],0)-m['v'][q]; d-=N[q]*(d@N[q]); d/=np.linalg.norm(d)+1e-9; V1.append(m['v'][q]-N[q]*gr); V2.append(m['v'][q]-N[q]*gr*.9+d*gl_)
    o=dict(m); o['v']=np.concatenate([m['v'],V1,V2]); o['f']=list(m['f']); o['uv']=list(m['uv']) if m.get('uv') else None
    for k in m:
        if k!='v' and isinstance(m[k],np.ndarray) and len(m[k])==n: o[k]=np.concatenate([m[k],m[k][iv],m[k][iv]])
    if 'ao' in o: o['ao'][n:n+len(iv)]*=.92; o['ao'][n+len(iv):]*=.62
    o['mo']={}
    for k,i,a,b in B:
        o['f']+=[[b,a,id1[a],id1[b]],[id1[b],id1[a],id2[a],id2[b]]]
        if o['uv'] is not None: u=m['uv'][k]; ua,ub=u[i],u[(i+1)%len(u)]; o['uv']+=[[ub,ua,ua,ub]]*2
    return o
