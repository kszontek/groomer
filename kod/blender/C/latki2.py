import re; exec(open('D:/gra/groomer_prace/C/blender/latki.py',encoding='utf-8').read().split('# ---- baza')[0])
s=open(D+'obsada_groomer.py',encoding='utf-8').read()
TW=dict(
groomer="{'hands/*-hand-fingers-diameter-decr':.55,'hands/*-hand-fingers-length-incr':.25,'head/head-oval':.35,'nose/nose-point-up':.18,'nose/nose-hump-incr':.10,'cheek/*-cheek-bones-incr':.25,'mouth/mouth-scale-horiz-incr':.18,'mouth/mouth-laugh-lines-in':.25,'chin/chin-prominent-incr':.12,'eyes/*-eye-eyefold-down':.15,'eyes/*-eye-corner2-up':.10}",
k1="{'cheek/*-cheek-bones-incr':.35,'head/head-oval':.45,'nose/nose-scale-vert-incr':.22,'nose/nose-width1-decr':.25,'nose/nose-curve-concave':.25,'mouth/mouth-upperlip-volume-incr':.25,'mouth/mouth-scale-horiz-incr':.10,'eyes/*-eye-trans-out':.12,'eyes/*-eye-eyefold-convex':.2,'chin/chin-height-incr':.12}",
k2="{'head/head-round':.35,'cheek/*-cheek-volume-incr':.30,'nose/nose-width3-incr':.30,'nose/nose-volume-incr':.18,'mouth/mouth-laugh-lines-in':.55,'mouth/mouth-scale-horiz-incr':.2,'eyes/*-eye-bag-incr':.35,'eyes/*-eye-corner2-down':.18,'eyes/*-eye-eyefold-down':.25,'head/head-age-incr':.15}",
k3="{'mouth/mouth-scale-horiz-incr':.12,'cheek/*-cheek-bones-incr':.3,'nose/nose-nostrils-width-incr':.12,'head/head-diamond':.25,'chin/chin-width-decr':.2,'eyes/*-eye-corner2-up':.2}",
k4="{'head/head-age-incr':.45,'mouth/mouth-laugh-lines-in':.7,'mouth/mouth-upperlip-volume-decr':.35,'mouth/mouth-angles-up':.2,'nose/nose-point-down':.3,'nose/nose-scale-depth-incr':.2,'cheek/*-cheek-trans-down':.35,'eyes/*-eye-bag-incr':.45,'eyes/*-eye-eyefold-down':.35,'ears/*-ear-lobe-incr':.4}",
k5="{'head/head-round':.2,'nose/nose-scale-horiz-decr':.15,'mouth/mouth-cupidsbow-incr':.3,'chin/chin-triangle':.25,'eyes/*-eye-epicanthus-in':.2,'cheek/*-cheek-volume-incr':.15}",
k6="{'nose/nose-hump-incr':.28,'nose/nose-scale-depth-incr':.2,'cheek/*-cheek-bones-incr':.35,'head/head-rectangular':.35,'chin/chin-width-incr':.25,'mouth/mouth-lowerlip-volume-incr':.3,'mouth/mouth-scale-horiz-incr':.25,'eyes/*-eye-trans-in':.08,'mouth/mouth-dimples-in':.4}",
k7="{'chin/chin-width-incr':.22,'chin/chin-prominent-incr':.15,'nose/nose-hump-incr':.15,'nose/nose-scale-vert-incr':.15,'eyebrows/eyebrows-trans-down':.2,'mouth/mouth-laugh-lines-in':.25}",
k8="{'nose/nose-hump-incr':.35,'nose/nose-volume-incr':.3,'mouth/mouth-laugh-lines-in':.6,'eyes/*-eye-bag-incr':.5,'cheek/*-cheek-trans-down':.3,'head/head-age-incr':.35,'ears/*-ear-lobe-incr':.4,'eyebrows/eyebrows-trans-down':.2}")
Z=dict(groomer=11,k1=23,k2=31,k3=47,k4=52,k5=61,k6=77,k7=83,k8=95)
out=[]
for l in s.split('\n'):
    m=re.match(r' (\w+)=dict\(plec',l)
    if m and m[1] in TW:
        l=re.sub(r"twarz=\{.*?\}",'twarz='+TW[m[1]].replace('\\','\\\\'),l,1); l=l.replace('=dict(plec=','=dict(ziarno=%d,plec='%Z[m[1]],1)
        if m[1]=='groomer': l=l.replace('fartuch=1','fartuch=(41,49,72)')
    if l==')' and 'a1=dict' not in s:
        out+=[""" a1=dict(ziarno=104,plec=0,wiek=.46,miesnie=.45,waga=.38,wzrost=1.74,skora='young_caucasian_female',oczy='bluegreen',brwi='eyebrow004',twarz={'hands/*-hand-fingers-diameter-decr':.5,'head/head-triangular':.25,'cheek/*-cheek-bones-incr':.2,'cheek/*-cheek-volume-incr':.15,'nose/nose-point-up':.35,'nose/nose-scale-vert-decr':.25,'nose/nose-point-width-incr':.2,'mouth/mouth-dimples-in':.5,'mouth/mouth-scale-horiz-incr':.2,'eyes/*-eye-trans-out':.10,'eyes/*-eye-height2-incr':.15},ubrania=[('male_casualsuit06',F1),('shoes05',{'buty':'*'})],tex={'gora':('gladki',(222,228,222)),'dol':('dzins',(58,72,98),.6)},tkan=dict(gora=1,dol=2),fartuch=(52,98,94),rekawiczki=0,wlosy=dict(styl='kucyk',dl=.24,fala=.35,kol=(122,92,58),kon=(196,164,118)),piegi=.7),""",
""" a2=dict(ziarno=118,plec=0,wiek=.66,miesnie=.42,waga=.62,wzrost=1.64,skora='middleage_caucasian_female',oczy='brown',brwi='eyebrow008',okulary=1,twarz={'hands/*-hand-fingers-diameter-decr':.3,'head/head-round':.45,'head/head-fat-incr':.25,'cheek/*-cheek-volume-incr':.4,'nose/nose-volume-incr':.2,'nose/nose-width3-incr':.2,'mouth/mouth-laugh-lines-in':.45,'mouth/mouth-lowerlip-volume-incr':.25,'mouth/mouth-angles-up':.2,'eyes/*-eye-eyefold-down':.2,'eyes/*-eye-bag-incr':.2},ubrania=[('male_casualsuit03',F1),('shoes01',{'buty':'*'})],tex={'gora':('paski',(206,212,218),(176,188,202)),'dol':('dzins',(44,44,50),.45)},tkan=dict(gora=3,dol=3),fartuch=(104,42,50),rekawiczki=0,wlosy=dict(styl='dlugie',dl=.02,fala=.35,kol=(58,30,22),kon=(104,56,36),przedz=-.03)),""",
""" a3=dict(ziarno=131,plec=0,rasa='african',wiek=.54,miesnie=.62,waga=.46,wzrost=1.70,skora='middleage_african_female',oczy='brown',brwi='eyebrow003',twarz={'hands/*-hand-fingers-diameter-decr':.4,'head/head-oval':.4,'nose/nose-scale-horiz-decr':.15,'mouth/mouth-scale-horiz-incr':.25,'mouth/mouth-dimples-in':.3,'cheek/*-cheek-bones-incr':.4,'chin/chin-width-incr':.12,'eyes/*-eye-corner2-up':.12},ubrania=[('male_worksuit01',{'gora':[1],'dol':[0,2,3,4]}),('shoes06',{'buty':'*'})],tex={'gora':('gladki',(206,150,60)),'dol':('dzins',(88,104,124),.55)},tkan=dict(gora=1,dol=2),rekawiczki=0,wlosy=dict(styl='kok2',kol=(22,17,15),kon=(44,31,24))),"""]
    out.append(l)
