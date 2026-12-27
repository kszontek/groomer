D='D:/gra/groomer_prace/C/blender/'; s=open(D+'ludzie_wlosy.py',encoding='utf-8').read()
def z(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
z(")[2]>.013: sam[a]=True",")[2]>.021: sam[a]=True"); z("b=(el_nad(q)[0]<rng.uniform(1,4.5,n))","b=(el_nad(q)[0]<rng.uniform(2,7,n))")
z("        wt=gl(C.st('neck')[2]+.05*H,C.st('neck')[2]-.05*H,p[...,2])*.75;","""        # gestsze punkty przy nasadzie i wyniesienie nad skore (cieciwy nie moga wchodzic w czaszke)
        tn=s**1.55*(K-1); i_=np.minimum(tn.astype(int),K-2); f_=(tn-i_)[None,:,None]; p=p[:,i_]*(1-f_)+p[:,i_+1]*f_; r0=np.linalg.norm(p[:,0]-Ce,axis=1); dd=nrm(p-Ce); r=np.linalg.norm(p-Ce,axis=2); lk=np.concatenate([np.zeros((n,1)),np.cumsum(np.linalg.norm(np.diff(p,axis=1),axis=2),1)],1); _,ee=az_el(dd)
        def prawdz(d):
            a,e=az_el(d); x=(a%(2*np.pi))/(2*np.pi)*NA; y=(e+np.pi/2)/np.pi*(NE-1); i=np.clip(y.astype(int),0,NE-2); j=x.astype(int)%NA; return np.maximum(np.maximum(R0[i,j],R0[i+1,j]),np.maximum(R0[i,(j+1)%NA],R0[i+1,(j+1)%NA]))
        rs=np.where(ee>.15,np.maximum(prom(dd),np.minimum(prawdz(dd),prom(dd)+.008)),prom(dd)); wys=(.0007+(.0022+.0050*lay[:,None])*gl(0,.022,lk)); r=np.where(ee>-.35,np.maximum(r,rs+wys),r); r[:,0]=r0-.0005; p=Ce+dd*r[...,None]
        for _ in range(2): p[:,2:-1]=p[:,2:-1]*.5+(p[:,1:-2]+p[:,3:])*.25
        wt=gl(C.st('neck')[2]+.05*H,C.st('neck')[2]-.05*H,p[...,2])*.75;""")
open(D+'ludzie_wlosy.py','w',encoding='utf-8').write(s)
