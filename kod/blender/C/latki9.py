exec(open('D:/gra/groomer_prace/C/blender/latki.py',encoding='utf-8').read().split('# ---- baza')[0])
zm('tkaniny.py',("m['f']=f; m.pop('dv',None); return wybierz(m,[k for k,x in ok if x>=-.1])","""m['f']=f; m.pop('dv',None); D_=dict(ok); zy={k for k,x in ok if x>=-.1}; us=0
    for _ in range(4):                                   # waskie obrzeze zawiniete na grubosc materialu
        be={}
        for k in zy:
            q=f[k]
            for a,b in zip(q,q[1:]+q[:1]): be.setdefault((min(a,b),max(a,b)),[]).append(k)
        zl={x[0] for x in be.values() if len(x)==1 and D_[x[0]]<.62}
        if not zl: break
        zy-=zl; us+=len(zl)
    print('OBRZEZE',us); return wybierz(m,sorted(zy))"""))
zm('ludzie.py',("pin=np.maximum(gl(.80,.93,np.abs(u_))*(w_<=2),","pin=np.maximum(np.maximum(gl(.55,.93,np.abs(u_)),.45)*np.exp(-(w_/2.6)**2),"))
