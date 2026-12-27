import re
D='D:/gra/groomer_prace/C/blender/'
def zm(p,*par):
    s=open(D+p,encoding='utf-8').read()
    for a,b in par:
        assert s.count(a)==1,(p,s.count(a),a[:90]); s=s.replace(a,b)
    open(D+p,'w',encoding='utf-8').write(s)
# ---- baza: mniej lalkowata, asymetria, nowe morfy
zm('ludzie_baza.py',
("'mouth/mouth-angles-up':.25","'mouth/mouth-angles-up':.12"),("'mouth/mouth-upperlip-volume-incr':.30,'mouth/mouth-lowerlip-volume-incr':.20,'eyes/*-eye-scale-incr':.28","'mouth/mouth-upperlip-volume-incr':.12,'mouth/mouth-lowerlip-volume-incr':.08,'eyes/*-eye-scale-incr':.10"),("'nose/nose-scale-horiz-decr':.30,'nose/nose-width2-decr':.2","'nose/nose-scale-horiz-decr':.16"),
("        for sc,w in cele:\n            if w>1e-4:","""        r_=np.random.default_rng(D.get('ziarno',5)); As=['asym-brown-1','asym-brown-2','asym-cheek-1','asym-cheek-2','asym-eye-1','asym-eye-3','asym-eye-6','asym-jaw-1','asym-jaw-2','asym-mouth-1','asym-mouth-2','asym-nose-1','asym-nose-2','asym-nose-4','asym-ear-1','asym-temple-1']
        for a_ in As: cele.append(('asym/%s-%s'%(a_,'lr'[r_.integers(2)]),float(np.clip(abs(r_.normal(0,.17)),0,.34))*D.get('asym',1)))
        for sc,w in cele:
            if w>1e-4:"""),
("s.MOR={'mrugnij'","k2=lambda n:c(U+'eye'+n%'left')+c(U+'eye'+n%'right') if n[0]=='-' else c(U+'eyebrows-'+n%'left')+c(U+'eyebrows-'+n%'right'); s.MOR={'mrugnij'"),
("+c(U+'eyebrows-right-inner-up')*.7)*sk}","""+c(U+'eyebrows-right-inner-up')*.7)*sk,
         'zlosc':(k2('%s-down')*1.0+c(U+'mouth-compression')*.55+c(U+'nose-compression')*.45+k2('-%s-slit')*.35+c(U+'mouth-depression')*.25)*sk,'brwi':(k2('%s-up')*.9+k2('-%s-opened-up')*.35)*sk,'oo':(c(U+'mouth-pursing')*.75+c(U+'mouth-protusion')*.45+c(U+'mouth-open')*.12)*sk,'ee':(c(U+'mouth-retraction')*.7+c(U+'mouth-part-later')*.35)*sk,'wargi':c(U+'mouth-compression')*sk*.8,'poliki':(k2('-%s-slit')*.45+c(U+'mouth-upward-retraction')*.10+c(U+'nose-left-elevation')*.15+c(U+'nose-right-elevation')*.15)*sk}"""))
