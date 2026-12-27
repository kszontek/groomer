exec(open('D:/gra/groomer_prace/C/blender/latki.py',encoding='utf-8').read().split('# ---- baza')[0])
zm('ludzie.py',("FR=fryzura(C,glowa,D,rng,bvh(*[u[2] for u in ubr],reszta));","""import pickle
WL=dict(id=ID,D={k:v for k,v in D.items() if k not in('twarz',)},H=H,P=P.copy(),V0=C.V0.copy(),NV=C.NV,gf=sorted(gs),F=[list(q) for q in C.F],hw=C.wk(C.W,'head').astype(np.float32),st={k:np.array(C.st(k)) for k in('l-eye','r-eye','neck')},G={k:np.array(v) for k,v in G.items()},glowa=dict(v=glowa['v'].copy(),f=[list(q) for q in glowa['f']],uv=glowa['uv']),cial=[(np.array(u[2]['v']),[list(q) for q in u[2]['f']]) for u in ubr]+[(reszta['v'].copy(),[list(q) for q in reszta['f']])])
FR=fryzura(C,glowa,D,rng,bvh(*[u[2] for u in ubr],reszta));"""),
("# ---- zapis (przod -> +X)","WL['siatki']=[(n,mt,np.array(m['v'],np.float32),[list(q) for q in m['f']],m.get('uv')) for n,mt,m,gl_,o in SI]; pickle.dump(WL,open('D:/gra/groomer_prace/C/blender/pod/wl_%s.pkl'%ID,'wb'))\n# ---- zapis (przod -> +X)"))
