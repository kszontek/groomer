exec(open('D:/gra/groomer_prace/C/blender/latki.py',encoding='utf-8').read().split('# ---- baza')[0])
zm('ludzie.py',("r=np.hypot(v[:,0],v[:,1]-G['neck_01'][1]); return gl(.115*H,.080*H,r)*gl(zn-.13*H,zn-.07*H,v[:,2])","""r=np.hypot(v[:,0],v[:,1]-G['neck_01'][1]); p=gl(.115*H,.080*H,r)*gl(zn-.13*H,zn-.07*H,v[:,2])
    if kat in('male_casualsuit03','female_elegantsuit01'): p=np.maximum(p,gl(.055,.026,np.abs(v[:,0]))*(v[:,1]<G['spine_02'][1]-.02)*.97)   # zapieta plisa guzikow
    return p"""),
("    if not kat.startswith('shoes'): m=podziel(podziel(oczysc(m,BC_)))\n","    KUR=any(u[1]=='kurtka' for u in ubr)\n    if not kat.startswith('shoes'): m=podziel(podziel(m if (KUR and n!='dol') or (kat in('male_casualsuit03','female_elegantsuit01') and n=='gora') else oczysc(m,BC_)))\n"),
("        v=m['v']; nad_=","        if n!='dol' and any(u[1]=='kurtka' for u in ubr): KOL.append(dict(v=m['v'],f=m['f'])); continue\n        v=m['v']; nad_="),
("m=podziel(m) if kat.startswith('shoes') else brzeg_wew(m)","m=podziel(m) if kat.startswith('shoes') else m if (n!='dol' and any(u[1]=='kurtka' for u in ubr)) or (n=='gora' and kat in('male_casualsuit03','female_elegantsuit01')) else brzeg_wew(m)"))
s=open(D+'ludzie_wlosy.py',encoding='utf-8').read()
def z(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
z("q=losuj(n,m_sk); ci,cs=pukle(q,420);","q=losuj(n,lambda q:(lambda u,a,e:(u>-1.5+8*rng.random(len(q))**2.2)&((u>1.5)|(np.degrees(np.abs(a))<18)|(np.degrees(np.abs(a))>100))&(np.linalg.norm(q-Ce,axis=1)-prom(nrm(q-Ce))<.013)&np.array([kdu.find(Vector(x))[2]>.007 for x in q])&(rng.random(len(q))<np.where((np.abs(q[:,0]-px)<.022)&(q[:,2]>Ce[2]+.03),1.,.42)))(*el_nad(q))); ci,cs=pukle(q,420);")
z("[6.93,6.95,6.86,6.74,6.86,7.25,7.25]","[6.80,6.80,6.72,6.66,6.80,7.20,7.20]"); z("was=gl(0,.06,6.97-Y_)","was=gl(0,.05,6.885-Y_)"); z("n=6500\n","n=15000\n"); z("L=D['broda']*rng.uniform(.6,1.1,n)","L=D['broda']*rng.uniform(.45,1.05,n)")
z("e*np.array([.4,.35,.0])+rng.normal(size=(n,3))*.16","e*np.array([.35,.28,.0])+rng.normal(size=(n,3))*.24"); z("(.50*s-.30*s*s)","(.38*s-.26*s*s)"); z("rng.random(n)],1),.00075,'broda')","rng.random(n)],1),.00042,'broda')")
open(D+'ludzie_wlosy.py','w',encoding='utf-8').write(s)
zm('wloski.py',("(.000085 if not M_ else .00010)*np.array([.9,1,.85,.6,.2])","(.000105 if not M_ else .000115)*np.array([.8,1,.9,.65,.2])"),("(620 if M_ else 430)","(760 if M_ else 560)"))
zm('tekstury_ludzi.py',("a=np.where(m[...,None],a,s); zap('skora_'+i,np","""
    if 'african' not in D['skora']: s0=a[m].mean(0); ce=np.array([.77,.605,.525]) if D['plec'] else np.array([.80,.635,.56]); a=a*(1+(ce/s0-1)*(.75 if D['plec'] else .35)); s=a[m].mean(0)
    a=np.where(m[...,None],a,s); zap('skora_'+i,np"""))
zm('obsada_groomer.py',("broda=.011","broda=.0085"),("broda=.0035","broda=.0040"))
