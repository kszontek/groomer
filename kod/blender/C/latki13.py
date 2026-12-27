exec(open('D:/gra/groomer_prace/C/blender/latki.py',encoding='utf-8').read().split('# ---- baza')[0])
s=open(D+'wloski.py',encoding='utf-8').read()
def z(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
z("def siatka_karty(","""def wstazki(P,R,mo,rng):
    \"\"\"osie wloskow: 2 wierzcholki w punkcie (szerokosc nadaje shader); nz = styczna, ao = promien/.0002, skalp = los\"\"\"
    n,K=P.shape[:2]; t=nr(np.gradient(P,axis=1)); d=lambda a:np.repeat(a.reshape(-1,a.shape[-1]),2,0); v=d(P); tt=np.linspace(0,1,K); f=[];uv=[]
    for i in range(n):
        for k in range(K-1): o=(i*K+k)*2; f.append([o,o+1,o+3,o+2]); uv.append([(0,tt[k]),(1,tt[k]),(1,tt[k+1]),(0,tt[k+1])])
    return dict(v=v,f=f,uv=uv,nz=d(t),ao=np.repeat(np.clip(np.asarray(R).reshape(-1)/.0002,0,1),2).astype(np.float32),skalp=np.repeat(rng.random(n),K*2).astype(np.float32),mo={k:d(x) for k,x in mo.items()})
def siatka_karty(""")
z("cz.append(rurki(P,np.broadcast_to((.000085 if not M_ else .00007)*(1-t**1.5*.80),(n,K))*1.0,mo))","cz.append(wstazki(P,np.broadcast_to((.000075 if not M_ else .00006)*(1-t**1.5*.80),(n,K))*1.0,mo,rng))")
z("cz.append(rurki(P,np.broadcast_to((.000105 if not M_ else .000115)*np.array([.8,1,.9,.65,.2]),(n,K)),mo))","cz.append(wstazki(P,np.broadcast_to((.000085 if not M_ else .000105)*np.array([.6,1,.9,.65,.2]),(n,K)),mo,rng))")
z("r=dict(v=np.concatenate([x['v'] for x in l]),f=[],uv=None,","r=dict(v=np.concatenate([x['v'] for x in l]),f=[],uv=[u for x in l for u in x['uv']] if l[0].get('uv') else None,**{q:np.concatenate([x[q] for x in l]) for q in('nz','ao','skalp') if q in l[0]},")
z("kat=np.radians(","x[:,2]-=np.interp(w,ks,(zs-np.interp(ks,[0,1],[zs[0],zs[-1]]))*(0 if M_ else D.get('luk',.45))); kat=np.radians(")
open(D+'wloski.py','w',encoding='utf-8').write(s)
zm('ludzie_baza.py',("'eyebrows/eyebrows-angle-up':.35,'eyebrows/eyebrows-trans-up':.15,","'eyebrows/eyebrows-angle-up':.05,"),("'mouth/mouth-angles-up':.12","'mouth/mouth-angles-up':.30"),("'eyes/*-eye-scale-incr':.10","'eyes/*-eye-scale-incr':.20"),("'mouth/mouth-upperlip-volume-incr':.12","'mouth/mouth-upperlip-volume-incr':.20"),("'mouth/mouth-lowerlip-volume-incr':.08","'mouth/mouth-lowerlip-volume-incr':.15"))
zm('obsada_groomer.py',("groomer=dict(ziarno=11,plec=0,wiek=.50","groomer=dict(ziarno=11,asym=.6,plec=0,wiek=.44"),("'nose/nose-hump-incr':.10,'cheek/*-cheek-bones-incr':.25,'mouth/mouth-scale-horiz-incr':.18,'mouth/mouth-laugh-lines-in':.25,'chin/chin-prominent-incr':.12,'eyes/*-eye-eyefold-down':.15,","'nose/nose-scale-vert-decr':.15,'nose/nose-point-width-decr':.15,'cheek/*-cheek-bones-incr':.2,'cheek/*-cheek-volume-incr':.12,'mouth/mouth-scale-horiz-incr':.12,'mouth/mouth-cupidsbow-incr':.2,'chin/chin-triangle':.25,'head/head-scale-horiz-decr':.12,"),("oczy='brown',brwi='eyebrow010',blisko=1","oczy='brownlight',brwi='eyebrow008',blisko=1"))
# linia czola: osobny zestaw z zanikiem krycia
s=open(D+'ludzie_wlosy.py',encoding='utf-8').read()
z("    def slerp(a,b,t):","""    def add2(p,wt,a,gr):                                 # pasma od linii wlosow osobno (polprzezroczyste nasady)
        u=el_nad(p[:,0])[0]; b=u<rng.uniform(4,9,len(u)); add(p[~b],wt[~b],a[~b],gr); add(p[b],wt[b],a[b],gr*.8,'linia')
    def slerp(a,b,t):""")
z("add(p,np.zeros((n,K)),a,.00078)","add2(p,np.zeros((n,K)),a,.00078)"); z("add(p,np.zeros((n,K)),a,.00076)","add2(p,np.zeros((n,K)),a,.00076)")
z("rng.random(n)],1),.00074); meszek(500","rng.random(n)],1),.00074); meszek(500"); s=s.replace("*.75; add(p,wt,np.stack([1-(1-lay)","*.75; add2(p,wt,np.stack([1-(1-lay)")
z("rng.random(n)*.8],1),gr)\n    def luzne","rng.random(n)*.8],1),gr,'pasmo')\n    def luzne")
z("def meszek(n,kier_f,L=.030,gr=.00034)","def meszek(n,kier_f,L=.030,gr=.00026)"); z("meszek(900,","meszek(1500,")
# upiecie: wieksze zroznicowanie kosmykow
z("ci,cs=pukle(q,int(n/26));","ci,cs=pukle(q,int(n/26)); c2,_=pukle(cs,46); d2=rng.normal(size=46);"); z("+.0045*luz*np.sin(cr[ci,2]*6.28+3)","+.0040*luz*np.sin(cr[ci,2]*6.28+3)+.0030*luz*d2[c2[ci]]"); z("a=np.stack([1-(1-lay)*hl[:,0],cr[ci,0],","a=np.stack([1-(1-lay)*hl[:,0],np.clip(.5+.22*d2[c2[ci]]+.7*(cr[ci,0]-.5)*.8,0,1),")
z("rng.uniform(-.7,.7,n)","rng.uniform(-.7,.7,n)")
open(D+'ludzie_wlosy.py','w',encoding='utf-8').write(s)
zm('ludzie.py',("N=m['nz'] if 'nz' in m else normalne(v,f)","N=m['nz'] if 'nz' in m else normalne(v,f)"))
zm('tekstury_ludzi.py',("wor=pr*G(.29,7.165,.095,.034)*(.55+.6*st)","okol=(pr*G(.30,7.31,.155,.105))[...,None]; cel_=np.median(a[(pr*G(.36,6.99,.10,.10))>.6],0); gl0=np.stack([gf(a[...,c],22) for c in range(3)],-1); a=a+(cel_*np.array([1.0,.985,.975])-gl0)*okol*(.80-.35*st)*(1 if not ciem else .5); wor=pr*G(.29,7.165,.095,.034)*(.12+.8*st)"),
("np.array([.03,.075,.06])","np.array([.005,.03,.025])"),("b=np.clip(g*.52+a*.48,0,1)*.74","b=np.clip(g*.40+a*.60,0,1)*1.22"),("w=np.clip(l[...,None]*np.array([.98,.945,.93]),0,.86)","w=np.clip(l[...,None]*np.array([1.04,1.015,1.0])+.05,0,.93)"))
