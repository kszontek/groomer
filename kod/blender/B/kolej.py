# kolej.py: kolejnosc pasm wg widocznosci (AO przy koncu): LOD bierze poczatek listy, wiec najpierw odpadaja pasma zakopane pod innymi. Losowa, wiec kazdy poczatek listy jest rozlozony po calym ciele.
import numpy as np
def kolej(ao4,L,ziarno=5):                       # ao4 (n,4) 0..1 -> permutacja
    v=np.maximum(ao4[:,2],ao4[:,3])*.7+ao4[:,1]*.3; q=np.clip(v/np.percentile(v,80),0,1.2); w=.03+q**2.2
    u=np.random.default_rng(ziarno).random(len(v)); return np.argsort(-np.log(np.maximum(u,1e-12))/w,kind='stable')
if __name__=='__main__':
    import json,sys
    for g in sys.argv[1:]:
        f='dane/zwierz/pies_%s'%g; J=json.load(open(f+'.json')); B=bytearray(open(f+'.bin','rb').read()); W=J['wlosy']; n=W['n']
        if W.get('kolej'): print(g,'juz'); continue
        def T(k): o,m,t=W[k]; return np.frombuffer(B,t,m,o).reshape(n,-1).copy()
        p=kolej(T('ao4')/255.,T('L'))
        for k in('pk','ls','ao4','p','nr','d','L','k','s','bi','bw'): a=T(k)[p]; o=W[k][0]; b=a.tobytes(); B[o:o+len(b)]=b
        W['kolej']=1; open(f+'.bin','wb').write(B); json.dump(J,open(f+'.json','w')); print(g,n)
