# Fryzury i zarost: kazda funkcja zwraca liste zestawow dict(p,(n,K,3); wt; a=[_,pukiel,jasnosc,szerokosc]; gr; typ)
from wl_rdzen import *
def strona(g,q,px,am=.004): # 1/0: strona przedzialka (lekko falisty)
    return (q[:,0]>px+am*np.sin(q[:,1]*70)+.002*np.sin(q[:,1]*190)).astype(int)
def styczna(g,q,d): n=g.norm(q); return nrm(d-n*(d*n).sum(-1,keepdims=True)),n
def unies(t,n,st): a=np.radians(st)[:,None] if np.ndim(st) else np.radians(st); return nrm(t*np.cos(a)+n*np.sin(a))
def zest(p,a,gr,typ='',wt=None,**o): return dict(p=p,a=np.clip(a,0,1),gr=gr,typ=typ,wt=np.zeros(p.shape[:2]) if wt is None else wt,**o)
def kolumny(n,rng,kep=None,szer=(.25,1.)):              # odcien kepki, jasnosc wlosa, szerokosc
    u=rng.random(n) if kep is None else np.random.default_rng(9).random(kep.max()+1)[kep]; return np.stack([np.ones(n),u,np.clip(.5+rng.normal(size=n)*.22+(u-.5)*.3,0,1),rng.uniform(*szer,n)],1)
def wezly_wlosow(q,p,kepA,kepB,rng,A=dict(Factor=.35,Shape=.4),B_=None,loki=None,szum=None,puch=None):
    """modyfikatory Blendera na obiekcie Hair Curves; kepki wg mapy indeksow przewodnikow"""
    n,K=p.shape[:2]; o=krzywe('wlosy',p,atr=dict(kepA=kepA.astype(int),kepB=kepB.astype(int)))
    if A: wezel(o,'Clump Hair Curves',Existing_Guide_Map=True,Guide_Index='@kepA',Preserve_Length=False,**A)
    if loki: wezel(o,'Curl Hair Curves',Existing_Guide_Map=True,Guide_Index='@kepA',Subdivision=0,**loki)
    if B_: wezel(o,'Clump Hair Curves',Existing_Guide_Map=True,Guide_Index='@kepB',Preserve_Length=False,**B_)
    for z in (szum or []): wezel(o,'Hair Curves Noise',**z)
    if puch: wezel(o,'Frizz Hair Curves',**puch)
    r=wynik(o,n,K); r[:,0]=p[:,0]; bpy.data.objects.remove(o,do_unlink=True); zle=~np.isfinite(r).all((1,2))|(np.abs(r-p).max((1,2))>.12); r[zle]=p[zle]; print('  wezly: ruch %.4f zle %d'%(np.abs(r-p).mean(),zle.sum())); return r
def dziury(q,p,g,kep,n,rng,od=.25,moc=.012): # pojedyncze odstajace wloski
    i=rng.choice(len(p),n); r=p[i].copy(); K=r.shape[1]; s=np.linspace(0,1,K); a=rng.normal(size=(n,3)); f=rng.uniform(2,6,(n,1)); fz=rng.random((n,1))*6.28; r+=(a[:,None]*(gl(od,1,s)[None]*(.6+.4*np.sin(s[None]*f+fz)))[...,None])*moc; nn=g.norm(r[:,1:]); r[:,1:]+=nn*(gl(0,.3,s[1:])*moc*.45*rng.random((n,1)))[...,None]; return r,i
def pod_nakryciem(g,Z,typ):                                 # wlosy schowane pod czapka / kaskiem: zostaje to, co pod linia brzegu
    import nakrycia as NK
    o=[]
    for z in Z:
        p=z['p']; lz=NK.linia(typ,g.oko,p[...,1])+(.004 if typ=='czapka' else .010); na=(p[...,2]>lz); zl=na.any(1); ok=~na[:,0]&~zl; ok|=(~na[:,0])&(na.mean(1)<.35)&(z['typ']=='broda')
        if ok.sum()<5: continue
        z={k:(v[ok] if isinstance(v,np.ndarray) and len(v)==len(ok) else v) for k,v in z.items()}; o.append(z)
    return o
def wasy(g,rng,dl=(.0075,.0115),N=8000,gr=.00016,K=10,siwe=.3,skret=.0008):
    q,v0=g.losuj(N,lambda q,v:np.clip(maska_brody(v)[1]*1.1,0,1)*gl(.36,.27,np.abs(v[:,0]))*gl(6.60,6.68,v[:,1]),rng); X=v0[:,0]; sx=np.where(X>=0,1.,-1.); ax=np.abs(X); d=np.stack([sx*(.35+1.5*gl(.03,.34,ax)),-.18+0*X,-1.0+.35*gl(.10,.36,ax)],1)+rng.normal(size=(N,3))*.13; t,n=styczna(g,q,d); d0=unies(t,n,rng.uniform(10,26,N)); s=np.linspace(0,1,K); l=np.minimum(rng.uniform(*dl,N)*(1.-.25*gl(.0,.06,.06-ax)),((v0[:,1]-6.60)*.1+.0035+.004*gl(.12,.30,ax))*rng.uniform(.8,1.1,N)); p=q[:,None]-n[:,None]*.0004+d0[:,None]*(s*l[:,None])[...,None]; p[...,2]-=s**2*l[:,None]*.32; kA=mapa_kep(q,150,rng); m=p.copy(); 
    for k in range(K): 
        c=np.stack([np.bincount(kA,m[:,k,i],minlength=kA.max()+1)/np.maximum(np.bincount(kA,minlength=kA.max()+1),1) for i in range(3)],1)[kA]; p[:,k]+=(c-p[:,k])*.30*s[k]
    fz=rng.random((N,1))*6.28; b=nrm(np.cross(d0,n)); p+=b[:,None]*(np.sin(s*5+fz)*skret*s)[...,None]; p=zderz(g,p,.0006,ramp=.002); kol=kolumny(N,rng,kA); si=rng.random(N)<siwe; kol[:,1:3]=np.where(si[:,None],1.,kol[:,1:3]); return [zest(p,kol,gr,'broda',siwe=si)]
# ------------------------------------------------------------------ dlugie, z przedzialkiem
def wygladz(r,n=3):                                     # zderzenia lamia pasmo w zygzak: usrednianie sasiadow (nasada i koniec stoja)
    for _ in range(n): r[:,2:-1]=r[:,2:-1]*.5+(r[:,1:-2]+r[:,3:])*.25
    return r
