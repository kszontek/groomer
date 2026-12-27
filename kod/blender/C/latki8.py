exec(open('D:/gra/groomer_prace/C/blender/latki.py',encoding='utf-8').read().split('# ---- baza')[0])
zm('tkaniny.py',("def symuluj(","""def oczysc(m,B):
    \"\"\"zszycie szwow (wierzcholki w tym samym miejscu) i usuniecie podwinietych do srodka rabkow\"\"\"
    v=m['v']; kd=KDTree(len(v)); [kd.insert(Vector(p),i) for i,p in enumerate(v)]; kd.balance(); r=np.arange(len(v))
    for i,p in enumerate(v): r[i]=min(j for _,j,_ in kd.find_range(Vector(p),.0006))
    m=dict(m); f=[[int(r[i]) for i in q] for q in m['f']]; ok=[]
    for k,q in enumerate(f):
        if len(set(q))<len(q): continue
        p=v[q]; n=np.cross(p[2]-p[0],p[3 if len(q)>3 else 1]-p[1 if len(q)>3 else 0]); n/=np.linalg.norm(n)+1e-12; c,nn,_,_=B.find_nearest(Vector(p.mean(0))); d=p.mean(0)-np.array(c); d=d/(np.linalg.norm(d)+1e-9)
        ok.append((k,float(n@np.array(nn))))
    zle=sum(1 for _,x in ok if x<-.1); print('OCZYSC',len(v)-len(set(r)),'zszytych,',zle,'podwinietych scian z',len(f)); m['f']=f; m.pop('dv',None); return wybierz(m,[k for k,x in ok if x>=-.1])
def symuluj("""),("def brzeg_wew(m,gl_=.010,gr=.0022,","def brzeg_wew(m,gl_=.005,gr=.0018,"),("*=.75;","*=.92;"),("*=.35","*=.62"))
zm('ludzie.py',("ubr2=[]\n","ubr2=[]; BC_=bvh(CB)\n"),("m=podziel(podziel(m))\n","m=podziel(podziel(oczysc(m,BC_)))\n"),("F_['v']*np.array([1.028,1.028,1.010]),","F_['v']*np.stack([1+.030*gl(zp+.02,zp-.10,F_['v'][:,2])]*2+[np.full(len(F_['v']),1.010)],1),"))
zm('ludzie_wlosy.py',("if sr[a,b,2]>oko[2]-.09*H:","if oko[2]-.09*H<sr[a,b,2]<Ce[2]+.045*H:"),("meszek(700,lambda q:d0(q)*1.2)","meszek(500,lambda q:d0(q)*1.6,.017)"))
zm('tekstury_ludzi.py',("(wcz(p,512)),92)","(wcz(p,512)*1.),92)"))
s=open(D+'tekstury_ludzi.py',encoding='utf-8').read()
s=s.replace("def alfa():","""def oczy2():
    # teczowki: mniej nasycone, ciemny rabek, wlokna; bialko lekko przekrwione
    n=512; y,x=(np.mgrid[0:n,0:n]+.5)/n-.5
    for p in glob.glob(O+'oko_*.webp'):
        a=np.asarray(Image.open(p).convert('RGB')).astype(np.float32)/255; s=a.max(-1)-a.min(-1); l=L(a); ir=gf(((s>.16)|(l<.35)).astype(np.float32),2)[...,None]; g=l[...,None]*np.array([1.0,.97,.93]); b=np.clip(g*.52+a*.48,0,1)*.74; b=b*(.8+.5*gf(np.random.default_rng(2).normal(size=(n,n)),1)[...,None]*.6+.2); w=np.clip(l[...,None]*np.array([.98,.945,.93]),0,.86); zap(p.replace('\\\\','/').split('/')[-1][:-5],b*ir+w*(1-ir),94)
def alfa():""",1).replace("kafle(); oczy(); alfa()","kafle(); oczy(); oczy2(); alfa()"); open(D+'tekstury_ludzi.py','w',encoding='utf-8').write(s)
