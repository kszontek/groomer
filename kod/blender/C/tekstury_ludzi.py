# Tekstury ludzi: python tekstury_ludzi.py [id...]  (po ludzie.py) -> web/dane/postac/*.webp
import sys,glob,json,numpy as np
from PIL import Image,ImageDraw,ImageFilter
from scipy.ndimage import gaussian_filter as gf, binary_opening
sys.path.insert(0,'D:/gra/groomer_prace/C/blender'); from obsada_groomer import OBSADA
A='D:/gra/blender_wagon12/postacie/baza/assets/'; O='D:/gra/groomer_prace/C/dane/ludzie/tex/'; UVD='D:/gra/groomer_prace/C/blender/pod/uv_%s.json'
def zap(n,a,q=88): Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8)).save(O+n+'.webp',quality=q,method=4,exact=True)
def wcz(p,n): return np.asarray(Image.open(p).convert('RGB').resize((n,n),Image.LANCZOS)).astype(np.float32)/255
def maska(uv,n,pad):
    m=Image.new('L',(n,n)); d=ImageDraw.Draw(m)
    for u in uv: d.polygon([(x*n,(1-y)*n) for x,y in u],fill=255)
    return np.asarray(m.filter(ImageFilter.MaxFilter(pad*2+1)))>0
def fbm(n,b,lo,hi=1e9,an=(1,1),s=1):
    r=np.random.default_rng(s); f=np.fft.fft2(r.normal(size=(n,n))); k=np.fft.fftfreq(n)*n; K=np.hypot(k[:,None]*an[0],k[None]*an[1]); K[0,0]=1; f*=K**(-b/2)*(K>=lo)*(K<=hi); f[0,0]=0; x=np.fft.ifft2(f).real; return x/x.std()