def krotko(r):                                          # polprzezroczysta linia czola: wystarczy odcinek przy nasadzie, dalej zanika na reszcie wlosow
    return utnij(r,np.minimum(dlug(r)[:,-1],np.random.default_rng(9).uniform(.050,.095,len(r))),r.shape[1])
def zastap(r,q,s,ok):                                    # zamiast usunietego wlosa: przebieg najblizszego dobrego sasiada (gestosc zostaje)
    from mathutils.kdtree import KDTree
    r=r.copy(); u=np.linspace(0,1,r.shape[1])[:,None]
    for st in(True,False):
        d=np.where(ok&((s>0)==st))[0]; z=np.where(~ok&((s>0)==st))[0]
        if not len(d) or not len(z): continue
        kd=KDTree(len(d)); [kd.insert(Vector(q[i]),int(i)) for i in d]; kd.balance()
        for i in z: j=kd.find(Vector(q[i]))[1]; r[i]=r[j]+(q[i]-q[j])*(1-.7*u)
    return r
def scal_tyl(g,r,q,px,rng,kA):                          # wlosy z obu stron zachodza na siebie na srodku karku i plecow
    c=np.random.default_rng(21).normal(size=len(r))[kA][:,None]*.0035+rng.normal(size=(len(r),1))*.0025; x=r[...,0]-px*0; w=gl(g.C[2]+.03,g.kark[2]+.01,r[...,2])*gl(g.C[1]+.005,g.C[1]+.035,r[...,1]); m=w*gl(.070,.012,np.abs(x)); r=r.copy(); r[...,0]=x*(1-.72*m)+c*m; return r
def dlugie(g,rng,px=.012,zc=-.15,warstwy=.10,objetosc=.020,fala=None,N=60000,K=28,G=2200,pas_tw=.55,grzywka=None,rozsz=.0,kepek=420,gladkie=.35,kat=(30,14),kark=.03,skret=None,tylem=.4,zwarte=False):
    oz,C,H=g.oko[2],g.C,g.H
    gest=lambda q,v0:gl(-2.2,7,g.nad(q)+rng.normal(size=len(q))*1.2)*(g.ucho(q)>.006)*np.where((np.abs(q[:,0]-px)<.010)|(np.linalg.norm(q-(g.C+np.array([.006,.058,.090])),axis=1)<.048),1.,.55)
    gq,_=g.losuj(G,lambda q,v0:(g.nad(q)>-.5)*(g.ucho(q)>.006)*1.,rng); gs=strona(g,gq,px); wir=C+np.array([.006,.052,.098])
    def pole(q,s):
        sg=np.where(s>0,1.,-1.); y=q[:,1]-C[1]; z=q[:,2]-C[2]; gora=gl(.02,.075,z); przod=gl(.02,-.05,y); tyl=gl(.02,.07,y); d=np.stack([sg*(.95*gora*(1-tyl)+.30*(1-gora)*(1-tyl)+.35*tyl),.95*przod*gora+.62*przod*(1-gora)+.25*tyl,-.15*gora-1.0*(1-gora)-.5*tyl],1); r=q-wir; w=gl(.055,.015,np.linalg.norm(r,axis=1))[:,None]; return nrm(d*(1-w)+nrm(r+np.array([0,0,-.02]))*w)
    t,n=styczna(g,gq,pole(gq,gs)); u=g.nad(gq); wys=gl(0,70,u); lay=np.clip(wys*.75+.25*rng.random(G),0,1); d0=unies(t,n,kat[1]+(kat[0]-kat[1])*gl(.02,.08,gq[:,2]-C[2])*gl(-1,14,u)); off=.0025+objetosc*lay
    az=np.abs(g.az(gq)); sg=np.where(gs>0,1.,-1.)[:,None]; tw=(rng.random(G)*.5+.5*np.random.default_rng(4).random(40)[(np.abs(g.az(gq))/4.6).astype(int)%40])[:,None]
    rng_y=rng.random(G)[:,None]; dluz=gl(-.05,-.12,zc); a_=np.abs(g.az(gq)); prz=(a_<62+dluz*12+(34-6*dluz)*rng.random(G)); ran=np.clip(np.argsort(np.argsort(np.where(prz,a_,999)))/max(prz.sum(),1)+rng.normal(size=G)*.10,0,1); xc=((.046+.092*ran)*H/1.7)[:,None]; xm=(.066+.040*rng.random(G))[:,None]*H/1.7; ky=g.kark[1]; yc=np.where(prz,ky-.050-.030*rng.random(G),ky+.052+.02*rng.random(G))[:,None]
    def twarz(p):                                       # wlosy z przodu zostaja z boku twarzy i szyi
        z=p[...,2]; xt=np.interp(z,[g.kark[2]-.30,g.kark[2]-.05,g.broda-.03,g.broda+.01,oz-.03,oz+.02,oz+.050,oz+.075],[.055,.052,.052,.060,.074,.078,.060,.0])*H/1.7*(1.0+.16*(1-pas_tw)+.20*tw-.03); m=np.maximum(xt-sg*p[...,0],0)*gl(C[1]+.035,C[1]-.005,p[...,1])*gl(.0,.05,np.arange(p.shape[1])[None]/p.shape[1]); p[...,0]+=sg*m*.6; p[...,1]+=np.maximum(C[1]-.050+.022*rng_y-p[...,1],0)*gl(oz+.055,oz+.025,z)*gl(g.broda-.05,g.broda,z)*.5; b=gl(g.kark[2]+.035,g.kark[2]-.03,z); p[...,0]-=sg*np.maximum(sg*p[...,0]-xm,0)*b*.35*np.where(prz[:,None],1-dluz,1); p[...,0]+=np.where(prz[:,None],(sg*xc-p[...,0])*gl(g.kark[2]+.045,g.kark[2]-.06,z)*.30*dluz,0); r=yc-p[...,1]; p[...,1]+=np.where(prz[:,None],np.minimum(r,0),np.maximum(r,0))*(b*.30+prz[:,None]*dluz*gl(g.kark[2]+.085,g.kark[2]+.01,z)*.22); return p
    Lm=(g.czubek-(g.kark[2]+zc-.05))*1.25; p=symuluj(g,gq,d0,Lm,K+10,off,sztyw=.012,koren=.86,dodatek=twarz,gorny=.30)
    # warstwy: im wyzej korzen i im blizej twarzy, tym krocej
    zk=g.kark[2]+zc+warstwy*(wys**1.4)*rng.uniform(.3,1.,G)+kark*gl(C[1]+.02,C[1]-.04,gq[:,1])*rng.random(G)*2+rng.normal(size=G)*.008; L=np.maximum(do_z(p,zk),.06); gp=utnij(p,L,K,1.35)
    q,_=g.losuj(N,gest,rng); s=strona(g,q,px); p,_=interpoluj(q,gq,gp,s,gs); 
    L=dlug(p)[:,-1]*(1-(.30-.16*dluz)*rng.random(N)**2.2)*np.where(rng.random(N)<.06-.03*dluz,rng.uniform(.45,.9,N),1); p=utnij(p,L,K); kA=mapa_kep(q,kepek,rng,s); kB=mapa_kep(q,kepek*7,rng,s)
    r=wezly_wlosow(q,p,kA,kB,rng,A=dict(Factor=.62*(1-gladkie)+.18,Shape=.35-.15*dluz,Tip_Spread=.004+.009*dluz),B_=dict(Factor=.72,Shape=.15,Tip_Spread=.0012),loki=skret,szum=[dict(Distance=.006,Shape=.5,Scale=14.,Scale_along_Curve=1.4,Offset_per_Curve=.02,Cumulative_Offset=False)],puch=dict(Distance=.0009,Shape=.4,Cumulative_Offset=False))
    if fala:                                             # wspolna fala kepki: amplituda rosnie ku koncom
        A,dl=fala; cr=np.random.default_rng(6).random((N,4))[kA]; sl=dlug(r); b=nrm(np.cross(np.gradient(r,axis=1),g.norm(np.where(r[...,2:]>g.lo[2]+.01,r,r)))); nn=np.cross(nrm(np.gradient(r,axis=1)),b); f=sl/dl*6.283*(.85+.3*cr[:,:1])+cr[:,1:2]*2.6+rng.normal(size=(N,1))*.25; am=A*gl(.05,.20,sl)*(.7+.6*cr[:,2:3]); r=r+b*(am*np.sin(f))[...,None]+nn*(am*.75*np.cos(f))[...,None]
    r=zderz(g,scal_tyl(g,r,q,px,rng,kA) if zwarte else r); r=wygladz(r); Z=[]
    # konce, ktore zawinely sie do gory albo odstaja od plecow, usuniete
    tz=nrm(np.diff(r,axis=1))[...,2]; k0=int(K*.45); ok=~((tz[:,k0:]>-.12).any(1)&(dlug(r)[:,-1]>.12)); ok&=~((tz>-.62)&(r[:,1:,2]<g.kark[2]-.06)&(r[:,1:,1]>g.C[1]+.03)).any(1) if zwarte else True; ok&=~((tz>-.55)&(r[:,1:,2]<g.kark[2]-.09)&(np.abs(r[:,1:,0])>.085)).any(1) if zwarte else True; print('ODSTAJACE',int((~ok).sum()),'z',N); r=zastap(r,q,s,ok); kol=kolumny(N,rng,kA); u=g.nad(q); lin=u<rng.uniform(1,10,N)
    wt=gl(g.kark[2]+.03,g.kark[2]-.07,r[...,2])*.8; Z+=[zest(r[~lin],kol[~lin],.00023,'',wt[~lin]),zest(krotko(r[lin]),kol[lin]*[1,1,1,.55],.00022,'linia',wt[lin]*0)]
    x,i=dziury(q,r,g,kA,650,rng,.15,.0065); Z.append(zest(zderz(g,x),kol[i]*[1,1,1,.4],.00026,'luzne',gl(g.kark[2]+.03,g.kark[2]-.07,x[...,2])*.8)); Z.append(meszek(g,rng,lambda q:pole(q,strona(g,q,px)),900)); 
    if grzywka: Z+=grzywka_(g,rng,**grzywka)
    return Z