open(D+'obsada_groomer.py','w',encoding='utf-8').write('\n'.join(out))
# ---- ludzie.py: symulacja tkanin
zm('ludzie.py',("from ludzie_wlosy import fryzura","from ludzie_wlosy import fryzura\nfrom tkaniny import *\nfrom wloski import rzesy_brwi"),
("SPD=any(","""# ---- symulacja tkanin (kolejnosc: spodnie, gora, kurtka)
def pin_ubr(n,kat,v):
    zn=G['neck_01'][2]; zb=G['spine_01'][2]
    if n=='dol': return gl(zn-.20*H,zn-.10*H,v[:,2]) if kat=='male_worksuit01' else gl(v[:,2].max()-.045,v[:,2].max()-.012,v[:,2])
    r=np.hypot(v[:,0],v[:,1]-G['neck_01'][1]); return gl(.115*H,.080*H,r)*gl(zn-.13*H,zn-.07*H,v[:,2])
kolej={'dol':0,'gora':1,'kurtka':2}; CB=wybierz(cb,body); CB=dict(v=CB['v'],f=CB['f']); KOL=[CB]; ubr2=[]
for kat,n,m in ubr:
    if not kat.startswith('shoes'): m=podziel(podziel(m))
    ubr2.append((kat,n,m))
ubr=ubr2
if not D.get('bez_sym'):
    for kat,n,m in sorted([u for u in ubr if not u[0].startswith('shoes')],key=lambda u:kolej[u[1]]):
        v=m['v']; nad_={'dol':(1.012,1.012,1.055),'gora':(1.05,1.05,1.05),'kurtka':(1.02,1.02,1.03)}[n]; nad_=D.get('nadmiar',{}).get(n,nad_)
        if kat=='female_elegantsuit01' and n=='dol': nad_=(1.0,1.0,1.02)
        m['v']=symuluj(m,KOL,pin_ubr(n,kat,v),v*np.array(nad_),klatek=30,masa={'dol':.45,'gora':.18,'kurtka':.5}[n],rozc={'dol':30,'gora':14,'kurtka':30}[n],zgin={'dol':1.2,'gora':.15,'kurtka':1.5}[n]); wygladz(m,1,.35,True); KOL.append(dict(v=m['v'],f=m['f']))
SPD=any("""),
("NZ=64; NA=181","NZ=108; NA=181"),("    NU=72\n","    NU=112\n"),
("rr+=.0075+dol*.020+(.010*dol)*","rr+=.0065+dol*.012+(.007*dol)*"),
("    F_['w']=wagi_f(F_['v']); wygladz","""    u_=np.tile(np.linspace(-1,1,NU+1),NZ+1); w_=np.repeat(np.arange(NZ+1),NU+1); iz_=int(np.argmin(np.abs(Zs-zp))); pin=np.maximum(gl(.80,.93,np.abs(u_))*(w_<=2),gl(.93,.985,np.abs(u_))*np.exp(-((w_-iz_)/2.2)**2)); pin=np.maximum(pin,(w_<=1)*.0)
    if not D.get('bez_sym'):
        F_['v']=symuluj(F_,KOL,pin,F_['v']*np.array([1.035,1.035,1.012]),klatek=42,masa=.42,rozc=35,zgin=1.6,grub=.003,tarcie=6); wygladz(F_,1,.4,True)
    F_['w']=wagi_f(F_['v']); wygladz"""),
("f2=dict(F_); f2['uv']=F_['uv']; f2=ao(f2,20,osl=()); fo=podziel(f2);","f2=dict(F_); f2['uv']=F_['uv']; f2=ao(f2,14,osl=()); f2['buj']=(gl(zp-.04,zd,F_['v'][:,2])*.85).astype(np.float32); fo=brzeg_wew(f2,.012,.0016);"),
("TAs['w']=np.where(","TAs['buj']=(gl(zp-.01,zp-.30,TAs['v'][:,2])*(TAs['v'][:,1]>tyl[1]-.012)).astype(np.float32); TAs['w']=np.where("),
("    ao(m,24,osl=KAPT); m=podziel(m)\n    if n=='gora' and not","    ao(m,18,osl=KAPT); m=podziel(m) if kat.startswith('shoes') else brzeg_wew(m)\n    if 0 and n=='gora' and not"),
("dodaj('brwi','brwi',podziel(C.ubierz('eyebrows/'+D['brwi'],True)),1); dodaj('rzesy','rzesy',podziel(C.ubierz('eyelashes/eyelashes0%d'%(1 if D['plec'] else D.get('rzesy',2)),True)),1);","RB=rzesy_brwi(C,D,glowa,oc,rng); [dodaj(n_,m_,x_,1) for n_,m_,x_ in RB];"),
("zb['mo'].pop('usmiech'); zb['mo'].pop('smutek'); zb['mo'].update(usmiech=zb['v']*0,smutek=zb['v']*0);","zb['mo']={'usta':zb['mo']['usta']};"),
("ka[:,3]=255;","ka[:,2]=255*np.clip(m['buj'][wv],0,1) if 'buj' in m else 0; ka[:,3]=255;"),
("            for k,x in m['mo'].items(): x=ob(x[wv]); s=float(max(np.abs(x).max(),1e-5)); e['mo'][k]=[s,dop((x/s*32767).round().astype(np.int16))]".replace('            for','        for',1),"        for k,x in m['mo'].items(): x=ob(x[wv]); s=float(max(np.abs(x).max(),1e-5)); q_=np.nonzero(np.abs(x).max(1)>s*.002)[0]; e['mo'][k]=[s,dop(q_.astype(np.uint32)),dop((x[q_]/s*32767).round().astype(np.int16))]"),
)
