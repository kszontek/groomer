exec(open('D:/gra/groomer_prace/C/blender/latki.py',encoding='utf-8').read().split('# ---- baza')[0])
s=open(D+'tkaniny.py',encoding='utf-8').read(); i=s.index('def nadmiar('); j=s.index('def odl_brzegu') if s.index('def odl_brzegu')>i else s.index('def symuluj(')
i0=min(i,s.index('def odl_brzegu')); j=s.index('def symuluj(')
s=s[:i0]+'''def nadmiar(m,sk,zas=.05):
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
'''+s[j:]
s=s.replace("spocz,nadm=None,","spocz,").replace("spocz=nadmiar(m['v'],m['f'],*nadm) if nadm else spocz; ",""); open(D+'tkaniny.py','w',encoding='utf-8').write(s)
zm('ludzie.py',("br_=odl_brzegu(m); ",""),("v,nadm=(np.array(nad_),gl(.004,.05,br_)),","nadmiar(m,nad_),"),("F_['v'],nadm=(np.array([1.030,1.030,1.012]),gl(.0,.06,odl_brzegu(F_))),","F_['v']*np.array([1.028,1.028,1.010]),"))