def meszek(g,rng,pole,n=1200,L=(.008,.028),gr=.00016,pas=(-6,2.5)):
    q,_=g.losuj(n,lambda q,v:(lambda u:gl(pas[0],pas[0]+3,u)*(u<pas[1]))(g.nad(q))*(g.ucho(q)>.005),rng); t,nn=styczna(g,q,pole(q)+rng.normal(size=(n,3))*.45); K=8; s=np.linspace(0,1,K); l=rng.uniform(*L,n)[:,None]; d=unies(t,nn,rng.uniform(12,38,n)); p=q[:,None]+d[:,None]*(s*l)[...,None]+nrm(rng.normal(size=(n,3)))[:,None]*(s**2*l*.22)[...,None]; p[...,2]-=s**2*l*.10; return zest(zderz(g,p,.0004),kolumny(n,rng)*[1,1,1,.6],gr,'meszek')
# ------------------------------------------------------------------ krotkie meskie, cieniowane boki
def krotkie(g,rng,gora=.055,boki=.007,N=64000,K=12,styl='bok',kat_g=58,kat_k=10,px=None,sztyw=.55,kepek=900,rozrz=.30,kl=.38):
    C=g.C; wir=C+np.array([-.012,.060,.090])
    def dlg(q):                                        # cieniowanie: boki krotko, plynnie dluzej ku gorze
        z=g.el(q); a=np.abs(g.az(q)); g0=np.interp(a,[0,40,70,100,140,180],[24,38,50,50,42,36]); t=gl(g0-20,g0+13,z); dol=gl(-32,g0-12,z); return boki*(.35+.65*dol)*(1-t)+t*gora*(.62+.38*gl(.05,-.06,q[:,1]-C[1]))
    def pole(q):
        y=q[:,1]-C[1]; z=q[:,2]-C[2]; gr=gl(.045,.080,z); r=nrm(q-wir); prz=gl(.04,-.05,y)
        if styl=='bok': tg=np.stack([np.where(q[:,0]>(px or 0),.75,-.75) if px is not None else np.full(len(q),.62),.10+.55*prz,.10*np.ones(len(q))],1)
        elif styl=='tyl': tg=np.stack([.30+0*y,.9+0*y,.2+0*y],1)
        elif styl=='pixie': tg=np.stack([.70-1.1*gl(-.03,.05,y),-.55*prz+.35*(1-prz),-.10+0*y],1)
        else: tg=np.stack([.35+0*y,-.8+0*y,0*y],1)
        bk=np.stack([0*y,.35+.2*gl(-.02,.05,y),-1.+0*y],1); d=bk*(1-gr[:,None])+(tg*.75+r*.35)*gr[:,None]; return nrm(d)
    def wzrost(q,rngs,l,extra=1.):
        n=len(q); t,nn=styczna(g,q,pole(q)); z=q[:,2]-C[2]; gr=gl(.045,.080,z); ka=(24+(kat_g-24)*gr)*gl(-4,12,g.nad(q)+6); return unies(t,nn,ka)
    G=2600; gq,_=g.losuj(G,lambda q,v:(g.nad(q)>-2)*1.,rng); L=dlg(gq); kG=mapa_kep(gq,260,rng); sz=np.random.default_rng(2).normal(size=(G,3))[kG]*rozrz+rng.normal(size=(G,3))*.06; gr=gl(.040,.085,gq[:,2]-C[2])*gl(-3,8,g.nad(gq)); lu=np.random.default_rng(8).random(G)[kG]; gp=marsz(g,gq,pole,L,K,22+(kat_g-22)*gr,6+(kat_k-6)*gr,.0008+gr*(.004+.010*lu),sz,.8)
    q,_=g.losuj(N,lambda q,v:gl(-3,6 if 1 else 4,g.nad(q)+rng.normal(size=len(q))*1.5)*(g.ucho(q)>.0045),rng); p,_=interpoluj(q,gq,gp); u=g.nad(q); p=utnij(p,dlug(p)[:,-1]*rng.uniform(.72,1.05,N)*(.45+.55*gl(-2,9,u)),K); kA=mapa_kep(q,kepek,rng); kB=mapa_kep(q,kepek*6,rng); r=wezly_wlosow(q,p,kA,kB,rng,A=dict(Factor=kl*.8,Shape=.45,Tip_Spread=.003),B_=dict(Factor=.32,Shape=.3,Tip_Spread=.0012),szum=[dict(Distance=.006,Shape=.6,Scale=26.,Scale_along_Curve=1.,Offset_per_Curve=.03,Cumulative_Offset=False)],puch=dict(Distance=.0006,Shape=.5,Cumulative_Offset=False))
    krw=gl(.013,.040,dlug(p)[:,-1]); r=p+(r-p)*(.06+.94*krw)[:,None,None]; cr=(np.random.default_rng(3).normal(size=(N,3))[kA]*krw[:,None]+rng.normal(size=(N,3))*.55*(1-krw)[:,None]); s=np.linspace(0,1,K)[None,:,None]; l=dlug(p)[:,-1][:,None,None]; r=r+cr[:,None]*s**1.6*l*rozrz*.22; r=zderz(g,r,.0008,ramp=.003); kol=kolumny(N,rng,kA); kw=kolumny(N,rng); kol=kol*krw[:,None]+kw*(1-krw)[:,None]; lin=u<rng.uniform(0,8,N); Z=[zest(r[~lin],kol[~lin],.00023),zest(r[lin],kol[lin]*[1,1,1,.6],.00020,'linia')]; x,i=dziury(q,r,g,kA,500,rng,.2,.007); Z.append(zest(zderz(g,x),kol[i]*[1,1,1,.5],.00022,'luzne')); Z.append(meszek(g,rng,pole,700,(.004,.010),pas=(-5,2))); return Z
