exec(open('D:/gra/groomer_prace/C/blender/latki.py',encoding='utf-8').read().split('# ---- baza')[0])
zm('ludzie_wlosy.py',
("def el_nad(p): d=nrm(p-Ce); a,e=az_el(d); return np.degrees(e)-lin(a),a,np.degrees(e)","""fz_=rng.uniform(0,6.28,4); nier=lambda a:1.5*np.sin(a*6+fz_[0])+1.1*np.sin(a*13+fz_[1])+.7*np.sin(a*29+fz_[2])+(1.6*np.exp(-(a/.10)**2) if not M_ else 0)
    def el_nad(p): d=nrm(p-Ce); a,e=az_el(d); return np.degrees(e)-lin(a)+nier(a),a,np.degrees(e)"""),
("return (u>rng.uniform(-3,6,len(q)))","return (u>-3.5+13*rng.random(len(q))**1.7)"),
("def zaczes(n,K,Td,obj,ziew=.012):","def zaczes(n,K,Td,obj,ziew=.012,luz=1.):"),
("hl*(.0025+.0105*lay+obj*(cr[ci,0]-.3))","hl*(.0030+.0125*lay*luz+obj*(cr[ci,0]-.3)+.0045*luz*np.sin(cr[ci,2]*6.28+3))"),
("a=np.stack([lay*(.4+.6*hl[:,0]),cr[ci,0],np.clip(cr[ci,3]*.6+rng.random(n)*.4,0,1),rng.random(n)*(.15+.85*hl[:,0])],1); return p,a","a=np.stack([1-(1-lay)*hl[:,0],cr[ci,0],np.clip(cr[ci,3]*.45+rng.random(n)*.55,0,1),rng.random(n)*(.10+.90*hl[:,0])],1); return p,a"),
("    def luzne(","""    def meszek(n,kier_f,L=.030,gr=.00034):              # krotkie, cienkie wloski na linii czola i karku
        q=losuj(n,lambda q:(lambda u,a,e:(u>-4.5)&(u<3.5)&(np.linalg.norm(q-Ce,axis=1)-prom(nrm(q-Ce))<.012)&np.array([kdu.find(Vector(x))[2]>.006 for x in q]))(*el_nad(q))); e=nrm(q-Ce); d=kier_f(q)+rng.normal(size=(n,3))*.42; d-=e*(d*e).sum(1,keepdims=True); d=nrm(d); K=7; s=np.linspace(0,1,K)[None,:,None]; l=(L*rng.uniform(.35,1.1,n))[:,None,None]; p=q[:,None]+(d[:,None]*s+e[:,None]*(.32*s-.22*s*s))*l; dd=nrm(p-Ce); r=np.maximum(np.linalg.norm(p-Ce,axis=2),prom(dd)+.0004); p=Ce+dd*r[...,None]; p[:,0]=q; add(p,np.zeros((n,K)),np.stack([np.ones(n),rng.random(n),rng.random(n)*.8,rng.random(n)*.5],1),gr)
    def pasmo(n,kl,sz,K=22,gr=.00046,krec=.0,jas=.7,boki=(1,)):   # pasmo wzdluz krzywej kl=[(azymut,elewacja,odsuniecie)...] (stopnie,m); sz=profil szerokosci (m)
        kl=np.array(kl,float); t=np.linspace(0,1,K); m=len(kl)-1; Q=np.concatenate([[2*kl[0]-kl[1]],kl,[2*kl[-1]-kl[-2]]]); u=t*m; i=np.minimum(u.astype(int),m-1); f=(u-i)[:,None]; A_,B_,C_,D_=Q[i],Q[i+1],Q[i+2],Q[i+3]; g=.5*(2*B_+(-A_+C_)*f+(2*A_-5*B_+4*C_-D_)*f*f+(-A_+3*B_-3*C_+D_)*f**3); S=np.interp(t,np.linspace(0,1,len(sz)),sz)
        for bk in boki:
            d=kier(np.radians(g[:,0])*bk,np.radians(g[:,1])); os_=Ce+d*(prom(d)+g[:,2])[:,None]; tg=nrm(np.gradient(os_,axis=0)); b=nrm(np.cross(tg,d)); o1=rng.normal(size=n)*.45+rng.uniform(-.7,.7,n); o2=rng.normal(size=n)*.35; fz=rng.random(n)*6.28; ln=rng.uniform(.72,1.0,n); tt=t[None]*ln[:,None]; nap=lambda A:np.stack([np.interp(tt,t,A[:,j]) for j in range(3)],-1); SS=np.interp(tt,t,S); w=krec*np.sin(tt*7+fz[:,None]*.25)*tt; p=nap(os_)+nap(b)*((o1[:,None]+.18*np.sin(tt*6+fz[:,None]))*SS+w)[...,None]+nap(d)*(o2[:,None]*SS*.5+w*.5)[...,None]
            dd=nrm(p-Ce); r=np.linalg.norm(p-Ce,axis=2); _,ee=az_el(dd); r=np.where(ee>-1.0,np.maximum(r,prom(dd)+.0008),r); p=Ce+dd*r[...,None]; add(p,np.zeros((n,K)),np.stack([np.ones(n)*.95,rng.random(n),np.clip(jas+rng.normal(size=n)*.2,0,1),rng.random(n)*.8],1),gr)
    def luzne("""),
("n=11000; K=14; p,a=zaczes(n,K,Td,.004); add(p,np.zeros((n,K)),a,.00105)","n=17000; K=18; p,a=zaczes(n,K,Td,.005,luz=1.25 if st=='kok' else .9); add(p,np.zeros((n,K)),a,.00078); meszek(900,lambda q:nrm(Ce+Td*.1-q)+np.array([0,0,.2]))"),
("n=5200; K=18; nb=46;","n=9000; K=20; nb=34;"),
("rng.normal(size=n)*.0010)[:,None]*H*(1+.13*","rng.normal(size=n)*.0016)[:,None]*H*(1+.20*"),
("a=np.stack([.55+.45*gl(.0,.022,np.abs(z).mean(1)+.006),cr[ci,1],cr[ci,3]*.7+rng.random(n)*.3,rng.random(n)],1); add(p,np.zeros((n,K)),a,.00105)","a=np.stack([np.clip(.35+.65*gl(.008,.019,r.mean(1)/H),0,1),cr[ci,1],cr[ci,3]*.5+rng.random(n)*.5,rng.random(n)],1); add(p,np.zeros((n,K)),a,.00080)"),
("add(luzne(q,rng.uniform(.03,.075,n),K,d,.16,.004),","add(luzne(q,rng.uniform(.02,.055,n),K,d,.22,.004),"),
("rng.random(n)*.3],1),.0006)","rng.random(n)*.3],1),.00042)"),
("n=5200; K=20; nb=70;","n=8000; K=24; nb=60;"),
(",rng.random(n)],1),.00115)\n            th=",",rng.random(n)],1),.00078)\n            th="),
)
s=open(D+'ludzie_wlosy.py',encoding='utf-8').read(); i=s.index("        s_=lambda q:np.sign(q[:,0:1]); kos(150,"); j=s.index("    elif st=='dlugie':")
s=s[:i]+"""        s_=lambda q:np.sign(q[:,0:1])
        if st=='kok':
            pasmo(150,[(24,37,.002),(36,33,.013),(52,20,.019),(64,2,.016),(71,-18,.012),(74,-37,.012)],[.0022,.0075,.0095,.0080,.0055,.0030],krec=.006,boki=(1,)); pasmo(120,[(30,36,.002),(43,30,.011),(58,14,.015),(69,-6,.011),(76,-27,.010),(77,-42,.012)],[.0020,.0060,.0080,.0070,.0050,.0025],krec=.006,boki=(-1,))
            pasmo(55,[(14,36,.002),(30,34,.016),(48,22,.024),(60,4,.022),(66,-12,.018)],[.0015,.0045,.0070,.0070,.0050],krec=.007,gr=.0004,boki=(1,-1)); pasmo(60,[(66,14,.001),(74,2,.006),(78,-14,.007),(80,-30,.008),(79,-42,.010)],[.0012,.0030,.0040,.0035,.0020],krec=.005,gr=.0004,boki=(1,-1)); pasmo(45,[(150,-26,.002),(152,-38,.010),(150,-50,.016)],[.0040,.0070,.0050],K=14,krec=.005,gr=.0004,boki=(1,-1)); pasmo(40,[(172,-27,.002),(170,-38,.011),(166,-48,.018)],[.0040,.0070,.0050],K=14,krec=.005,gr=.0004,boki=(1,-1))
        else:
            pasmo(60,[(34,35,.002),(48,28,.010),(62,10,.013),(72,-10,.009),(77,-30,.009)],[.0015,.0050,.0060,.0050,.0025],krec=.005,gr=.0004,boki=(1,-1)); pasmo(40,[(160,-27,.002),(160,-38,.010),(157,-48,.016)],[.0040,.0070,.0050],K=14,krec=.005,gr=.0004,boki=(1,-1))
"""+s[j:]
# ---- dlugie: drobniejsze, miekkie, bez sznurkow
def z(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
z("n=12500; K=20; px=O.get('przedz',.02); q=losuj(n,m_sk); ci,cs=pukle(q,420); cr=rng.random((420,5));","n=19000; K=26; px=O.get('przedz',.02); q=losuj(n,m_sk); px=px+.004*np.sin(q[:,1]*90); ci,cs=pukle(q,420); cr=rng.random((420,5));")
z("ds=nrm(d0(q)*.45+d0(cs)[ci]*.55);","px0=px; csq=cs[ci].copy(); csq[:,0]=np.where(q[:,0]>px0,np.maximum(csq[:,0],px0+.002),np.minimum(csq[:,0],px0-.002)); ds=nrm(d0(q)*.45+d0(csq)*.55);")
z("zk=zc+(cr[ci,0]-.5)*.028+rng.normal(size=n)*.006+","zk=zc+(cr[ci,0]-.5)*.030+np.abs(rng.normal(size=n))*.022*min(1,O['dl']/.1)-.012+")
z("p=p+(sr[ci]-p)*(gl(.15,1,s)*.55)[None,:,None]*ok_[...,None]","p=p+(sr[ci]-p)*(gl(.10,.6,s)*.30*(1-.75*gl(.75,1,s)))[None,:,None]*ok_[...,None]")
z("rng.normal(size=(n,1,3))*.0016*s[None,:,None]","rng.normal(size=(n,1,3))*np.array([.0032,.0032,0])*gl(.2,1,s)[None,:,None]+(np.sin(s[None]*9+rng.random((n,1))*6.28)*.0014*gl(.2,.7,s))[...,None]*r_")
z("wt=gl(C.st('neck')[2]+.05*H,","for _ in range(3): p[:,1:-1]=p[:,1:-1]*.5+(p[:,:-2]+p[:,2:])*.25\n        wt=gl(C.st('neck')[2]+.05*H,")
z("np.stack([lay,cr[ci,3],cr[ci,4]*.6+rng.random(n)*.4,rng.random(n)],1),.00115)","np.stack([1-(1-lay)*gl(-1,9,el_nad(q)[0]),cr[ci,3],cr[ci,4]*.4+rng.random(n)*.6,rng.random(n)],1),.00074); meszek(700,lambda q:d0(q)*1.2)")
z("n=11500; K=7; q=losuj","n=17000; K=8; q=losuj"); z("rng.random(n)*.4,rng.random(n)],1),.0010)","rng.random(n)*.4,rng.random(n)],1),.00074)")
z("n=9500; K=22;","n=13000; K=24;"); z("rng.random(n)*.4,rng.random(n)],1),.0011)","rng.random(n)*.4,rng.random(n)],1),.00078)")
# kok2: gladko do tylu, wysoki pek kedziorow
z("    if st in('kok','kucyk'):","""    if st=='kok2':
        Td=kier(np.array(np.pi),np.radians(np.array(58.))); n=17000; K=16; p,a=zaczes(n,K,Td,.001,luz=.25); s=np.linspace(0,1,K); p=p+nrm(p-Ce)*(.0009*np.sin(s[None]*70+a[:,1:2]*40)*gl(.05,.2,s))[...,None]; add(p,np.zeros((n,K)),a,.00076); meszek(1100,lambda q:nrm(Ce+Td*.1-q)*.5+rng.normal(size=q.shape)*.5,.018)
        rT=float(prom(Td[None])[0]); c0=Ce+Td*(rT+.040*H); n=9000; K=26; ci=rng.integers(0,620,n); cr=rng.random((620,8)); e=nrm(np.random.default_rng(3).normal(size=(620,3)))[ci]; ro=.018+.026*cr[ci,3]**.6; q=c0+e*ro[:,None]*np.array([1,1,.92])*.75; d=nrm(e+(cr[ci,:3]-.5)*.9); L=(.026+.022*cr[ci,4])*rng.uniform(.7,1,n); b1=nrm(np.cross(d,[.31,.2,.9])); b2=np.cross(d,b1); s=np.linspace(0,1,K); fz=cr[ci,5][:,None]*6.28+rng.normal(size=(n,1))*.4+s*(20+10*cr[ci,6])[:,None]; r=.0046*(.7+.6*rng.random(n))[:,None]*gl(0,.2,s); p=q[:,None]+d[:,None]*(L[:,None]*s)[...,None]+b1[:,None]*(r*np.cos(fz))[...,None]+b2[:,None]*(r*np.sin(fz))[...,None]
        add(p,np.zeros((n,K)),np.stack([np.clip(.2+.8*gl(.020,.044,np.linalg.norm(p-c0,axis=2).mean(1)),0,1),cr[ci,7],cr[ci,4]*.5+rng.random(n)*.5,rng.random(n)],1),.00074); th=np.linspace(0,1,12); n=500; fi=rng.random(n)*6.28; e1=np.array([1.,0,0]); e2=nrm(np.cross(Td,e1)); p=Ce+Td*(rT+.006)+(e1*np.cos(fi[:,None]+th*2.2)[...,None]+e2*np.sin(fi[:,None]+th*2.2)[...,None])*.020+Td*(rng.uniform(-.005,.005,(n,1,1))); add(p,np.zeros((n,12)),np.stack([np.ones(n),np.zeros(n),np.zeros(n),rng.random(n)],1),.0012,'gumka')
    elif st in('kok','kucyk'):""")
open(D+'ludzie_wlosy.py','w',encoding='utf-8').write(s)
# ---- rabki: brak nadmiaru przy brzegach; gora: wiecej fald w talii; a3: koszulka pod ogrodniczkami
zm('ludzie.py',("v=m['v']; nad_=","v=m['v']; br_=odl_brzegu(m); nad_="),
("symuluj(m,KOL,pin_ubr(n,kat,v),v*np.array(nad_),","symuluj(m,KOL,pin_ubr(n,kat,v),v,nadm=(np.array(nad_),gl(.004,.05,br_)),"),
("'gora':(1.05,1.05,1.05)","'gora':(1.045,1.045,1.075)"),
("kolej={'dol':0,'gora':1,'kurtka':2};","kolej={'dol':0,'gora':1,'kurtka':2} if not any(u[0]=='male_worksuit01' for u in ubr) else {'gora':0,'dol':1};"),
("F_['v']*np.array([1.035,1.035,1.012]),","F_['v'],nadm=(np.array([1.030,1.030,1.012]),gl(.0,.06,odl_brzegu(F_))),"))
zm('tkaniny.py',("def symuluj(m,kol,pin,spocz,","def odl_brzegu(m):\n    be={}\n    for f in m['f']:\n        for a,b in zip(f,f[1:]+f[:1]): k=(min(a,b),max(a,b)); be[k]=be.get(k,0)+1\n    q=sorted({x for k,c in be.items() if c==1 for x in k}); kd=KDTree(max(len(q),1)); [kd.insert(Vector(m['v'][i]),i) for i in q]; kd.balance(); return np.array([kd.find(Vector(p))[2] for p in m['v']])\ndef symuluj(m,kol,pin,spocz,nadm=None,"),
("k.data.foreach_set(","spocz=nadmiar(m['v'],m['f'],*nadm) if nadm else spocz; k.data.foreach_set("),
("def symuluj(","""def nadmiar(v,f,sk,w):
    # ksztalt spoczynkowy: przesuniecie skalowania liniowo tlumione przy brzegach (krawedzie przy rabku zachowuja dlugosc)
    return v+(v*sk-v)-np.einsum('i,ij->ij',1-w,(v*sk-v)-przybliz(v,f,(v*sk-v),w))
def przybliz(v,f,d,w):
    # w poblizu brzegu przesuniecie stale lokalnie (srednia z sasiedztwa) -> bez nadmiaru
    q=np.nonzero(w<.98)[0]; o=d.copy(); kd=KDTree(len(q)); [kd.insert(Vector(v[i]),j) for j,i in enumerate(q)]; kd.balance()
    for i in q: n=[q[j] for _,j,_ in kd.find_range(Vector(v[i]),.045)]; o[i]=d[n].mean(0)
    return o
def symuluj("""))
