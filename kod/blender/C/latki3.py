exec(open('D:/gra/groomer_prace/C/blender/latki.py',encoding='utf-8').read().split('# ---- baza')[0])
zm('tekstury_ludzi.py',("c=np.array([37,44,62])/255*(1+","c=np.array([.80,.80,.80])*(1+"),("+sc[...,None]*np.array([.26,.31,.42])*.55","+sc[...,None]*.14"),("(1+.07*f+.10*np.exp(-(v/.12)**2))","(1+.022*f+.03*np.exp(-(v/.12)**2))"),("-.28*np.exp(-(v/.14)**2)+.08*fbm","-.06*np.exp(-(v/.14)**2)+.05*fbm"),
("def osoba(i):\n","""def poch(h,P,m):
    # nachylenie w swiecie: dh / dlugosc piksela
    def g(a,x): return (np.roll(a,-1,x)-np.roll(a,1,x))*.5
    lx=np.maximum(np.linalg.norm(g(P,1),axis=-1),2e-4); ly=np.maximum(np.linalg.norm(g(P,0),axis=-1),2e-4); ok=np.minimum(np.minimum(np.roll(m,1,0),np.roll(m,-1,0)),np.minimum(np.roll(m,1,1),np.roll(m,-1,1))); dx=np.clip(g(h,1)/lx,-1.2,1.2)*ok; dy=np.clip(g(h,0)/ly,-1.2,1.2)*ok; l=np.sqrt(dx*dx+dy*dy+1); return np.stack([-dx/l,dy/l,1/l],-1)*.5+.5
def cera(a,D,m):
    \"\"\"rumience, cienie, piegi, zmarszczki i pory w ukladzie neutralnej twarzy (dm) -> (kolor, normalna, szorstkosc)\"\"\"
    M=np.load('D:/gra/groomer_prace/C/blender/pod/mapa.npy'); P=M[...,:3]; mk=M[...,3]; x,y,z=P[...,0],P[...,1],P[...,2]; ax=np.abs(x); r=np.random.default_rng(D.get('ziarno',5)); n=len(a); st=np.clip((D['wiek']-.45)/.45,0,1); ciem='african' in D['skora']
    G=lambda cx,cy,sx,sy,q=ax:np.exp(-((q-cx)/sx)**2-((y-cy)/sy)**2); gl_=mk*sm(5.85,6.1,y); pr=gl_*sm(.55,.75,z); f1=fbm(n,2.2,3,60,s=40+int(r.integers(99))); f2=fbm(n,1.2,30,s=41)
    usta=pr*sm(1.0,.78,(x/.255)**2+((y-6.615)/np.where(y>6.615,.115,.125))**2)*sm(.95,1.1,z); policz=pr*G(.37,6.99,.13,.13); nos=pr*np.maximum(G(0,6.95,.10,.10)*sm(1.05,1.25,z),G(.09,6.9,.05,.05)); brod=pr*G(0,6.32,.10,.08); uszy=gl_*sm(.70,.78,ax)*sm(6.75,6.85,y)*sm(7.45,7.35,y); ru=(policz*(.75+.25*np.clip(f1,-1,2))*r.uniform(.8,1.25)+nos*.75+brod*.45+uszy*.8)*(.55 if ciem else 1)
    a=a*(1+ru[...,None]*np.array([.035,-.125,-.115])); wor=pr*G(.29,7.165,.095,.034)*(.55+.6*st); a=a*(1-wor[...,None]*np.array([.07,.115,.075])); pow_=pr*G(.30,7.36,.12,.05); a=a*(1-pow_[...,None]*np.array([.03,.075,.06])); a=a*(1+mk[...,None]*(.014*np.clip(f1,-2,2)[...,None]*np.array([.6,1,1])+.008*np.clip(f2,-2,2)[...,None]))
    lu=L(a)[...,None]; a=a+(lu*np.array([1.10,.93,.90])-a)*(usta*(.22 if not ciem else .1))[...,None]
    # piegi i pieprzyki
    Q=r.random((26000,2))*n; qi=Q.astype(int); w=(policz+nos*.8+pr*G(0,7.1,.25,.12)*.8+pr*.05); ww=w[qi[:,1],qi[:,0]]*D.get('piegi',.10)*(0 if ciem else 1); pl=np.zeros((n,n),np.float32)
    for (u,v),k in zip(Q,r.random(len(Q))<ww*.5):
        if k: s=r.uniform(.8,2.1); X,Y=int(u),int(v); b=slice(max(Y-6,0),Y+7),slice(max(X-6,0),X+7); yy,xx=np.mgrid[b]; pl[b]=np.maximum(pl[b],np.exp(-(((xx-u)**2+(yy-v)**2)/s**2))*r.uniform(.25,.8))
    a=a*(1-pl[...,None]*np.array([.20,.34,.42])); il=0; mole=np.zeros((n,n),np.float32)
    for u,v in Q[::-1]:
        if il>=r.integers(3,7): break
        X,Y=int(u),int(v)
        if mk[Y,X]>0 and 5.5<y[Y,X]<7.9 and usta[Y,X]<.1: il+=1; s=r.uniform(1.3,2.4); b=slice(max(Y-8,0),Y+9),slice(max(X-8,0),X+9); yy,xx=np.mgrid[b]; mole[b]=np.maximum(mole[b],np.exp(-(((xx-u)**2+(yy-v)**2)/s**2)**1.5))
    a=a*(1-mole[...,None]*np.array([.45,.6,.68]))
    # wysokosci (dm)
    h=np.zeros((n,n)); row=lambda d,s:np.exp(-(d/s)**2); wa=.010*np.sin(x*9+r.uniform(0,6))+.006*np.sin(x*23+r.uniform(0,6))
    for q,yc in enumerate((7.66,7.745,7.83,7.915)): h-=pr*row(y-(yc+wa*(1+q*.3)+.05*x*x),.0085)*sm(.44,.25,ax)*(.0004+.0042*st**1.3)*r.uniform(.6,1.1)
    ka=np.arctan2(y-7.285,ax-.40); rr=np.hypot(y-7.285,ax-.40); h-=pr*sm(.02,.05,rr)*sm(.17,.09,rr)*sm(1.0,.7,np.abs(ka))*np.maximum(np.cos(ka*13+1),0)**3*(.0003+.0032*st)
    t=np.clip((6.93-y)/.40,0,1); nl=.125+.165*t**1.25; h-=pr*row(ax-nl,.013)*sm(0,.12,t)*sm(1,.80,t)*(.0014+.0058*st)
    ey=7.29-.128*np.sqrt(np.clip(1-((ax-.29)/.17)**2,0,1)); h-=pr*row(y-ey,.008)*sm(.165,.10,np.abs(ax-.29))*(.0009+.0032*st); ey2=ey-.045; h-=pr*row(y-ey2,.010)*sm(.15,.08,np.abs(ax-.27))*.0032*st
    h-=pr*row(ax-.036,.0075)*sm(7.38,7.43,y)*sm(7.62,7.55,y)*(.0002+.0045*st); t=np.clip((6.6-y)/.25,0,1); h-=pr*row(ax-(.262+.03*t),.010)*sm(0,.2,t)*sm(1,.6,t)*.0045*st
    for yc in(5.93,6.03): h-=mk*sm(5.6,5.8,y)*row(y-(yc+.25*ax*ax+wa),.009)*sm(.45,.3,ax)*sm(.0,.25,z)*(.0009+.0035*st)
    fl=np.sin(x*165+2.5*np.sin(y*30))*.6+np.sin(x*97+1.3)*.4; h+=usta*fl*.0010*(1+.6*st)
    pw=mk*(.25+.9*pr*np.maximum(np.maximum(G(0,7.0,.16,.16),G(.27,7.02,.13,.14)),.35*G(0,7.75,.4,.2)))*(1-usta); po=fbm(n,.35,170,460,s=43); por=np.minimum(po,.2); h+=pw*por*.00042; h+=mk*(1-usta)*fbm(n,1.5,60,300,s=44)*.00016*(1+1.4*st)
    d=L(a)-gf(L(a),5); h+=mk*np.clip(d,-.06,.06)*.010; a=a*(1+(pw*np.clip(por,-2.5,.2))[...,None]*.012)
    ro=.5+.05*f1*.3-.20*usta-.10*pr*np.maximum(G(0,7.05,.10,.2),.7*G(0,7.8,.3,.15))+.05*policz; return a,poch(h,P,(mk>0).astype(np.float32)),ro
def osoba(i):
"""),
("a=np.where(m[...,None],a,s); zap('skora_'+i,a,90)","a,no,ro=cera(a,D,m); a=np.where(m[...,None],a,s); zap('skora_'+i,np.concatenate([a,np.where(m,ro,.5)[...,None]],-1),92); zap('skora_'+i+'_n',no,92)"),
("def zap(n,a,q=88): Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8)).save(O+n+'.webp',quality=q,method=4)","def zap(n,a,q=88): Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8)).save(O+n+'.webp',quality=q,method=4,exact=True)"),
("x=l/max(l[m].mean(),.02); x=np.clip(1+(x-1)*r[2]*.8,.25,2.1); t=c*x[...,None]*(.55+.5*r[2]*.7)","l0=max(l[m].mean(),.02); g=np.where(m,l,l0); s1,s2=gf(g,4),gf(g,60); x=1+(g-s1)/l0*.75+(s1-s2)/l0*.30+(s2-l0)/l0*.42*r[2]; x=np.clip(x,.35,1.9); t=c*x[...,None]*(1+.05*fbm(N,1.1,40,s=31))[...,None]*(.55+.5*r[2]*.7)"),
("t*(.42+.58*ao)[...,None]","t*(.80+.20*ao)[...,None]"),
)