# ------------------------------------------------------------------ broda i wasy
def maska_brody(v0,gora=0.,szyja=0.):
    """gestosc 0..1 w ukladzie twarzy bazowej (dm): miekki zanik na policzkach i szyi"""
    X,Y,Z=np.abs(v0[:,0]),v0[:,1],v0[:,2]; pol=np.interp(X,[0,.12,.26,.36,.48,.58,.68,.76,.84],[6.52,6.56,6.70,6.74,6.70,6.76,6.98,7.26,7.40])+gora; m=gl(.05,-.13,Y-pol)*gl(5.93+szyja,6.18+szyja,Y+.10*gl(.2,.7,X))*gl(.86,.80,X)*gl(-.12,.12,Z+.25*gl(6.6,7.2,Y))
    usta=gl(1.0,1.35,(X/.255)**2+((Y-6.615)/.070)**2); m=m*usta; pw=np.maximum(m*0,gl(-.02,.06,6.885-.05*X-.62*np.maximum(X-.13,0)-Y)*gl(6.655-.55*np.maximum(X-.10,0),6.68-.60*np.maximum(X-.08,0),Y)*gl(.47,.28,X)*gl(.4,.7,Z)*(.8+.2*gl(.0,.06,X))*1.25); m=np.maximum(m,pw*usta)
    Tz=.42+.95*np.maximum(6.74-Y,0); m*=np.where(Y<6.95,gl(-.20,.14,Z-Tz+3*np.maximum(Y-6.74,0)),1); m*=1-.55*gl(.05,.0,np.abs(X-.19))*gl(6.44,6.50,Y)*gl(6.60,6.54,Y); return m,pw
def broda(g,rng,dl=(.006,.016,.010),N=24000,gr=.00016,K=10,siwe=.05,skret=.0010,gora=0.,kat=1.,szyja=0.,odst=.16):
    pol,brd,was=dl; 
    q,v0=g.losuj(N,lambda q,v:maska_brody(v,gora,szyja)[0]**1.15*(g.ucho(q)>.006),rng); m,pw=maska_brody(v0,gora,szyja); X,Y,Z=v0.T; ax=np.abs(X); sx=np.sign(X); w=pw>.25; nz=g.norm(q)[:,2]; pod=gl(-.15,-.80,nz)
    d=np.stack([sx*(.10+.30*gl(.3,.7,ax)),-.42*np.ones(N)*gl(.75,.2,ax)-.10,-1.*np.ones(N)],1); d[:,0]*=1-.6*gl(.25,.0,ax); d=nrm(d)*(1-pod[:,None])+nrm(np.stack([sx*.05,-.45+0*X,-.75+0*X],1))*pod[:,None]; dw=np.stack([sx*(.35+1.1*gl(.0,.30,ax)),-.25+0*X,-.80+.10*gl(0,.3,ax)],1); d=np.where(w[:,None],nrm(dw),nrm(d)); d+=rng.normal(size=(N,3))*.16
    n=g.norm(q); d=nrm(d); t=nrm(d-n*np.minimum((d*n).sum(1,keepdims=True),.25)); L=pol+(brd-pol)*np.maximum(gl(.52,.12,ax)*gl(6.62,6.40,Y),.42*gl(6.95,6.60,Y))*(1-.55*pod); L=np.where(w,was*(.75+.25*gl(.0,.25,ax)),L)*(.30+.70*gl(.05,.75,m))*rng.uniform(.45,1.12,N); ka=np.where(w,26,30+14*gl(6.5,6.25,Y))*kat*rng.uniform(.6,1.3,N); d0=unies(t,n,ka)
    s=np.linspace(0,1,K)[None,:,None]; l=L[:,None,None]; cel=nrm(t*.9+np.array([0,-.10,-.35])); p=q[:,None]+(d0[:,None]*(s-.42*s*s)+cel[:,None]*(.42*s*s))*l; kA=mapa_kep(q,1500,rng); sr=p[kA]; p=p+(sr-p)*(gl(.2,1,s)*.22); b=nrm(np.cross(d0,rng.normal(size=(N,3)))); c=np.cross(nrm(d0),b); f=s[...,0]*l[...,0]/.0075*6.283*rng.uniform(.6,1.4,(N,1))+rng.random((N,1))*6.28; am=skret*gl(0,.5,s[...,0])*gl(.003,.014,L)[:,None]*rng.uniform(.3,1.2,(N,1)); p=p+b[:,None]*(am*np.sin(f))[...,None]+c[:,None]*(am*np.cos(f))[...,None]; p[:,0]=q-n*.0006; p=zderz(g,p,.0006,ramp=.002); kol=kolumny(N,rng,kA,(.35,1.)); si=rng.random(N)<siwe; kol[:,2]=np.where(si,1.,kol[:,2]*.75); kol[:,1]=np.where(si,1.,kol[:,1]*.8); return [zest(p,kol,gr,'broda',siwe=si,waga=.8)]