def nor(h,moc): dx=(np.roll(h,-1,1)-np.roll(h,1,1))*moc; dy=(np.roll(h,-1,0)-np.roll(h,1,0))*moc; l=np.sqrt(dx*dx+dy*dy+1); return np.stack([-dx/l,dy/l,1/l],-1)*.5+.5
def sm(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
L=lambda a:a@np.array([.3,.55,.15],np.float32)
def kafle():
    N=512; y,x=np.mgrid[0:N,0:N]/N; t=2*np.pi
    # dzersej: kolumny oczek (32 na kafel)
    k=32; h=np.abs(np.sin(t*k/2*x))**.6*(.75+.25*np.sin(t*k*1.25*y+np.sign(np.sin(t*k*x))*1.1)); zap('n_dzersej',nor(h+.10*fbm(N,1.2,8,s=2),1.6))
    h=.5+.5*np.sin(t*(48*x+48*y)); h=h*.8+.25*np.sin(t*96*x)*.5+.18*fbm(N,.8,20,an=(.3,1),s=3); zap('n_denim',nor(h,1.4))
    h=np.maximum(np.sin(t*40*x)*np.sign(np.sin(t*20*y)),0)+np.maximum(np.sin(t*40*y)*np.sign(np.sin(t*20*x+1.57)),0); zap('n_plotno',nor(gf(h,1,mode='wrap')+.15*fbm(N,1.,10,s=4),1.2))
    k=10; h=np.abs(np.sin(t*k/2*x))**.5*(.7+.3*np.sin(t*k*1.5*y+np.sign(np.sin(t*k*x))*1.2)); zap('n_sweter',nor(h*3+.3*fbm(N,1.,20,s=5),2.2))
    f=.10*fbm(N,3.4,2,12,s=6); r=np.random.default_rng(16)
    for q in range(30):
        cx,cy=r.random(2); a=r.normal(0,.55)+(1.35 if r.random()<.35 else 0); l=r.uniform(.10,.26); w=r.uniform(.012,.034); kr=r.normal(0,1.6); A_=r.uniform(.35,1)*(1 if r.random()<.6 else -.8)*w/.03
        dx=(x-cx+.5)%1-.5; dy=(y-cy+.5)%1-.5; u=dx*np.cos(a)+dy*np.sin(a); v=-dx*np.sin(a)+dy*np.cos(a)-kr*u*u; f+=A_*np.exp(-(v/w)**2)*np.exp(-(u/l)**4)
    zap('n_faldy',nor(gf(f,1.5,mode='wrap'),14.))
    c=np.zeros((N,N))+9; r=np.random.default_rng(9); P=r.random((1500,2)); 
    from scipy.spatial import cKDTree
    kd=cKDTree(np.concatenate([P+[i,j] for i in(-1,0,1) for j in(-1,0,1)])); d,_=kd.query(np.stack([x.ravel(),y.ravel()],1),k=2); g=(d[:,1]-d[:,0]).reshape(N,N)*N; h=sm(0,5.5,g)+.25*fbm(N,1.4,20,s=10); zap('n_pory',nor(gf(h,1.0,mode='wrap'),1.5))
    h=.9*fbm(N,3.6,2,20,an=(1,2.5),s=12)+.05*fbm(N,1.0,60,s=13); w=np.abs(fbm(N,3.4,2,20,an=(1,2.5),s=14)); h=h+.8*np.exp(-(w/.16)**2); zap('n_lateks',nor(gf(h,1.2,mode='wrap'),2.6))
    # fartuch: szwy na brzegach, woskowana bawelna
    n=1024; y,x=np.mgrid[0:n,0:n]/n; b=np.minimum(np.minimum(x,1-x)*.62,np.minimum(y,1-y)*.85); f=fbm(n,2.4,2,s=20); v=np.abs(fbm(n,2.8,3,60,s=21)); c=np.array([.80,.80,.80])*(1+.022*f+.03*np.exp(-(v/.12)**2))[...,None]
    sc=np.exp(-((b-.013)/.0011)**2)*((np.minimum(x,1-x)*.62<np.minimum(y,1-y)*.85)*(np.sin(y*n*.62)>-.2)+(np.minimum(x,1-x)*.62>=np.minimum(y,1-y)*.85)*(np.sin(x*n*.62)>-.2)); c=c*(1-.35*np.exp(-((b-.013)/.0025)**2))[...,None]+sc[...,None]*.14; zap('fartuch_k',c); 
    h=sm(0,.004,b)*3-1.4*np.exp(-((b-.013)/.0030)**2)+sc*1.0-.06*np.exp(-(v/.14)**2)+.05*fbm(n,.6,80,s=22); zap('fartuch_n',nor(h,1.4))
def oczy():
    for p in glob.glob(A+'eyes/materials/*_eye.png'): zap('oko_'+p.replace('\\','/').split('/')[-1][:-8],(lambda e:e if 'brown' not in p else np.where((np.abs(e[...,0]-e[...,2])>.10)[...,None]|(L(e)<.35)[...,None],(L(e)[...,None]*.55+e*.45)*np.array([.95,.92,.95]),e))(wcz(p,512)*1.),92)
def oczy2():
    # teczowki: mniej nasycone, ciemny rabek, wlokna; bialko lekko przekrwione
    n=512; y,x=(np.mgrid[0:n,0:n]+.5)/n-.5
    for p in glob.glob(O+'oko_*.webp'):
        a=np.asarray(Image.open(p).convert('RGB')).astype(np.float32)/255; s=a.max(-1)-a.min(-1); l=L(a); ir=gf(((s>.16)|(l<.35)).astype(np.float32),2)[...,None]; g=l[...,None]*np.array([1.0,.97,.93]); b=np.clip(g*.35+a*.65,0,1)*(1.5 if 'brown' in p else .80); rr_=np.hypot(x,y)[...,None]; b=b*(.8+.5*gf(np.random.default_rng(2).normal(size=(n,n)),1)[...,None]*.6+.2); w=np.clip(l[...,None]*np.array([1.04,1.015,1.0])+.05,0,.93); zap(p.replace('\\','/').split('/')[-1][:-5],b*ir+w*(1-ir),94)
def alfa():
    for p in glob.glob(A+'eyebrows/*/*.png')+glob.glob(A+'eyelashes/*/*.png'): Image.open(p).convert('RGBA').save(O+p.replace('\\','/').split('/')[-1][:-4]+'.webp',quality=90,exact=True)
    zap('zeby',wcz(A+'teeth/teeth_base/teeth.png',512))
def poch(h,P,m):
    # nachylenie w swiecie: dh / dlugosc piksela
    def g(a,x): return (np.roll(a,-1,x)-np.roll(a,1,x))*.5
    lx=np.maximum(np.linalg.norm(g(P,1),axis=-1),2e-4); ly=np.maximum(np.linalg.norm(g(P,0),axis=-1),2e-4); ok=np.minimum(np.minimum(np.roll(m,1,0),np.roll(m,-1,0)),np.minimum(np.roll(m,1,1),np.roll(m,-1,1))); dx=np.clip(g(h,1)/lx,-1.2,1.2)*ok; dy=np.clip(g(h,0)/ly,-1.2,1.2)*ok; l=np.sqrt(dx*dx+dy*dy+1); return np.stack([-dx/l,dy/l,1/l],-1)*.5+.5
def cera(a,D,m):
    """rumience, cienie, piegi, zmarszczki i pory w ukladzie neutralnej twarzy (dm) -> (kolor, normalna, szorstkosc)"""
    M=np.load('D:/gra/groomer_prace/C/blender/pod/mapa.npy'); P=M[...,:3]; mk=M[...,3]; x,y,z=P[...,0],P[...,1],P[...,2]; ax=np.abs(x); r=np.random.default_rng(D.get('ziarno',5)); n=len(a); st=np.clip((D['wiek']-.45)/.45,0,1); ciem='african' in D['skora']
    G=lambda cx,cy,sx,sy,q=ax:np.exp(-((q-cx)/sx)**2-((y-cy)/sy)**2); gl_=mk*sm(5.85,6.1,y); pr=gl_*sm(.55,.75,z); f1=fbm(n,2.2,3,60,s=40+int(r.integers(99))); f2=fbm(n,1.2,30,s=41)
    usta=pr*sm(1.0,.78,(x/.255)**2+((y-6.615)/np.where(y>6.615,.115,.125))**2)*sm(.95,1.1,z); policz=pr*G(.37,6.99,.13,.13); nos=pr*np.maximum(G(0,6.95,.10,.10)*sm(1.05,1.25,z),G(.09,6.9,.05,.05)); brod=pr*G(0,6.32,.10,.08); uszy=gl_*sm(.70,.78,ax)*sm(6.75,6.85,y)*sm(7.45,7.35,y); ru=(policz*(.75+.25*np.clip(f1,-1,2))*r.uniform(.8,1.25)*D.get('rumien',1.)+nos*.75+brod*.45+uszy*.8)*(.55 if ciem else 1)
    a=a*(1+ru[...,None]*np.array([.035,-.125,-.115])); okol=(pr*G(.30,7.31,.155,.105))[...,None]; cel_=np.median(a[(pr*G(.36,6.99,.10,.10))>.6],0); gl0=np.stack([gf(a[...,c],22) for c in range(3)],-1); a=a+(cel_*np.array([1.0,.985,.975])-gl0)*okol*(.92-.35*st)*(1 if not ciem else .5); wor=pr*G(.29,7.165,.095,.034)*(.12+.8*st); a=a*(1-wor[...,None]*np.array([.07,.115,.075])); pow_=pr*G(.30,7.36,.12,.05); a=a*(1-pow_[...,None]*np.array([.005,.03,.025])); a=a*(1+mk[...,None]*(.014*np.clip(f1,-2,2)[...,None]*np.array([.6,1,1])+.008*np.clip(f2,-2,2)[...,None]))
    lu=L(a)[...,None]; a=a+(lu*(np.array([1.10,.93,.90]) if D['plec'] else np.array([1.10,.80,.79])*.97)-a)*(usta*((.22 if D['plec'] else .60) if not ciem else .1))[...,None]
    if not D['plec']:                                    # naturalny cien nasady rzes
        e_=np.sqrt(((ax-.305)/.120)**2+((y-7.283)/np.where(y>7.283,.046,.040))**2); li=pr*np.exp(-((e_-1.06)/.11)**2)*np.where(y>7.283,1,.35)*(1-.5*st); a=a*(1-li[...,None]*np.array([.30,.33,.33]))
    oc_=(pr*np.maximum(G(.30,7.33,.19,.11),.8*G(.29,7.19,.16,.05)))[...,None]; cz_=np.median(a[(pr*G(0,7.62,.18,.08))>.5],0); lc=L(a)[...,None]; a=a+(lc*(cz_/float(L(cz_)))-a)*oc_*(.72 if not D['plec'] else .5)*(.6 if ciem else 1); a=a*(1+oc_*.05)      # powieki: bez zaczerwienienia, barwa czola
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
    h-=pr*row(ax-.036,.0075)*sm(7.38,7.43,y)*sm(7.62,7.55,y)*(.0002+.0045*st); t=np.clip((6.6-y)/.25,0,1); h-=pr*row(ax-(.262+.03*t),.018)*sm(0,.2,t)*sm(1,.6,t)*.0027*st
    for yc in(5.93,6.03): h-=mk*sm(5.6,5.8,y)*row(y-(yc+.25*ax*ax+wa),.016)*sm(.45,.3,ax)*sm(.0,.25,z)*(.00045+.0018*st)
    fl=np.sin(x*165+2.5*np.sin(y*30))*.6+np.sin(x*97+1.3)*.4; h+=usta*fl*.0010*(1+.6*st)
    pw=mk*(.25+.9*pr*np.maximum(np.maximum(G(0,7.0,.16,.16),G(.27,7.02,.13,.14)),.35*G(0,7.75,.4,.2)))*(1-usta); po=fbm(n,.35,170,460,s=43); por=np.minimum(po,.2); h+=pw*por*.00042; h+=mk*(1-usta)*fbm(n,1.5,60,300,s=44)*.00016*(1+1.4*st)
    d=L(a)-gf(L(a),5); h+=mk*np.clip(d,-.06,.06)*.010; a=a*(1+(pw*np.clip(por,-2.5,.2))[...,None]*.012)
    q_=(ax>3.25)&(ax<4.05)&(mk>0); c_=np.stack([ax,y,z],-1); m0=c_[q_].mean(0); _,_,Vt=np.linalg.svd(c_[q_][::37]-m0,full_matrices=False); o_=Vt[0]*np.sign(Vt[0][0]); e1=np.cross(o_,[0,0,1.]); e1/=np.linalg.norm(e1); e2=np.cross(o_,e1); dd=c_-m0; u_=dd@o_; fi=np.arctan2(dd@e2,dd@e1); reka=mk*sm(2.7,3.2,ax); rp=np.random.default_rng(D.get('ziarno',5)+7)
    def ss(U,V,f,sd):                                    # szum sinusowy w ukladzie reki
        g=np.random.default_rng(sd); o=0
        for i in range(7): k=g.normal(size=2)*f; o=o+np.sin(U*k[0]+V*k[1]+g.uniform(0,6.28))
        return o/2.6
    sd_=int(rp.integers(9999)); V_=np.where(x>0,fi,fi+2.1)*.42; zw=ss(u_,V_,np.array([1.3,3.0]),sd_+1)*.35; vy=np.exp(-((ss(u_,V_+zw,np.array([1.1,7.0]),sd_)+.05)/.115)**2)*sm(-.25,.55,ss(u_,V_,np.array([1.6,3.4]),sd_+2)+.35); sil=reka*sm(-1.9,-1.0,u_)*sm(1.75,1.35,u_)*(1.5 if D['plec'] else 1.05)*(1+.6*st); h+=vy*sil*.0050; a=a*(1-(vy*sil*(.4 if ciem else 1))[...,None]*np.array([.135,.050,.015]))
    pl2=reka*(np.clip(f1,-2,2)*.6+np.clip(fbm(n,1.6,14,90,s=45),-2,2)*.5); a=a*(1+pl2[...,None]*np.array([.008,-.030,-.028])*(.5 if ciem else 1)); h+=reka*fbm(n,.5,120,420,s=46)*.00022; a=a*(1+reka[...,None]*sm(1.0,1.5,u_)[...,None]*np.array([.02,-.055,-.05])*(.3 if ciem else 1))
    ro=.52+.02*f1-.30*usta-.24*pr*np.maximum(np.maximum(G(0,7.02,.11,.22),.85*G(0,7.8,.34,.17)),np.maximum(.55*G(0,6.33,.13,.08),.6*G(.40,7.13,.11,.06)))+.06*policz-.08*pr*G(.30,7.36,.11,.05); return a,poch(h,P,(mk>0).astype(np.float32)),ro
def osoba(i):
    D=OBSADA[i]; uv=json.load(open(UVD%i)); n=2048
    a=wcz(glob.glob(A+'skins/'+D['skora']+'/*.png')[0],n); m=maska([q for z in uv['skora'] for q in z],n,10); s=a[m].mean(0); d=L(a)-gf(L(a),14); a=a+d[...,None]*.55; ciep=a[...,0:1]-gf(a[...,0],40)[...,None]; a=a+ciep*np.array([.16,-.04,-.05]); a=L(a)[...,None]*.17+a*.83; a=a*np.array([1.0,.985,1.03]); a,no,ro=cera(a,D,m); 
    if 'african' not in D['skora']: s0=a[m].mean(0); ce=np.array([.77,.605,.525]) if D['plec'] else np.array([.80,.635,.56]); a=a*(1+(ce/s0-1)*(.75 if D['plec'] else .35)); s=a[m].mean(0)
    a=np.where(m[...,None],a,s); zap('skora_'+i,np.concatenate([a,np.where(m,ro,.5)[...,None]],-1),92); zap('skora_'+i+'_n',no,92)
    for kat,cz in D['ubrania']:
        d=glob.glob(A+'clothes/'+kat+'/*diffuse.png')[0]; ks=[k for k in uv if k.endswith('_'+kat)]
        if kat.startswith('shoes'): zap(kat,wcz(d,1024)); continue
        N=1536; a=wcz(d,N); wy=np.zeros((N,N,3),np.float32); aof=glob.glob(A+'clothes/'+kat+'/*ao.png'); ao=L(wcz(aof[0],N)) if aof else np.ones((N,N)); ao=sm(-.05,.95,ao)
        for k in ks:
            m=maska([q for z in uv[k] for q in z],N,6); cz_=k.split('_')[0]; r=D['tex'][cz_]; l=L(a); c=np.array(r[1],np.float32)/255
            if r[0]=='gladki':
                g=l-gf(l,5); t=c*(1+.022*fbm(N,1.6,6,s=30))[...,None]*.97; g=np.where(np.abs(g)<.05,g,0); t=t*(1+g[...,None]*1.2)
            elif r[0]=='kolor': x=l/max(l[m].mean(),.02); t=c*np.clip(x,.35,1.8)[...,None]
            elif r[0]=='paski':
                q=np.clip((l-.10)/.42,0,1); c2=np.array(r[2],np.float32)/255; t=c*(1-q)[...,None]+c2*q[...,None]; w=(np.abs(a[...,2]-a[...,0])<.14)&(l>.55); w=binary_opening(w,np.ones((3,3)),2); t=np.where(w[...,None],.86,t)
            else:
                l0=max(l[m].mean(),.02); g=np.where(m,l,l0); s1,s2=gf(g,4),gf(g,60); x=1+(g-s1)/l0*.75+(s1-s2)/l0*.30+(s2-l0)/l0*.42*r[2]; x=np.clip(x,.35,1.9); t=c*x[...,None]*(1+.05*fbm(N,1.1,40,s=31))[...,None]*(.55+.5*r[2]*.7)
            wy=np.where(m[...,None],t*(.80+.20*ao)[...,None],wy)
        zap('ubr_%s_%s'%(i,kat),wy); nm=glob.glob(A+'clothes/'+kat+'/*normal.png')
        if nm: zap('n_'+kat,wcz(nm[0],1024),90)
if __name__=='__main__':
    if len(sys.argv)<2 or 'wspolne' in sys.argv: kafle(); oczy(); oczy2(); alfa()
    [osoba(i) for i in (sys.argv[1:] or OBSADA) if i in OBSADA]
