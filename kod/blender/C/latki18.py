exec(open('D:/gra/groomer_prace/C/blender/latki.py',encoding='utf-8').read().split('# ---- baza')[0])
R='D:/gra/groomer_prace/C/'
zm('tkaniny.py',("def oczysc(m,B):","def oczysc(m,B,tylko=None):"),("zy={k for k,x in ok if x>=-.1}; us=0","wol=lambda k:tylko is None or tylko(v[f[k]].mean(0)); zy={k for k,x in ok if x>=-.1 or not wol(k)}; us=0"),("if len(x)==1 and D_[x[0]]<.62}","if len(x)==1 and D_[x[0]]<.62 and wol(x[0])}"))
zm('ludzie.py',("m if (KUR and n!='dol') or (kat in('male_casualsuit03','female_elegantsuit01') and n=='gora') else oczysc(m,BC_)","m if KUR and n!='dol' else oczysc(m,BC_,(lambda c:abs(c[0])>.24*H) if kat in('male_casualsuit03','female_elegantsuit01') and n=='gora' else None)"),
("'gora':(1.045,1.045,1.075)","'gora':(1.055,1.055,1.115)"),("'dol':(1.012,1.012,1.055)","'dol':(1.014,1.014,1.085)"),("zgin={'dol':1.2,'gora':.15,","zgin={'dol':.9,'gora':.08,"),
("dodaj('tasmy','tasma',ao(TAs,18));","ao(TAs,18); TAs['ao']=.45+.55*TAs['ao']; dodaj('tasmy','tasma',TAs);"))
s=open(D+'ludzie_wlosy.py',encoding='utf-8').read()
def z(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
z("[32,33,33,25,8,-10,-3,-10,-25,-30,-31]","[27.5,28.5,29.5,22,6,-10,-3,-10,-25,-30,-31]")
z("m=gl(0,.10,gora-Y_)","m=gl(.73,.66,X_)*gl(0,.10,gora-Y_)"); z("rng.random(n)],1),.00042,'broda')","rng.random(n)],1),.00058,'broda')")
z("        # zlagodzenie zalamania na wysokosci szczeki","""        # wlosy omijaja twarz: im nizej, tym dalej na bok
        s0_=np.where(q[:,0]>px,1.,-1.)[:,None]; w_=p-Ce; hr=np.hypot(w_[...,0],w_[...,1]); az_=np.abs(np.arctan2(w_[...,0],-w_[...,1])); el_=np.degrees(np.arctan2(w_[...,2],hr)); am=np.radians(70+9*lay[:,None]+5*(cr[ci,2][:,None]-.5))*gl(40,6,el_)*gl(-88,-70,el_); zl_=(az_<am)&(np.arange(K)[None]>0); az2=np.where(zl_,am,az_); dn=np.stack([np.sin(az2)*s0_*hr,-np.cos(az2)*hr,w_[...,2]],-1); rn=np.linalg.norm(dn,axis=-1); dd=nrm(dn); lm=prom(dd)+off[:,None]; dn=dd*np.where(el_>-60,np.maximum(rn,lm),rn)[...,None]; p=np.where(zl_[...,None],Ce+dn,p)
        for _ in range(3): p[:,1:-1]=p[:,1:-1]*.5+(p[:,:-2]+p[:,2:])*.25
        # zlagodzenie zalamania na wysokosci szczeki""")
open(D+'ludzie_wlosy.py','w',encoding='utf-8').write(s)
s=open(R+'src/Ludzie/CzDane.cs',encoding='utf-8').read(); a='new Color(.955f,.925f,.90f)'; assert a in s; s=s.replace(a,'new Color(.915f,.87f,.835f)'); open(R+'src/Ludzie/CzDane.cs','w',encoding='utf-8').write(s)
