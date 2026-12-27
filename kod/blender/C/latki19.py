exec(open('D:/gra/groomer_prace/C/blender/latki.py',encoding='utf-8').read().split('# ---- baza')[0])
zm('ludzie.py',("P[C.F[i]][:,2].mean()>G['neck_01'][2]+.035*H and C.wk(W,'head','neck')[C.F[i]].mean()>.6]","P[C.F[i]][:,2].mean()>G['neck_01'][2]+.012*H and C.wk(W,'head','neck')[C.F[i]].mean()>.45]"),
("r2['mo']={}; dodaj('glowa'","""r2['mo']={}; be_={}
for k,q in enumerate(r2['f']):                          # dno szyi, widoczne tylko z 1. osoby (glowa ukryta)
    for i,(a,b) in enumerate(zip(q,q[1:]+q[:1])): be_.setdefault((min(a,b),max(a,b)),[]).append((k,i,a,b))
sz_=[x[0] for x in be_.values() if len(x)==1 and all(r2['v'][j][2]>G['neck_01'][2]-.05 and math.hypot(r2['v'][j][0],r2['v'][j][1]-G['neck_01'][1])<.10*H for j in x[0][2:])]
if sz_:
    iv_=sorted({j for x in sz_ for j in x[2:]}); n0_=len(r2['v']); c_=r2['v'][iv_].mean(0)-np.array([0,0,.012]); uc_=r2['uv'][sz_[0][0]][sz_[0][1]]
    for k in list(r2):
        if isinstance(r2[k],np.ndarray) and len(r2[k])==n0_: r2[k]=np.concatenate([r2[k],r2[k][iv_].mean(0,keepdims=True).astype(r2[k].dtype)])
    r2['v'][-1]=c_; r2['nz'][-1]=(0,0,1)
    if 'ao' in r2: r2['ao'][-1]=.30
    for k,i,a,b in sz_: r2['f'].append([b,a,n0_]); r2['uv'].append([uc_]*3)
    print('SZYJA',len(sz_))
dodaj('glowa'"""))
