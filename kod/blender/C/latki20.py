exec(open('D:/gra/groomer_prace/C/blender/latki.py',encoding='utf-8').read().split('# ---- baza')[0])
zm('tkaniny.py',("def gladki_brzeg(m,it=8):",'''def zwis(v,ys,zd,zg,maska,nach=.22):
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
def gladki_brzeg(m,it=8):'''))
zm('ludzie.py',("    p=gl(.115*H,.080*H,r)" if 0 else "p=gl(.115*H,.080*H,r)*gl(zn-.13*H,zn-.07*H,v[:,2])","p=gl(.115*H,.080*H,r)*gl(zn-.13*H,zn-.07*H,v[:,2])\n    if kat not in('male_casualsuit03','female_elegantsuit01') and n=='gora':   # rabek koszulki trzyma sie bioder, nadmiar uklada sie w faldy w talii\n        zl=v[np.abs(v[:,0])<.05,2].min(); p=np.maximum(p,gl(zl+.030,zl+.008,v[:,2])*(np.abs(v[:,0])<.13*H)*.9)"),
("if n=='dol': return gl(zn-.20*H,zn-.10*H,v[:,2]) if kat=='male_worksuit01' else gl(v[:,2].max()-.045,v[:,2].max()-.012,v[:,2])","if n=='dol':\n        no=0 if kat=='female_elegantsuit01' else gl(v[:,2].min()+.022,v[:,2].min()+.006,v[:,2])*.95      # nogawka opiera sie na bucie\n        return np.maximum(no,gl(zn-.20*H,zn-.10*H,v[:,2]) if kat=='male_worksuit01' else gl(v[:,2].max()-.045,v[:,2].max()-.012,v[:,2]))"),
("        v=m['v']; nad_={","""        if n=='gora' and D['plec']==0:
            zp_=G['neck_01'][2]-.05*H; ra=1-C.wk(m['w'],'upperarm','lowerarm','hand'); m['v']=zwis(m['v'],G['spine_02'][1],G['pelvis'][2]-.10*H,zp_,gl(.35,.85,ra)*gl(zp_,zp_-.05*H,m['v'][:,2]))
        v=m['v']; nad_={"""),
("fo=brzeg_wew(f2,.012,.0016);","f2['ao']=.35+.65*f2['ao']; fo=brzeg_wew(f2,.012,.0016);"))
s=open(D+'ludzie_wlosy.py',encoding='utf-8').read()
def z(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
z("(q[:,2]>Ce[2]+.03),1.,.42)))","(q[:,2]>Ce[2]+.03),1.,np.where((u<20)&(np.abs(np.degrees(a))<60),.85,.42))))")
z("am=np.radians(70+9*lay[:,None]+5*(cr[ci,2][:,None]-.5))*gl(40,6,el_)*gl(-88,-70,el_)","am=np.radians(62+13*cr[ci,2][:,None]+8*rng.random((n,1)))*gl(44,4,el_)*gl(-68,-50,el_)")
z("p=np.where(zl_[...,None],Ce+dn,p)\n","""p=np.where(zl_[...,None],Ce+dn,p)
        xm=H*(.038+.062*cr[ci,3]+.014*rng.random(n))[:,None]*gl(oko[2]-.035*H,oko[2]-.095*H,p[...,2])*gl(C.st('neck')[1]+.035,C.st('neck')[1]-.01,p[...,1]); p[...,0]=s0_*np.maximum(s0_*p[...,0],xm)    # szyja z przodu wolna, wlosy szeroko na piersi
""")
z("add2(p,wt,np.stack([1-(1-lay)*gl(-1,9,el_nad(q)[0]),cr[ci,3],cr[ci,4]*.4+rng.random(n)*.6,rng.random(n)],1),.00074)","""a=np.stack([1-(1-lay)*gl(-1,9,el_nad(q)[0]),cr[ci,3],cr[ci,4]*.4+rng.random(n)*.6,rng.random(n)],1); b=(el_nad(q)[0]<rng.uniform(1,4.5,n)); add(p[~b],wt[~b],a[~b],.00074); add(p[b],wt[b],a[b],.00066,'linia')""")
z("rng.random(n)],1),.00058,'broda')","rng.random(n)],1),.00046,'broda')"); z("kd.balance(); n=15000","kd.balance(); n=21000")
open(D+'ludzie_wlosy.py','w',encoding='utf-8').write(s)