def zarost(g,rng,N=11000,L=(.0008,.0026),gr=.00013,siwe=.5,gora=0.): # krotki zarost
    q,v0=g.losuj(N,lambda q,v:maska_brody(v,gora)[0],rng); X=v0[:,0]; sx=np.sign(X); d=np.stack([sx*.25,-.3+0*X,-1+0*X],1)+rng.normal(size=(N,3))*.25; t,n=styczna(g,q,d); d0=unies(t,n,rng.uniform(22,55,N)); K=5; s=np.linspace(0,1,K); l=rng.uniform(*L,N); p=q[:,None]-n[:,None]*.0003+d0[:,None]*(s*l[:,None])[...,None]; p[...,2]-=s**2*l[:,None]*.15; kol=kolumny(N,rng); si=rng.random(N)<siwe; kol[:,1:3]=np.where(si[:,None],1.,kol[:,1:3]*.7); return [zest(p,kol,gr,'broda',siwe=si,waga=.6)]
# ------------------------------------------------------------------ grzywka
def grzywka_(g,rng,N=9000,szer=36,glab=20,zc=.016,bok=0.,rzadka=0.,K=16,lukh=.016,kepek=90,nier=1.):
    C=g.C; oz=g.oko[2]; m=lambda q,v:(np.abs(g.az(q))<szer*(1-.45*rng.random(len(q))**2.2))*gl(-1.5,4,g.nad(q))*(g.nad(q)<glab)*(q[:,1]<C[1]-.01)*1.
    G=500; gq,_=g.losuj(G,m,rng); d=np.stack([gq[:,0]*4.5+bok,-1+0*gq[:,0],-.35+0*gq[:,0]],1); t,n=styczna(g,gq,d); d0=unies(t,n,24+10*rng.random(G)); lay=gl(-1,glab,g.nad(gq)); gp=symuluj(g,gq,d0,.13,K+8,.0025+.0080*lay+.003*rng.random(G),sztyw=.02,koren=.80,it=110,dodatek=lambda p:p+(np.array([1,0,0])*(bok*.0010+gq[:,:1]*.007)[:,:,None])*gl(.05,.4,np.arange(p.shape[1])/p.shape[1])[None,:,None])
    zk=oz+zc+lukh*-gl(.014,.052,np.abs(gq[:,0]))*(.4+1.2*rng.random(G))+rng.normal(size=G)*.0045; gp=utnij(gp,np.maximum(do_z(gp,zk),.03),K,1.2); q,_=g.losuj(N,m,rng); p,_=interpoluj(q,gq,gp); kA=mapa_kep(q,kepek,rng); lk=np.random.default_rng(5).random((N,3))[kA]; p=utnij(p,dlug(p)[:,-1]*(1.05-(.34+.10*nier)*rng.random(N)**1.6)*(.95+.10*lk[:,0]-.10*nier*lk[:,0]**2.5),K); sk=np.linspace(0,1,K); p[...,0]+=((lk[:,1:2]-.5)*.013+rng.normal(size=(N,1))*.0012)*nier*sk[None]**2; kB=mapa_kep(q,kepek*6,rng)
    r=wezly_wlosow(q,p,kA,kB,rng,A=dict(Factor=.38+.35*rzadka,Shape=.5,Tip_Spread=.004),B_=dict(Factor=.6,Shape=.3,Tip_Spread=.001),szum=[dict(Distance=.0035,Shape=.6,Scale=22.,Scale_along_Curve=1.,Offset_per_Curve=.03,Cumulative_Offset=False)],puch=dict(Distance=.0006,Shape=.5,Cumulative_Offset=False)); r=zderz(g,r,.0012); kol=kolumny(N,rng,kA); return [zest(r,kol*[1,1,1,.8],.00020,'linia' if rzadka>.5 else '')]
