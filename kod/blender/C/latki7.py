exec(open('D:/gra/groomer_prace/C/blender/latki.py',encoding='utf-8').read().split('# ---- baza')[0])
zm('ludzie_wlosy.py',(" px=px+.004*np.sin(q[:,1]*90);",""),("s=np.where(q[:,0]>px,1.,-1.)","s=np.where(q[:,0]>px+.004*np.sin(q[:,1]*90),1.,-1.)"),
("""pasmo(150,[(24,37,.002),(36,33,.013),(52,20,.019),(64,2,.016),(71,-18,.012),(74,-37,.012)],[.0022,.0075,.0095,.0080,.0055,.0030],krec=.006,boki=(1,)); pasmo(120,[(30,36,.002),(43,30,.011),(58,14,.015),(69,-6,.011),(76,-27,.010),(77,-42,.012)],[.0020,.0060,.0080,.0070,.0050,.0025],krec=.006,boki=(-1,))""",
"""for bk_,da in((1,0),(-1,6)):
                pasmo(34,[(22+da,39,.001),(35+da,33,.010),(50+da,19,.015),(62+da,0,.013),(69+da*.7,-20,.010),(73+da*.5,-38,.012)],[.0050,.0070,.0080,.0080,.0065,.0045],krec=.006,gr=.00036,boki=(bk_,)); pasmo(30,[(32+da,38,.001),(44+da,28,.008),(57+da,12,.011),(67+da*.8,-6,.009),(73+da*.5,-24,.008),(76+da*.4,-34,.010)],[.0060,.0080,.0085,.0080,.0060,.0040],krec=.005,gr=.00036,boki=(bk_,)); pasmo(22,[(48+da,32,.001),(58+da,18,.006),(66+da,2,.007),(73+da*.5,-12,.006),(76,-22,.008)],[.0060,.0070,.0070,.0060,.0040],krec=.005,gr=.00034,boki=(bk_,))"""),
("pasmo(55,[(14,36,.002)","pasmo(20,[(14,37,.001)"),("pasmo(60,[(66,14,.001)","pasmo(26,[(66,14,.001)"),("pasmo(45,[(150,","pasmo(26,[(150,"),("pasmo(40,[(172,","pasmo(24,[(172,"),("pasmo(60,[(34,35,.002)","pasmo(34,[(34,36,.001)"),("pasmo(40,[(160,","pasmo(24,[(160,"))
zm('tkaniny.py',("def symuluj(","""def gladki_brzeg(m,it=8):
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
def symuluj("""),(">.12)",">.30)"))
zm('ludzie.py',("wygladz(m,1,.35,True); KOL","gladki_brzeg(m,14); wygladz(m,1,.35,True); KOL"),("rz=[i for i in vis if min(tt[v] for v in C.F[i])>.90]","rz=[i for i in vis if min(tt[v] for v in C.F[i])>.85]"),("wygladz(F_,1,.4,True)\n","gladki_brzeg(F_,3); wygladz(F_,1,.4,True)\n"))
