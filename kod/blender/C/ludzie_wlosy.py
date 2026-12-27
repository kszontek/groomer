# Fryzury z pojedynczych pasm: punkty (n,K,3), wt = udzial tulowia, a = [warstwa, pukiel, jasnosc, szerokosc]
from ludzie_baza import *
def nrm(v): return v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-9)
def fryzura(C,gm,D,rng,tors):
    P,H=C.P,C.H; O=D['wlosy']; st=O['styl']; oko=(C.st('l-eye')+C.st('r-eye'))/2; v=gm['v']; f=gm['f']; W=gm['w']; B=bvh(gm); hw=C.wk(W,'head')
    gl_=v[hw>.9]; Ce=np.array([0,(gl_[:,1].min()+gl_[:,1].max())/2+.006,oko[2]+.014*H])
    # tablica promienia czaszki bez uszu
    NA,NE=144,73; R=np.zeros((NE,NA)); kier=lambda az,el:np.stack([np.sin(az)*np.cos(el),-np.cos(az)*np.cos(el),np.sin(el)],-1); AZ=np.linspace(0,2*np.pi,NA,endpoint=False); EL=np.linspace(-np.pi/2,np.pi/2,NE)
    for i,e in enumerate(EL):
        for j,a in enumerate(AZ): d=Vector(kier(np.array(a),np.array(e))); h=B.ray_cast(Vector(Ce)+d*.6,-d,.6); R[i,j]=.6-h[3] if h[0] else .09
    R0=R.copy()
    for i in range(NE):
        for j in range(NA):
            if abs(math.sin(AZ[j]))>.55 and -.75<EL[i]<.35: R[i,j]=min(R0[i,j],np.median(R0[max(0,i-1):i+2][:,[(j+k)%NA for k in range(-13,14)]]))
    for _ in range(3): R=(np.roll(R,1,1)+np.roll(R,-1,1)+np.pad(R,((1,1),(0,0)),'edge')[:-2]+np.pad(R,((1,1),(0,0)),'edge')[2:]+2*R)/6
    def az_el(d): return np.arctan2(d[...,0],-d[...,1]),np.arcsin(np.clip(d[...,2],-1,1))
    def prom(d):
        a,e=az_el(d); x=(a%(2*np.pi))/(2*np.pi)*NA; y=(e+np.pi/2)/np.pi*(NE-1); i=np.clip(y.astype(int),0,NE-2); j=x.astype(int)%NA; fy,fx=y-i,x-np.floor(x); j2=(j+1)%NA; return (R[i,j]*(1-fx)+R[i,j2]*fx)*(1-fy)+(R[i+1,j]*(1-fx)+R[i+1,j2]*fx)*fy
    M_=D['plec']; lin=lambda a:np.interp(np.degrees(np.abs(a)),[0,25,42,56,68,78,88,108,122,140,180],[27.5,28.5,29.5,22,6,-10,-3,-10,-25,-30,-31] if not M_ else [44,46,43,40,22,-8,8,10,-10,-24,-28])
    fz_=rng.uniform(0,6.28,4); nier=lambda a:1.5*np.sin(a*6+fz_[0])+1.1*np.sin(a*13+fz_[1])+.7*np.sin(a*29+fz_[2])+(1.6*np.exp(-(a/.10)**2) if not M_ else 0)
    def el_nad(p): d=nrm(p-Ce); a,e=az_el(d); return np.degrees(e)-lin(a)+nier(a),a,np.degrees(e)
    up,_,_=el_nad(v); rr=np.linalg.norm(v-Ce,axis=1)-prom(nrm(v-Ce)); skalp=gl(-1,9,up+.9*np.sin(v@np.array([310,170,230])))*(rr<.013)*(hw>.5)
    # korzenie
    T=np.array([(q[0],q[i],q[i+1]) for q in f for i in range(1,len(q)-1)]); p3=v[T]; ar=np.linalg.norm(np.cross(p3[:,1]-p3[:,0],p3[:,2]-p3[:,0]),axis=1)
    def losuj(n,mask,gest=None):
        o=[]; il=0
        while il<n:
            k=rng.choice(len(T),n*3,p=ar/ar.sum()); a,b=np.sqrt(rng.random(n*3)),rng.random(n*3); q=p3[k,0]*(1-a)[:,None]+p3[k,1]*(a*(1-b))[:,None]+p3[k,2]*(a*b)[:,None]; q=q[mask(q)]; o.append(q); il+=len(q)
        return np.concatenate(o)[:n]
    V0=C.V0; uszy=[i for i in range(13380) if abs(V0[i,0])>.755 and 6.7<V0[i,1]<7.45 and .0<V0[i,2]<.62]; kdu=KDTree(max(len(uszy),1)); [kdu.insert(Vector(P[i]),i) for i in uszy]; kdu.balance()
    def m_sk(q): u,a,e=el_nad(q); return (u>-3.5+13*rng.random(len(q))**1.7)&(np.linalg.norm(q-Ce,axis=1)-prom(nrm(q-Ce))<.013)&np.array([kdu.find(Vector(x))[2]>.007 for x in q])
    def pukle(q,n): # indeks i srodek pukla
        s=q[rng.choice(len(q),n,replace=False)]; kd=KDTree(n); [kd.insert(Vector(x),i) for i,x in enumerate(s)]; kd.balance(); i=np.array([kd.find(Vector(x))[1] for x in q]); return i,s
    Z=[]; add=lambda p,wt,a,gr,typ='':Z.append(dict(p=p,wt=wt,a=a,gr=gr,typ=typ))
    def add2(p,wt,a,gr):                                 # pasma od linii wlosow osobno (polprzezroczyste nasady)
        u=el_nad(p[:,0])[0]; b=u<rng.uniform(4,9,len(u)); add(p[~b],wt[~b],a[~b],gr); add(p[b],wt[b],a[b],gr*.8,'linia')
    def slerp(a,b,t): w=np.arccos(np.clip((a*b).sum(-1),-1,1))[...,None]; s=np.sin(w)+1e-6; return nrm((np.sin((1-t)*w)*a+np.sin(t*w)*b)/s)
    def zaczes(n,K,Td,obj,ziew=.012,luz=1.):                     # wlosy zaczesane do punktu Td
        q=losuj(n,m_sk); d0=nrm(q-Ce); ci,cs=pukle(q,int(n/26)); c2,_=pukle(cs,46); d2=rng.normal(size=46); lay=rng.random(n)**.8; cr=rng.random((len(cs),4)); t=np.linspace(0,1,K)[None,:,None]; e1=nrm(np.cross(Td,[1,0,0])); e2=np.cross(Td,e1); fi=rng.random(n)*6.283; kr=nrm(Td+(e1*np.cos(fi)[:,None]+e2*np.sin(fi)[:,None])*(.11*np.sqrt(rng.random(n)))[:,None])
        kr=np.where(True,nrm(kr+(nrm(cs-Ce)[ci]-Td*(nrm(cs-Ce)[ci]@Td)[:,None])*.10),kr); d=slerp(d0[:,None],kr[:,None],t); r0=np.linalg.norm(q-Ce,axis=1)
        hl=gl(-2,11,el_nad(q)[0])[:,None]; of=(.0008+.0010*hl+hl*(.0030+.0125*lay*luz+obj*(cr[ci,0]-.3)+.0040*luz*np.sin(cr[ci,2]*6.28+3)+.0022*luz*d2[c2[ci]])[:,None]*gl(-.02,.42,t[...,0])*(1-.45*gl(.7,1,t[...,0]))+.0016*np.sin(t[...,0]*5+cr[ci,1][:,None]*6.28)*gl(.05,.5,t[...,0])); r=np.maximum(prom(d)+of,0); r[:,0]=r0; p=Ce+d*r[...,None]
        b=nrm(np.cross(d[:,-1]-d[:,0],d0))[:,None]; p=p+b*((np.sin(t[...,0]*7+cr[ci,2][:,None]*6.28)*.0022+(np.sin(t[...,0]*11+rng.random(n)[:,None]*6.28))*.0008)*np.sin(t[...,0]*3.14))[...,None]; a=np.stack([1-(1-lay)*hl[:,0],np.clip(.5+.22*d2[c2[ci]]+.7*(cr[ci,0]-.5)*.8,0,1),np.clip(cr[ci,3]*.45+rng.random(n)*.55,0,1),rng.random(n)*(.10+.90*hl[:,0])],1); return p,a
    def meszek(n,kier_f,L=.030,gr=.00026):              # krotkie, cienkie wloski na linii czola i karku
        q=losuj(n,lambda q:(lambda u,a,e:(u>-4.5)&(u<3.5)&(np.linalg.norm(q-Ce,axis=1)-prom(nrm(q-Ce))<.012)&np.array([kdu.find(Vector(x))[2]>.006 for x in q]))(*el_nad(q))); e=nrm(q-Ce); d=kier_f(q)+rng.normal(size=(n,3))*.42; d-=e*(d*e).sum(1,keepdims=True); d=nrm(d); K=7; s=np.linspace(0,1,K)[None,:,None]; l=(L*rng.uniform(.35,1.1,n))[:,None,None]; p=q[:,None]+(d[:,None]*s+e[:,None]*(.32*s-.22*s*s))*l; dd=nrm(p-Ce); r=np.maximum(np.linalg.norm(p-Ce,axis=2),prom(dd)+.0004); p=Ce+dd*r[...,None]; p[:,0]=q; add(p,np.zeros((n,K)),np.stack([np.ones(n),rng.random(n),rng.random(n)*.8,rng.random(n)*.5],1),gr,'meszek')
    def pasmo(n,kl,sz,K=22,gr=.00046,krec=.0,jas=.7,boki=(1,)):   # pasmo wzdluz krzywej kl=[(azymut,elewacja,odsuniecie)...] (stopnie,m); sz=profil szerokosci (m)
        kl=np.array(kl,float); t=np.linspace(0,1,K); m=len(kl)-1; Q=np.concatenate([[2*kl[0]-kl[1]],kl,[2*kl[-1]-kl[-2]]]); u=t*m; i=np.minimum(u.astype(int),m-1); f=(u-i)[:,None]; A_,B_,C_,D_=Q[i],Q[i+1],Q[i+2],Q[i+3]; g=.5*(2*B_+(-A_+C_)*f+(2*A_-5*B_+4*C_-D_)*f*f+(-A_+3*B_-3*C_+D_)*f**3); S=np.interp(t,np.linspace(0,1,len(sz)),sz)
        for bk in boki:
            d=kier(np.radians(g[:,0])*bk,np.radians(g[:,1])); os_=Ce+d*(prom(d)+g[:,2])[:,None]; tg=nrm(np.gradient(os_,axis=0)); b=nrm(np.cross(tg,d)); o1=rng.normal(size=n)*.45+rng.uniform(-.7,.7,n); o2=rng.normal(size=n)*.35; fz=rng.random(n)*6.28; ln=rng.uniform(.72,1.0,n); tt=t[None]*ln[:,None]; nap=lambda A:np.stack([np.interp(tt,t,A[:,j]) for j in range(3)],-1); SS=np.interp(tt,t,S); w=krec*np.sin(tt*7+fz[:,None]*.25)*tt; p=nap(os_)+nap(b)*((o1[:,None]+.05*np.sin(tt*6+fz[:,None]))*SS+w)[...,None]+nap(d)*(o2[:,None]*SS*.5+w*.5)[...,None]
            dd=nrm(p-Ce); r=np.linalg.norm(p-Ce,axis=2); _,ee=az_el(dd); r=np.where(ee>-1.0,np.maximum(r,prom(dd)+.0008),r); p=Ce+dd*r[...,None]; add(p,np.zeros((n,K)),np.stack([np.ones(n)*.95,rng.random(n),np.clip(jas+rng.normal(size=n)*.2,0,1),rng.random(n)*.8],1),gr,'pasmo')
    def luzne(q,L,K,dir0,graw=.35,off=.006,fala=0,przy=None,tul=None,mxs=None):      # opadanie z kolizja
        n=len(q); p=np.zeros((n,K,3)); p[:,0]=q; d=dir0.copy(); L=np.broadcast_to(np.asarray(L,float),(n,)); ds=(L/(K-1))[:,None]; off=np.broadcast_to(np.asarray(off,float),(n,))
        for k in range(1,K):
            x=p[:,k-1]+d*ds; e=nrm(x-Ce); r=np.linalg.norm(x-Ce,axis=1); lim=prom(e)+off*min(1,k/2.5); aa,ee=az_el(e); lim=np.where(ee<-.95,0,lim); r=np.maximum(r,lim); r=r if przy is None else np.where(ee>-.95,np.minimum(r,np.where(lim>0,lim,r)+przy),r); x=Ce+e*r[:,None]
            if tul is not None:
                for i in np.nonzero(x[:,2]<oko[2]-.10*H)[0]:
                    c,nn,_,dd=tul.find_nearest(Vector(x[i]),.06)
                    if c is not None:
                        s=(x[i]-np.array(c))@np.array(nn)
                        if s<off[i]*.8+.003: x[i]+=np.array(nn)*(off[i]*.8+.003-s)
            if tul is not None:
                nis=x[:,2]<oko[2]-.085*H; mx=(.112*H if mxs is None else mxs); mx=mx+np.maximum(.122*H-mx,0)*gl(oko[2]-.24*H,oko[2]-.085*H,x[:,2]); x[:,0]=np.where(nis,np.sign(x[:,0])*np.minimum(np.abs(x[:,0]),mx*.8+.2*np.minimum(np.abs(x[:,0]),mx*1.4)),x[:,0])
                fr=np.where(q[:,1]<Ce[1]-.035,-1.,1.); yb=C.st('neck')[1]; bl=nis&(np.abs(x[:,0])>.045*H)&(np.abs(x[:,1]-yb)<.060*H); x[:,1]+=np.where(bl,fr*ds[:,0]*.75,0)
            d2=nrm(x-p[:,k-1]); p[:,k]=p[:,k-1]+d2*ds; d=nrm(d2*(1-graw)+np.array([0,0,-1.])*graw)
        return p
    if st=='kok2':
        Td=kier(np.array(np.pi),np.radians(np.array(58.))); n=17000; K=16; p,a=zaczes(n,K,Td,.001,luz=.25); s=np.linspace(0,1,K); p=p+nrm(p-Ce)*(.0009*np.sin(s[None]*70+a[:,1:2]*40)*gl(.05,.2,s))[...,None]; add2(p,np.zeros((n,K)),a,.00076); meszek(1100,lambda q:nrm(Ce+Td*.1-q)*.5+rng.normal(size=q.shape)*.5,.018)
        rT=float(prom(Td[None])[0]); c0=Ce+Td*(rT+.040*H); n=9000; K=26; ci=rng.integers(0,620,n); cr=rng.random((620,8)); e=nrm(np.random.default_rng(3).normal(size=(620,3)))[ci]; ro=.018+.026*cr[ci,3]**.6; q=c0+e*ro[:,None]*np.array([1,1,.92])*.75; d=nrm(e+(cr[ci,:3]-.5)*.9); L=(.026+.022*cr[ci,4])*rng.uniform(.7,1,n); b1=nrm(np.cross(d,[.31,.2,.9])); b2=np.cross(d,b1); s=np.linspace(0,1,K); fz=cr[ci,5][:,None]*6.28+rng.normal(size=(n,1))*.4+s*(20+10*cr[ci,6])[:,None]; r=.0046*(.7+.6*rng.random(n))[:,None]*gl(0,.2,s); p=q[:,None]+d[:,None]*(L[:,None]*s)[...,None]+b1[:,None]*(r*np.cos(fz))[...,None]+b2[:,None]*(r*np.sin(fz))[...,None]
        add(p,np.zeros((n,K)),np.stack([np.clip(.2+.8*gl(.020,.044,np.linalg.norm(p-c0,axis=2).mean(1)),0,1),cr[ci,7],cr[ci,4]*.5+rng.random(n)*.5,rng.random(n)],1),.00074); th=np.linspace(0,1,12); n=500; fi=rng.random(n)*6.28; e1=np.array([1.,0,0]); e2=nrm(np.cross(Td,e1)); p=Ce+Td*(rT+.006)+(e1*np.cos(fi[:,None]+th*2.2)[...,None]+e2*np.sin(fi[:,None]+th*2.2)[...,None])*.020+Td*(rng.uniform(-.005,.005,(n,1,1))); add(p,np.zeros((n,12)),np.stack([np.ones(n),np.zeros(n),np.zeros(n),rng.random(n)],1),.0012,'gumka')
    elif st in('kok','kucyk'):
        el=52 if st=='kok' else 22; Td=kier(np.array(np.pi),np.radians(np.array(el*1.))); n=17000; K=18; p,a=zaczes(n,K,Td,.005,luz=.72 if st=='kok' else .55); add2(p,np.zeros((n,K)),a,.00078); meszek(1500,lambda q:nrm(Ce+Td*.1-q)+np.array([0,0,.2]))
        rT=float(prom(Td[None])[0]); e1=np.array([1.,0,0]); e2=nrm(np.cross(Td,e1))
        if st=='kok':
            c0=Ce+Td*(rT+.026*H); n=9000; K=20; nb=34; ci=rng.integers(0,nb,n); cr=rng.random((nb,8)); t=np.linspace(0,1,K)[None]; f0=cr[ci,0]*6.283+rng.normal(size=n)*.10; f1=f0[:,None]+t*(3.4+2.6*cr[ci,1])[:,None]; th=(cr[ci,2]*6.283+rng.normal(size=n)*.16)[:,None]+t*(1.7+1.5*cr[ci,3])[:,None]; RR=(.0235+.006*(cr[ci,4]-.5))[:,None]*H; r=(.0165+.0065*cr[ci,5]+rng.normal(size=n)*.0016)[:,None]*H*(1+.20*np.sin(f1*2+cr[ci,6][:,None]*6))
            til=(cr[ci,7]-.5)[:,None]*.55; x=np.cos(f1)*(RR+r*np.cos(th)); y=np.sin(f1)*(RR+r*np.cos(th)); z=r*np.sin(th)*1.05+x*til; p=c0+x[...,None]*e1+y[...,None]*e2+z[...,None]*Td; a=np.stack([np.clip(.35+.65*gl(.008,.019,r.mean(1)/H),0,1),cr[ci,1],cr[ci,3]*.5+rng.random(n)*.5,rng.random(n)],1); add(p,np.zeros((n,K)),a,.00080)
            n=90; K=14; fi=rng.random(n)*6.283; q=c0+(np.cos(fi)[:,None]*e1+np.sin(fi)[:,None]*e2)*.036+Td*(rng.random(n)*.03)[:,None]; d=nrm(np.cos(fi+.9)[:,None]*e1+np.sin(fi+.9)[:,None]*e2+Td*rng.uniform(-.2,.5,(n,1))); add(luzne(q,rng.uniform(.02,.055,n),K,d,.22,.004),np.zeros((n,K)),np.stack([np.ones(n),rng.random(n),rng.random(n),rng.random(n)*.3],1),.00042)
        else:
            L=O['dl']; n=8000; K=24; nb=60; ci=rng.integers(0,nb,n); cr=rng.random((nb,6)); s=np.linspace(0,1,K); g0=Ce+Td*(rT+.004); bok=.0; q=[g0,g0+np.array([.004,.045,.012]),g0+np.array([.010,.078,-.035]),g0+np.array([.012,.082,-.12]),g0+np.array([.012,.070,-.12-(L-.14)])]; q=np.array(q); u=s*4; i=np.minimum(u.astype(int),3); t=(u-i)[:,None]; Q=np.concatenate([[2*q[0]-q[1]],q,[2*q[-1]-q[-2]]]); A_,B_,C_,D_=Q[i],Q[i+1],Q[i+2],Q[i+3]; os_=.5*(2*B_+(-A_+C_)*t+(2*A_-5*B_+4*C_-D_)*t*t+(-A_+3*B_-3*C_+D_)*t**3)
            for k in range(K):
                c,nn,_,dd=tors.find_nearest(Vector(os_[k]),.2)
                if c is not None and (os_[k]-np.array(c))@np.array(nn)<.026: os_[k]=np.array(c)+np.array(nn)*.026
            tg=nrm(np.gradient(os_,axis=0)); b1=nrm(np.cross(tg,[1,.01,0])); b2=np.cross(tg,b1); pr=np.interp(s,[0,.12,.4,.8,1],[.009,.017,.024,.018,.006]); fi=cr[ci,0]*6.283+rng.normal(size=n)*.35; ra=np.sqrt(cr[ci,1])*.8+rng.random(n)*.25; w=O.get('fala',.4)*.006*np.sin(s*13+cr[ci,2][:,None]*6.28)*gl(.1,.5,s); e_=(rng.uniform(.80,1.0,n)*(.9+.1*cr[ci,3]))[:,None]; ss=s[None]*e_
            def nap(A): return np.stack([np.stack([np.interp(ss[:,k],s,A[:,j]) for j in range(3)],-1) for k in range(K)],1)
            OS,X1,X2=nap(os_),nap(b1),nap(b2); PR=np.interp(ss,s,pr); p=OS+X1*((np.cos(fi)*ra)[:,None]*PR+w)[...,None]+X2*((np.sin(fi)*ra)[:,None]*PR+w*.6)[...,None]; add(p,gl(.25,.9,s)[None]*np.ones((n,1))*.55,np.stack([np.clip(ra,0,1),cr[ci,4],cr[ci,5]*.6+rng.random(n)*.4,rng.random(n)],1),.00078)
            th=np.linspace(0,1,12); n=500; fi=rng.random(n)*6.28; p=g0+tg[0]*.006+(e1*np.cos(fi[:,None]+th*2.2)[...,None]+e2*np.sin(fi[:,None]+th*2.2)[...,None])*.0125+tg[0]*(rng.uniform(-.006,.006,(n,1,1))); add(p,np.zeros((n,12)),np.stack([np.ones(n),np.zeros(n),np.zeros(n),rng.random(n)],1),.0012,'gumka')
        # kosmyki przy twarzy i na karku
        def kos(n,nb,maska,L,K,d0,g,off,przy=None): q=losuj(n,maska); ci,cs=pukle(q,nb); cr=rng.random((nb,4)); q=q*.84+cs[ci]*.16; e=nrm(q-Ce); q=Ce+e*np.maximum(np.linalg.norm(q-Ce,axis=1),prom(e))[:,None]; p=luzne(q,L*(.55+.6*cr[ci,0])*rng.uniform(.75,1,n),K,nrm(d0(q)+(cr[ci,1:4]-.5)*.35),g,off+.006*cr[ci,1],przy); s=np.linspace(0,1,K); p[:,:,0]+=np.sin(s*5+cr[ci,2][:,None]*6)*.003*s+rng.normal(size=(n,1))*.0042*s; p[:,:,1]+=np.sin(s*6+cr[ci,3][:,None]*6)*.004*s+rng.normal(size=(n,1))*.004*s; add(p,np.zeros((n,K)),np.stack([np.ones(n),cr[ci,3],cr[ci,0]*.5+rng.random(n)*.5,rng.random(n)*.5],1),.0008)
        boki=lambda q:(lambda u,a,e:(u>0)&(u<7)&(np.abs(np.degrees(np.abs(a))-50)<18))(*el_nad(q)); kark=lambda q:(lambda u,a,e:(u>0)&(u<7)&(np.degrees(np.abs(a))>125))(*el_nad(q)); skron=lambda q:(lambda u,a,e:(u>0)&(u<9)&(np.abs(np.degrees(np.abs(a))-74)<10))(*el_nad(q))
        s_=lambda q:np.sign(q[:,0:1])
        if st=='kok':
            for bk_,da in((1,0),(-1,6)):
                pasmo(34,[(22+da,39,.001),(35+da,33,.010),(50+da,19,.015),(62+da,0,.013),(69+da*.7,-20,.010),(73+da*.5,-38,.012)],[.0050,.0070,.0080,.0080,.0065,.0045],krec=.006,gr=.00036,boki=(bk_,)); pasmo(30,[(32+da,38,.001),(44+da,28,.008),(57+da,12,.011),(67+da*.8,-6,.009),(73+da*.5,-24,.008),(76+da*.4,-34,.010)],[.0060,.0080,.0085,.0080,.0060,.0040],krec=.005,gr=.00036,boki=(bk_,)); pasmo(22,[(48+da,32,.001),(58+da,18,.006),(66+da,2,.007),(73+da*.5,-12,.006),(76,-22,.008)],[.0060,.0070,.0070,.0060,.0040],krec=.005,gr=.00034,boki=(bk_,))
            pasmo(20,[(14,37,.001),(30,34,.016),(48,22,.024),(60,4,.022),(66,-12,.018)],[.0015,.0045,.0070,.0070,.0050],krec=.007,gr=.0004,boki=(1,-1)); pasmo(26,[(66,14,.001),(74,2,.006),(78,-14,.007),(80,-30,.008),(79,-42,.010)],[.0012,.0030,.0040,.0035,.0020],krec=.005,gr=.0004,boki=(1,-1)); pasmo(26,[(150,-26,.002),(152,-38,.010),(150,-50,.016)],[.0040,.0070,.0050],K=14,krec=.005,gr=.0004,boki=(1,-1)); pasmo(24,[(172,-27,.002),(170,-38,.011),(166,-48,.018)],[.0040,.0070,.0050],K=14,krec=.005,gr=.0004,boki=(1,-1))
        else:
            pasmo(34,[(34,36,.001),(48,28,.010),(62,10,.013),(72,-10,.009),(77,-30,.009)],[.0015,.0050,.0060,.0050,.0025],krec=.005,gr=.0004,boki=(1,-1)); pasmo(24,[(160,-27,.002),(160,-38,.010),(157,-48,.016)],[.0040,.0070,.0050],K=14,krec=.005,gr=.0004,boki=(1,-1))
    elif st=='dlugie':
        n=19000; K=26; px=O.get('przedz',.02); q=losuj(n,lambda q:(lambda u,a,e:(u>-1.5+8*rng.random(len(q))**2.2)&((u>1.5)|(np.degrees(np.abs(a))<18)|(np.degrees(np.abs(a))>100))&(np.linalg.norm(q-Ce,axis=1)-prom(nrm(q-Ce))<.013)&np.array([kdu.find(Vector(x))[2]>.007 for x in q])&(rng.random(len(q))<np.where((np.abs(q[:,0]-px)<.022)&(q[:,2]>Ce[2]+.03),1.,np.where((u<20)&(np.abs(np.degrees(a))<60),.85,.42))))(*el_nad(q))); ci,cs=pukle(q,420); cr=rng.random((420,5)); lay=rng.random(n); 
        def d0(q): s=np.where(q[:,0]>px+.004*np.sin(q[:,1]*90),1.,-1.); e=nrm(q-Ce); przod=gl(.02,-.06,q[:,1]-Ce[1]); gora=gl(.04,.09,q[:,2]-Ce[2]); d=np.stack([s*(.9*gora+.35),.55*przod+.45*(1-gora)*(np.abs(q[:,0])<.05)+.15,-.9*(1-gora)+.10*gora],1); d-=e*(d*e).sum(1,keepdims=True)*.9; return nrm(d)
        px0=px; csq=cs[ci].copy(); csq[:,0]=np.where(q[:,0]>px0,np.maximum(csq[:,0],px0+.002),np.minimum(csq[:,0],px0-.002)); ds=nrm(d0(q)*.45+d0(csq)*.55); zc=C.st('neck')[2]+.055*H-O['dl']+.0; off=.003+.010*lay; Lm=.20+O['dl']+.16; p=luzne(q,Lm,K,ds,.30,off,.008,tul=None); l=np.arange(K)/(K-1)*Lm; zk=zc+(cr[ci,0]-.5)*.030+np.abs(rng.normal(size=n))*.022*min(1,O['dl']/.1)-.012+.018*gl(-.02,-.09,q[:,1]-Ce[1]); pon=p[:,:,2]<zk[:,None]; k=np.where(pon.any(1),pon.argmax(1),K-1); L=np.clip(l[k],.045,None); p=luzne(q,L,K,ds,.30,off,.008,tul=tors if O['dl']>.06 else None,mxs=H*(.052+.075*rng.random(420)[ci]))
        # wlosy omijaja twarz: im nizej, tym dalej na bok
        s0_=np.where(q[:,0]>px,1.,-1.)[:,None]; w_=p-Ce; hr=np.hypot(w_[...,0],w_[...,1]); az_=np.abs(np.arctan2(w_[...,0],-w_[...,1])); el_=np.degrees(np.arctan2(w_[...,2],hr)); am=np.radians(62+13*cr[ci,2][:,None]+8*rng.random((n,1)))*gl(29,6,el_)*gl(-68,-50,el_)*gl(0,.16,np.arange(K)[None]/(K-1)); zl_=(az_<am)&(np.arange(K)[None]>0); az2=np.where(zl_,am,az_); dn=np.stack([np.sin(az2)*s0_*hr,-np.cos(az2)*hr,w_[...,2]],-1); rn=np.linalg.norm(dn,axis=-1); dd=nrm(dn); lm=prom(dd)+off[:,None]; dn=dd*np.where(el_>-60,np.maximum(rn,lm),rn)[...,None]; p=np.where(zl_[...,None],Ce+dn,p)
        xm=H*(.038+.062*cr[ci,3]+.014*rng.random(n))[:,None]*gl(oko[2]-.035*H,oko[2]-.095*H,p[...,2])*gl(C.st('neck')[1]+.035,C.st('neck')[1]-.01,p[...,1]); p[...,0]=s0_*np.maximum(s0_*p[...,0],xm)    # szyja z przodu wolna, wlosy szeroko na piersi
        for _ in range(3): p[:,1:-1]=p[:,1:-1]*.5+(p[:,:-2]+p[:,2:])*.25
        # zlagodzenie zalamania na wysokosci szczeki i odrzucenie pasm odstajacych od glowy
        for _ in range(8):
            m=(gl(oko[2]-.30*H,oko[2]-.20*H,p[:,1:-1,2])*gl(oko[2]+.02*H,oko[2]-.03*H,p[:,1:-1,2]))[...,None]; p[:,1:-1]+=(.5*(p[:,:-2]+p[:,2:])-p[:,1:-1])*m*.8
        sr=np.zeros((len(cs),K,3)); np.add.at(sr,ci,p); sr/=np.maximum(np.bincount(ci,minlength=len(cs)),1)[:,None,None]; jest=np.bincount(ci,minlength=len(cs))>0; kd=KDTree(len(cs)*K); [kd.insert(Vector(sr[a,b]),a*K+b) for a in range(len(cs)) if jest[a] for b in range(K)]; kd.balance(); sam=np.zeros(len(cs),bool)
        for a in np.nonzero(jest)[0]:
            for b in range(2,K):
                if oko[2]-.09*H<sr[a,b,2]<Ce[2]+.045*H:
                    o_=[x[2] for x in kd.find_n(Vector(sr[a,b]),K+3) if x[1]//K!=a]
                    if len(o_)<3 or sorted(o_)[2]>.021: sam[a]=True; break
        zle=sam[ci]; print('ODSTAJACE',int(zle.sum())); dob=np.nonzero(~zle)[0]; ix=np.arange(n); ix[zle]=rng.choice(dob,int(zle.sum())); p=p[ix]; ci=ci[ix]; lay=lay[ix]
        # skupienie pukli ku srodkowi
        s=np.linspace(0,1,K); sr=np.zeros((len(cs),K,3)); il=np.bincount(ci,minlength=len(cs))[:,None,None]; np.add.at(sr,ci,p); sr/=np.maximum(il,1); ok_=np.linalg.norm(p-sr[ci],axis=2)<.03; p=p+(sr[ci]-p)*(gl(.10,.6,s)*.30*(1-.75*gl(.75,1,s)))[None,:,None]*ok_[...,None]
        w=O.get('fala',.4); r_=nrm((p-Ce)*np.array([1,1,.0])); b=np.cross(r_,[0,0,1.]); fz=cr[ci,1][:,None]*6.28; A_=w*.011*gl(.25,.8,s); p=p+b*(A_*np.sin(s*11*(.8+.4*cr[ci,2])[:,None]+fz))[...,None]+r_*(A_*.7*np.cos(s*11*(.8+.4*cr[ci,2])[:,None]+fz))[...,None]+rng.normal(size=(n,1,3))*np.array([.0032,.0032,0])*gl(.2,1,s)[None,:,None]+(np.sin(s[None]*9+rng.random((n,1))*6.28)*.0014*gl(.2,.7,s))[...,None]*r_
        for _ in range(3): p[:,1:-1]=p[:,1:-1]*.5+(p[:,:-2]+p[:,2:])*.25
        # gestsze punkty przy nasadzie i wyniesienie nad skore (cieciwy nie moga wchodzic w czaszke)
        tn=s**1.55*(K-1); i_=np.minimum(tn.astype(int),K-2); f_=(tn-i_)[None,:,None]; p=p[:,i_]*(1-f_)+p[:,i_+1]*f_; r0=np.linalg.norm(p[:,0]-Ce,axis=1); dd=nrm(p-Ce); r=np.linalg.norm(p-Ce,axis=2); lk=np.concatenate([np.zeros((n,1)),np.cumsum(np.linalg.norm(np.diff(p,axis=1),axis=2),1)],1); _,ee=az_el(dd)
        def prawdz(d):
            a,e=az_el(d); x=(a%(2*np.pi))/(2*np.pi)*NA; y=(e+np.pi/2)/np.pi*(NE-1); i=np.clip(y.astype(int),0,NE-2); j=x.astype(int)%NA; return np.maximum(np.maximum(R0[i,j],R0[i+1,j]),np.maximum(R0[i,(j+1)%NA],R0[i+1,(j+1)%NA]))
        rs=np.where(ee>.15,np.maximum(prom(dd),np.minimum(prawdz(dd),prom(dd)+.008)),prom(dd)); wys=(.0007+(.0022+.0050*lay[:,None])*gl(0,.022,lk)); r=np.where(ee>-.35,np.maximum(r,rs+wys),r); r[:,0]=r0-.0005; p=Ce+dd*r[...,None]
        for _ in range(2): p[:,2:-1]=p[:,2:-1]*.5+(p[:,1:-2]+p[:,3:])*.25
        wt=gl(C.st('neck')[2]+.05*H,C.st('neck')[2]-.05*H,p[...,2])*.75; a=np.stack([1-(1-lay)*gl(-1,9,el_nad(q)[0]),cr[ci,3],cr[ci,4]*.4+rng.random(n)*.6,rng.random(n)],1); b=(el_nad(q)[0]<rng.uniform(2,7,n)); add(p[~b],wt[~b],a[~b],.00074); add(p[b],wt[b],a[b],.00066,'linia'); meszek(500,lambda q:d0(q)*1.6,.017)
    elif st=='krotkie':
        n=17000; K=8; q=losuj(n,m_sk); ci,cs=pukle(q,520); cr=rng.random((520,5)); e=nrm(q-Ce); u,a,el=el_nad(q); top=gl(28,58,el); L=O['dl']*(.30+.70*top)*(.75+.4*cr[ci,0])*rng.uniform(.85,1,n)*gl(-2,9,u+3); przod=gl(.0,-.07,q[:,1]-Ce[1]); d=np.stack([.35+.25*top,.55*(1-top)+.15-.25*przod*top,.55*przod*top-.75*(1-top)],1); d+=(cr[ci,1:4]-.5)*.7; d-=e*(d*e).sum(1,keepdims=True); d=nrm(d); s=np.linspace(0,1,K)[None,:,None]; li=(.28+.40*top*(.6+.6*przod))[:,None,None]; p=q[:,None]+(e[:,None]*(li*(s-.45*s*s)*1.5)+d[:,None]*(s*.55+.45*s*s))*L[:,None,None]
        dd=nrm(p-Ce); r=np.linalg.norm(p-Ce,axis=2); p=Ce+dd*np.maximum(r,prom(dd)+.0015)[...,None]; p[:,0]=q; add2(p,np.zeros((n,K)),np.stack([1-.8*rng.random(n)*gl(0,8,u),cr[ci,3],cr[ci,4]*.6+rng.random(n)*.4,rng.random(n)],1),.00074)
    elif st=='afro':
        n=13000; K=24; q=losuj(n,m_sk); ci,cs=pukle(q,900); cr=rng.random((900,6)); e=nrm(q-Ce); ec=nrm(cs-Ce)[ci]; d=nrm(e*.35+ec*.65+(cr[ci,:3]-.5)*.55+np.array([0,.10,.05])); L=(.060+.040*cr[ci,3])*rng.uniform(.7,1,n)*(.8+.35*gl(0,60,el_nad(q)[2])); b1=nrm(np.cross(d,[.31,.2,.9])); b2=np.cross(d,b1); s=np.linspace(0,1,K); fz=cr[ci,4][:,None]*6.28+rng.normal(size=(n,1))*.35+s*(17+9*cr[ci,5])[:,None]; r=.0052*gl(.03,.35,s)*(.7+.6*rng.random(n))[:,None]; p=q[:,None]+d[:,None]*(L[:,None]*s)[...,None]+b1[:,None]*(r*np.cos(fz))[...,None]+b2[:,None]*(r*np.sin(fz))[...,None]; p[...,2]-=(s**2*L[:,None]*.18); add(p,np.zeros((n,K)),np.stack([.25+.75*rng.random(n),cr[ci,3],cr[ci,4]*.6+rng.random(n)*.4,rng.random(n)],1),.00078)
    if D.get('broda'):
        V0=C.V0; X_,Y_,Z_=np.abs(V0[:,0]),V0[:,1],V0[:,2]; gora=np.interp(X_,[0,.10,.34,.50,.66,.76,.9],[6.80,6.80,6.72,6.66,6.80,7.20,7.20]); m=gl(.73,.66,X_)*gl(0,.10,gora-Y_)*gl(-.05,.25,Z_)*gl(5.95,6.2,Y_)*gl(.78,.70,X_)*np.where(Y_>6.75,gl(.25,.45,Z_),1); m*=gl(1.0,1.5,(X_/.25)**2+((Y_-6.72)/.065)**2); was=gl(0,.05,6.885-Y_)*gl(0,.05,Y_-(6.75-.10*gl(.15,.45,X_)))*gl(0,.12,.46-X_)*gl(.9,1.1,Z_); m=np.maximum(m,was); kd=KDTree(C.NV); [kd.insert(Vector(p),i) for i,p in enumerate(P) if Z_[i]>-.3 and 5.8<Y_[i]<7.4]; kd.balance(); n=21000
        mb=lambda q:np.array([m[kd.find(Vector(x))[1]] for x in q])>rng.random(len(q)); q=losuj(n,mb); K=6; L=D['broda']*rng.uniform(.45,1.05,n); e=nrm(q-(Ce+np.array([0,.0,-.05]))); s=np.linspace(0,1,K)[None,:,None]; d=nrm(np.array([0,-.10,-.95])+e*np.array([.35,.28,.0])+rng.normal(size=(n,3))*.24); p=q[:,None]+(e[:,None]*(.38*s-.26*s*s)+d[:,None]*(.55*s+.4*s*s))*L[:,None,None]; add(p,np.zeros((n,K)),np.stack([rng.random(n),rng.random(n),rng.random(n),rng.random(n)],1),.00046,'broda'); i4=[kd.find(Vector(x))[1] for x in v]; skalp=np.maximum(skalp,m[i4]*.62*(hw>.3))
    return dict(zestawy=Z,skalp=np.clip(skalp,0,1).astype(np.float32),C=Ce)