# ------------------------------------------------------------------ wlosy zaczesane do punktu (kok, kucyk, warkocz)
def zaczesane(g,rng,el=48,bokx=0.,N=44000,K=20,luz=1.,kepek=420,gr=.00024,karb=0.,promien=.012,kosmyki=True,nas=.0):
    C=g.C; Td=nrm(np.array([bokx,math.cos(math.radians(el)),math.sin(math.radians(el))])); b=BVHTree.FromPolygons([tuple(x) for x in g.v],g.f); h=b.ray_cast(Vector(C+Td*.5),-Vector(Td),.6); T=np.array(h[0]); 
    q,_=g.losuj(N,lambda q,v:gl(-2.2,6,g.nad(q)+rng.normal(size=len(q))*1.2)*(g.ucho(q)>.006),rng); kA=mapa_kep(q,kepek,rng); kB=mapa_kep(q,kepek*7,rng); cr=np.random.default_rng(12).random((N,5))[kA]; sr=q[kA]; u=g.nad(q); hl=gl(-1,14,u); kie=nrm(nrm(q-C)*.55+nrm(sr-C)*.45); e1=nrm(np.cross(Td,[1.,0,0])); e2=np.cross(Td,e1); a=np.arctan2(kie@e2,kie@e1); rr=promien*np.sqrt(rng.random(N)); cel=T+Td*.004+(e1*np.cos(a)[:,None]+e2*np.sin(a)[:,None])*rr[:,None]
    odst=(cr[:,0]<.10)*(.4+.6*cr[:,3])*.010*luz; lay=(.35*rng.random(N)+.65*cr[:,1]); p=np.zeros((N,K,3)); p[:,0]=q
    for k in range(1,K):
        x=p[:,k-1]; s=k/(K-1); r=cel-x; rl=np.linalg.norm(r,axis=1,keepdims=True); n=g.norm(x); d=r/np.maximum(rl,1e-6); d=nrm(d+np.array([0,0,-.10*luz])*(1-s)); t=nrm(d-n*np.minimum((d*n).sum(1,keepdims=True),0)-n*(d*n).sum(1,keepdims=True)*(1-s)*.6); y=x+t*rl/(K-k)*(1.0+.10*(1-s)); of=.0008+hl*(.0022+.0095*lay*luz*math.sin(math.pi*min(1,s*1.02))**.7+.0025*luz*np.sin(cr[:,2]*6.28+5*s))+odst*math.sin(math.pi*s); of=np.maximum(of*(1-gl(.82,1,s)*.6),.0006); sd=g.odl(y); y=y+g.norm(y)*((of-sd)*np.where(sd>of,.92,1.))[:,None]; p[:,k]=y
    p[:,-1]=cel
    for _ in range(3): p[:,1:-1]=p[:,1:-1]*.5+(p[:,:-2]+p[:,2:])*.25
    r=wezly_wlosow(q,p,kA,kB,rng,A=dict(Factor=.20+.22*luz,Shape=.0),B_=dict(Factor=.55,Shape=.1,Tip_Spread=.001),szum=[dict(Distance=.0022*luz+.0006,Shape=.3,Scale=20.,Scale_along_Curve=1.3,Offset_per_Curve=.02,Cumulative_Offset=False)],puch=dict(Distance=.0006,Shape=.3,Cumulative_Offset=False)); 
    r=p+(r-p)*gl(-.004,.040,dlug(p))[...,None]
    if karb: s=dlug(r); b_=nrm(np.cross(np.gradient(r,axis=1),g.norm(r))); r=r+b_*(karb*np.sin(s/.0085*6.28+cr[:,2:3]*6+rng.normal(size=(N,1))*.5)*gl(0,.02,s))[...,None]+g.norm(r)*(karb*.7*np.cos(s/.0085*6.28+cr[:,2:3]*6)*gl(0,.02,s))[...,None]
    r=zderz(g,r,.0008); kol=kolumny(N,rng,kA); lin=u<rng.uniform(2,15,N); Z=[zest(r[~lin],kol[~lin],gr),zest(krotko(r[lin]),kol[lin]*[1,1,1,.6],.00021,'linia')]; x,i=dziury(q,r,g,kA,int(700*(.4+.6*luz)),rng,.1,.007+.006*luz); Z.append(zest(zderz(g,x),kol[i]*[1,1,1,.4],.00022,'luzne')); pole=lambda q:nrm(nrm(cel.mean(0)-q)*.6+np.array([0,0,-.25])); Z.append(meszek(g,rng,pole,1400 if luz>.4 else 900,(.010,.036) if luz>.4 else (.006,.016)))
    return Z,T,Td,e1,e2
def kosmyki_(g,rng,pasma,K=22,gr=.00020):               # luzne pasma przy twarzy i na karku: (azymut,dlugosc,ile,fala,strona)
    Z=[]; C=g.C
    for az,L,n,fala,sg in pasma:
        n=int(n*3.2)
        a0=np.radians(az); m=lambda q,v:(np.abs(g.az(q)-sg*az)<8)*(g.nad(q)>-1.5)*(g.nad(q)<10)*(g.ucho(q)>.006)*1.; q,_=g.losuj(n,m,rng); przd=abs(az)<100; d=np.stack([sg*(.75 if przd else .15)+0*q[:,0],(-.40 if przd else .8)+0*q[:,0],-.25+0*q[:,0]],1); t,nn=styczna(g,q,d); d0=unies(t,nn,38+rng.normal(size=n)*4); c=q.mean(0); qq=q*.55+c*.45; xm=.062+.012*rng.random()
        def f(p):
            if przd: sd=np.maximum(xm-sg*p[...,0],0)*gl(g.oko[2]+.05,g.oko[2]+.02,p[...,2]); p[...,0]+=sg*sd*.5
            return p
        p=symuluj(g,q,d0,L*rng.uniform(.70,1.05,n),K,.006+.004*rng.random(n),sztyw=.03,koren=.88,it=120,dodatek=f); s=dlug(p); fz=rng.random()*6.28; dl=.055+.02*rng.random(); nl=max(2,n//34); kl_=np.argmin(((q[:,None]-q[rng.choice(n,nl,replace=False)][None])**2).sum(-1),1); m_=np.stack([p[kl_==j].mean(0) for j in range(nl)])[kl_]; p=p+(m_-p)*(gl(.0,.07,s)*(.62-.25*gl(.10,.2,s)))[...,None]; fz=(rng.random(nl)*2.2+fz)[kl_][:,None]; dl=(dl*rng.uniform(1.15,1.9,nl))[kl_][:,None]; fala=fala*rng.uniform(.35,.95,nl)[kl_][:,None]; b=np.array([.5*sg,.8,0.]); b2=np.array([.8*sg,-.5,0]); w=fala*gl(.015,.09,s); ph=s/dl*6.28+fz+rng.normal(size=(n,1))*.22; p=p+b*(w*np.sin(ph))[...,None]+b2*(w*.8*np.cos(ph))[...,None]+(rng.normal(size=(n,1,3))*.0035)*gl(.02,.14,s)[...,None]; p[:,0]=q; p=zderz(g,p,.0010); Z.append(zest(p,kolumny(n,rng)*[1,.7,1,.8],gr,'pasma',gl(g.kark[2]+.02,g.kark[2]-.08,p[...,2])*.7))
    return Z
def gumka(T,Td,e1,e2,rng,R=.0135,sz=.006,n=420): th=np.linspace(0,1,12); fi=rng.random(n)*6.28; p=T+(e1*np.cos(fi[:,None]+th*2.2)[...,None]+e2*np.sin(fi[:,None]+th*2.2)[...,None])*R+Td*rng.uniform(-sz,sz,(n,1,1)); return zest(p,np.stack([np.ones(n),np.zeros(n),np.zeros(n),rng.random(n)],1),.0010,'gumka')
def kok(g,rng,el=50,R=.030,nb=26,N=26000,K=26,luz=1.,pasma=(),**k):
    Z,T,Td,e1,e2=zaczesane(g,rng,el,luz=luz,**k); c0=T+Td*(R*.80); ci=rng.integers(0,nb,N); cr=np.random.default_rng(21).random((nb,10)); s=np.linspace(0,1,K)[None]
    # pukle zwiniete w luzny kok: kazda to skrecony pas nawiniety pod innym katem
    f0=(cr[ci,0]*6.283)[:,None]; f=f0+s*(3.0+2.6*cr[ci,1])[:,None]*np.where(cr[ci,9]<.8,1,-1)[:,None]; til=((cr[ci,2]-.5)*1.5)[:,None]; tif=(cr[ci,3]*6.283)[:,None]; RR=(R*(.62+.50*cr[ci,4]))[:,None]*(1+.10*np.sin(f*2+cr[ci,5][:,None]*6)); h=((cr[ci,6]-.45)*R*1.15)[:,None]+RR*np.sin(til)*np.sin(f-tif)*.6; os_=c0+e1*(RR*np.cos(f))[...,None]+e2*(RR*np.sin(f))[...,None]+Td*h[...,None]
    tg=nrm(np.gradient(os_,axis=1)); rad=nrm(os_-c0); b=np.cross(tg,rad); fi=rng.random(N)[:,None]*6.283+s*(2.5+3*cr[ci,7])[:,None]; ra=(np.sqrt(rng.random(N))*(.0058+.0040*cr[ci,8]))[:,None]*(.55+.45*np.sin(np.pi*np.clip(s*1.0,0,1)))*1.25; p=os_+rad*(ra*np.cos(fi))[...,None]*.75+b*(ra*np.sin(fi)*1.25)[...,None]; p+=(rng.normal(size=(N,1,3))*.0011)*np.sin(np.pi*s)[...,None]; kol=kolumny(N,rng,ci); Z.append(zest(p,kol,.00025))
    n=360; i=rng.choice(N,n); x=p[i][:,::2].copy(); u=np.linspace(0,1,x.shape[1]); d=nrm(x[:,-1]-c0+rng.normal(size=(n,3))*.025); x+=d[:,None]*(u**2*rng.uniform(.004,.032,(n,1)))[...,None]; x[...,2]-=u**2*.006; Z.append(zest(x,kol[i]*[1,1,1,.4],.00024,'luzne')); return Z+kosmyki_(g,rng,pasma)
def ogon(g,rng,T,Td,L,N=23000,K=30,nb=70,fala=(.006,.10),grub=.021,cel=None,wt=(.02,-.10),it=170):
    G=nb; a=rng.random(G)*6.283; ra=np.sqrt(rng.random(G)); e1=nrm(np.cross(Td,[1.,.01,0])); e2=np.cross(Td,e1); q=T+Td*.007+(e1*np.cos(a)[:,None]+e2*np.sin(a)[:,None])*(ra*.009)[:,None]; d0=nrm(Td*.95+(e1*np.cos(a)[:,None]+e2*np.sin(a)[:,None])*(ra*.42)[:,None]+np.array([0,0,.12])); Lg=L*rng.uniform(.80,1.06,G)
    def f(p):
        c=p.mean(0,keepdims=True); p+=(c-p)*.012
        if cel is not None: w=gl(.12,.5,np.arange(p.shape[1])/p.shape[1])[None,:,None]; z=gl(g.kark[2]+.05,g.kark[2]-.03,p[...,2:3]); p+=(np.array(cel)-p)*np.array([1,1,0])*.05*z*w
        return p
    gp=symuluj(g,q,d0,Lg,K,.004+.012*rng.random(G),sztyw=.015,koren=.90,it=it,dodatek=f,ramp=.02); ci=rng.integers(0,G,N); s=np.linspace(0,1,K)[None]; pr=np.interp(s,[0,.06,.25,.65,1],[.22,.50,1,1.05,.70]); c=gp.mean(0,keepdims=True); fi=rng.random(N)*6.283; r=np.sqrt(rng.random(N)); tg=nrm(np.gradient(gp,axis=1)); b=nrm(np.cross(tg,np.array([.9,.3,.1]))); b2=np.cross(tg,b); of=(b[ci]*np.cos(fi)[:,None,None]+b2[ci]*np.sin(fi)[:,None,None])*(r[:,None]*pr*grub*.42)[...,None]; dl=(1-.30*rng.random(N)**2.5); p=c+(gp[ci]-c)*1.0+of
    cr=np.random.default_rng(5).random((G,5))[ci]; sl=dlug(p); A,dlf=fala; ph=sl/dlf*6.283*(.9+.2*cr[:,:1])+cr[:,1:2]*2.4+rng.normal(size=(N,1))*.25; am=A*gl(.03,.14,sl)*(.6+.8*cr[:,2:3]); p=p+b[ci]*(am*np.sin(ph))[...,None]+b2[ci]*(am*np.cos(ph))[...,None]; p=utnij(p,dlug(p)[:,-1]*dl,K,1.1); kA=mapa_kep(p[:,K//2],160,rng); m=p[kA]; p=p+(m-p)*(gl(.35,1,s)*.35)[...,None]; p=zderz(g,p,.002,ramp=.01); w=gl(g.kark[2]+wt[0],g.kark[2]+wt[1],p[...,2])*.75; kol=kolumny(N,rng,kA); Z=[zest(p,kol,.00025,'',w)]; x,i=dziury(p[:,0],p,g,kA,420,rng,.15,.013); Z.append(zest(x,kol[i]*[1,1,1,.4],.00024,'luzne',w[i])); return Z
def kucyk(g,rng,el=34,L=.30,luz=.7,fala=(.008,.12),pasma=(),grub=.034,**k):
    Z,T,Td,e1,e2=zaczesane(g,rng,el,luz=luz,**k); return Z+ogon(g,rng,T,Td,L,fala=fala,grub=grub)+[gumka(T+Td*.007,Td,e1,e2,rng)]+kosmyki_(g,rng,pasma)
def warkocz(g,rng,el=-6,L=.34,luz=.9,pasma=(),strona=1,N=23000,R=.0135,**k):
    Z,T,Td,e1,e2=zaczesane(g,rng,el,bokx=strona*.35,luz=luz,**k); K0=60; q=(T+Td*.008)[None]; cel=(strona*.088,g.kark[1]-.085)
    def f(p): z=gl(g.kark[2]+.055,g.kark[2]-.01,p[...,2:3]); p[...,:2]+=(np.array(cel)-p[...,:2])*.10*z; return p
    c=symuluj(g,q,nrm(Td*.6+np.array([strona*.5,-.2,-.5]))[None],L,K0,.016,sztyw=.03,koren=.8,it=260,dodatek=f,ramp=.03)[0]; 
    for _ in range(6): c[1:-1]=c[1:-1]*.5+(c[:-2]+c[2:])*.25
    tg=nrm(np.gradient(c,axis=0)); n=g.norm(c); n=nrm(n-tg*(n*tg).sum(1,keepdims=True)); 
    for _ in range(8): n[1:-1]=nrm(n[1:-1]*.5+(n[:-2]+n[2:])*.25)
    b=np.cross(tg,n); K=44; ce=.86; l=dlug(c[None])[0]; na=lambda A,s:np.stack([np.interp(s,l,A[:,j]) for j in range(3)],-1); ci=rng.integers(0,3,N); s=(np.linspace(0,1,K)[None]*ce*np.where(rng.random(N)<.12,rng.uniform(.35,1,N),1)[:,None])*l[-1]; ph=s/.050*6.283/1.0+ci[:,None]*2.0944; pr=np.interp(s/l[-1],[0,.05,.4,.86],[.62,1,.92,.62]); sx=np.sin(ph)*R*pr; sn=np.sin(2*ph)*R*.52*pr; fi=(rng.random(N)*6.283)[:,None]+s/.09*6.28; ra=(np.sqrt(rng.random(N))*R*.62)[:,None]*pr; C_=na(c,s); B_=na(b,s); N_=na(n,s); p=C_+B_*(sx+ra*np.cos(fi)*.80)[...,None]+N_*(sn+ra*np.sin(fi)*.85)[...,None]+(rng.normal(size=(N,1,3))*.0007); wf=lambda p:gl(g.kark[2]+.03,g.kark[2]-.06,p[...,2])*.85; kol=kolumny(N,rng,ci*40+(fi[:,0]*3).astype(int)); Z.append(zest(p,kol,.00025,'',wf(p)))
    ko=na(c,np.array([ce*l[-1]]))[0]; ti=na(tg,np.array([ce*l[-1]]))[0]; m=2600; a=rng.random(m)*6.283; r=np.sqrt(rng.random(m)); bb=na(b,np.array([ce*l[-1]]))[0]; nn=na(n,np.array([ce*l[-1]]))[0]; o=bb*np.cos(a)[:,None]+nn*np.sin(a)[:,None]; u=np.linspace(0,1,14)[None]; L2=rng.uniform(.030,.062,m)[:,None]; x=ko+ti*(u*L2)[...,None]+o[:,None]*((.35+.9*np.sin(np.pi*np.minimum(u*1.0,.62)))*(r*.0095)[:,None])[...,None]; x[...,2]-=u**2*.004; Z.append(zest(x,kolumny(m,rng),.00032,'',wf(x))); Z.append(gumka(ko,ti,bb,nn,rng,.0088,.005,300)); Z[-1]['wt'][:]=wf(ko[None])[0]
    x,i=dziury(p[:,0],p,g,ci,420,rng,.05,.010); Z.append(zest(x,kol[i]*[1,1,1,.4],.00022,'luzne',wf(x))); return Z+kosmyki_(g,rng,pasma)
# ------------------------------------------------------------------ wlosy afro
def spirala(q,d,L,rng,ci,cr,K,r=.0040,skok=.0155):
    n=len(q); s=np.linspace(0,1,K)[None]; b1=nrm(np.cross(d,[.31,.2,.9])); b2=np.cross(d,b1); f=cr[ci,4][:,None]*6.28+rng.normal(size=(n,1))*.30+s*(L/skok*(.8+.4*cr[ci,5]))[:,None]*6.283; R=r*gl(.0,.012,s*L[:,None])*(.75+.5*rng.random(n))[:,None]; return q[:,None]+d[:,None]*(L[:,None]*s)[...,None]+b1[:,None]*(R*np.cos(f))[...,None]+b2[:,None]*(R*np.sin(f))[...,None]
def afro(g,rng,R=.150,N=30000,K=40,sr=(0,.022,.040),ciecie=1.):
    C=g.C+np.array(sr); q,_=g.losuj(N,lambda q,v:gl(-2.5,6,g.nad(q)+rng.normal(size=len(q)))*(g.ucho(q)>.004),rng); ci=np.unique(mapa_kep(q,1500,rng),return_inverse=True)[1]; cr=np.random.default_rng(2).random((ci.max()+1,6)); ec=np.zeros((ci.max()+1,3)); np.add.at(ec,ci,q); ec/=np.bincount(ci)[:,None]; kier=nrm(ec-C); kier=nrm(kier+(cr[:,:3]-.5)*.36); e=g.norm(q); d=nrm(e*.25+kier[ci]*.85+rng.normal(size=(N,3))*.07)
    oc=q-C; bq=(oc*d).sum(1); RR=R*(1+.05*(cr[ci,3]-.5)+.03*np.sin(kier[ci]@np.array([7.,5,9]))); L=-bq+np.sqrt(np.maximum(bq**2-(oc**2).sum(1)+RR**2,1e-6)); L=np.clip(L,.012,.13)*rng.uniform(.62,1.0,N)*(.35+.65*gl(-2,16,g.nad(q)))*np.where(rng.random(N)<.05,1.12,1); p=spirala(q,d,L,rng,ci,cr,K); sag=np.linspace(0,1,K)**2; p[...,2]-=sag*L[:,None]*.10; p=zderz(g,p,.0008); kol=kolumny(N,rng,ci,(.45,1)); u=g.nad(q); lin=u<rng.uniform(0,4,N); return [zest(p[~lin],kol[~lin],.00025),zest(p[lin],kol[lin]*[1,1,1,.7],.00026,'linia'),meszek(g,rng,lambda q:np.array([0,.6,.6])+0*q,900,(.004,.011))]
def pufek(g,rng,el=62,R=.066,N=23000,K=40,**k):
    Z,T,Td,e1,e2=zaczesane(g,rng,el,luz=.12,karb=.0011,kepek=700,**k); c0=T+Td*(R*.72); nc=1100; cr=np.random.default_rng(4).random((nc,6)); ki=nrm(np.random.default_rng(3).normal(size=(nc,3))); ki=ki[(ki@Td)>-.55]; nc=len(ki); ci=rng.integers(0,nc,N); d=nrm(ki[ci]+rng.normal(size=(N,3))*.10); q=T+Td*.010+d*.010; oc=q-c0; bq=(oc*d).sum(1); RR=R*(.94+.14*cr[ci,3]); L=(-bq+np.sqrt(np.maximum(bq**2-(oc**2).sum(1)+RR**2,1e-6)))*rng.uniform(.6,1.02,N); p=spirala(q,d,L,rng,ci,cr,K,.0042); p=zderz(g,p,.002); Z+=[zest(p,kolumny(N,rng,ci,(.45,1)),.00025),gumka(T+Td*.006,Td,e1,e2,rng,.017,.005)]; return Z
