# Eksport siadu: siatka i pole czesania w pozie z gry (pod/poza_doodle.txt) w formacie pies_charlie -> strzyzenie_doodle/baza/pies_wzor
import json,numpy as np,sys
K='D:/gra/groomer_prace/B/'; WY='D:/gra/strzyzenie_doodle/baza/pies_wzor'; J=json.load(open(K+'dane/zwierz/pies_doodle.json')); BI=open(K+'dane/zwierz/pies_doodle.bin','rb').read(); g=lambda a:np.frombuffer(BI,a[2],a[1],a[0])
B=[]
for l in open(K+'pod/poza_doodle.txt'):
    q=l.split()
    if q[0]=='B': B.append(list(map(float,q[1:])))
    if q[0]=='T': T=np.array(list(map(float,q[1:]))).reshape(4,3)
B=np.array(B).reshape(-1,3,4); G=lambda p:np.stack([p[...,0],p[...,2],-p[...,1]],-1); Z=lambda p:np.stack([p[...,0],-p[...,2],p[...,1]],-1)
def M(bi,bw): bi=bi.reshape(-1,4).astype(int); bw=bw.reshape(-1,4)/255.; bw=bw/bw.sum(1,keepdims=True); return (B[bi]*bw[...,None,None]).sum(1)
def pkt(m,p): return Z((np.einsum('nij,nj->ni',m[:,:,:3],G(p))+m[:,:,3])@T[:3]+T[3])
def wek(m,v): v=Z(np.einsum('nij,nj->ni',m[:,:,:3],G(v))@T[:3]); return v/np.maximum(np.linalg.norm(v,axis=1,keepdims=True),1e-9)
nz=[k['n'] for k in J['kosci']]; mp=np.arange(256)
for i,n in enumerate(nz):
    if n.startswith('palp_'): mp[i]=nz.index('lapa_'+n[-1])
    if n.startswith('palt_'): mp[i]=nz.index('stopa_'+n[-1])
BIN=bytearray()
def dop(a): a=np.ascontiguousarray(a); o=len(BIN); BIN.extend(a.tobytes()); BIN.extend(b'\0'*(-len(BIN)%4)); return [o,a.size,a.dtype.name]
f3=lambda a:g(a).reshape(-1,3).astype(float); S=[]; dx=None
c=next(d for d in J['siatki'] if d['n']=='cialo'); mC=M(g(c['bi']),g(c['bw']).astype(float)); P0=f3(c['p']); Pc=pkt(mC,P0); sx=float((Pc[:,0].min()+Pc[:,0].max())/2)*0+float(np.median(Pc[:,0])); PR=np.array([sx+.02,0,min(0,Pc[:,2].min())]); print('min z',Pc[:,2].min().round(4),'wymiar',np.ptp(Pc,0).round(3))
for d in J['siatki']:
    if d['m']=='obroza': continue
    m=M(g(d['bi']),g(d['bw']).astype(float)); q=dict(n=d['n'],m=d['m'],p=dop((pkt(m,f3(d['p']))-PR).astype(np.float32)),nr=dop(wek(m,f3(d['nr'])).astype(np.float32)),i=dop(g(d['i'])),bi=dop(mp[g(d['bi'])].astype(np.uint8)),bw=dop(g(d['bw'])))
    for k in('k','uv'):
        if k in d: q[k]=dop(g(d[k]))
    S.append(q)
w=J['wlosy']; n=w['n']; sg=w['seg']; pk=g(w['pk']).reshape(n,sg); X=np.stack([pk&1023,(pk>>10)&1023,(pk>>20)&1023],-1)/511.5-1; e=Z(X)[:,min(sg-1,int(sg*.7))]; nr=g(w['nr']).reshape(-1,3)/127.; h=(e*nr).sum(1); u=np.clip(h/np.maximum(np.linalg.norm(e,axis=1),1e-6)*1.4,.1,.95); e=e-nr*h[:,None]; m=M(g(w['bi']),g(w['bw']).astype(float)); a8=lambda v:dop((v*127).round().astype(np.int8))
W=dict(n=n,p=dop((pkt(m,f3(w['p']))-PR).astype(np.float32)),nr=a8(wek(m,nr)),g=a8(wek(m,e)),d=dop(g(w['d'])),L=dop(g(w['L'])),u=dop((u*255).astype(np.uint8)),k=dop(g(w['k'])),s=dop(g(w['s'])),bi=dop(mp[g(w['bi'])].astype(np.uint8)),bw=dop(g(w['bw'])))
def przen(p): i=int(np.argmin(np.linalg.norm(P0-np.array(p),axis=1))); return (pkt(mC[i:i+1],np.array([p],float))[0]-PR).tolist(),i
oc=[]
for v,k in zip(J['oczy'],('oko_l','oko_p')): i=nz.index(k) if k in nz else nz.index('glowa'); p=(pkt(B[i:i+1],np.array([v[:3]],float))[0]-PR); oc.append([*p.tolist(),v[3]])
pu=J['punkty']; pu=dict(uszy=[przen(p)[0] for p in pu['uszy']],pazury=[[b.replace('palp','lapa').replace('palt','stopa'),*przen((x,y,.012))[0][:2]] for b,x,y in pu['pazury']],nos=przen(pu['nos'])[0],glowa=przen(pu['glowa'])[0],srodek=Pc.mean(0).tolist())
st=[]
for s in J['strefy']: c_,i=przen(s['c']); st.append(dict(n=s['n'],c=c_,a=wek(mC[i:i+1],np.array([s['a']]))[0].tolist(),b=wek(mC[i:i+1],np.array([s['b']]))[0].tolist(),r=s['r']))
KO=[dict(n=k['n'],r=k['r'],p=(pkt(B[i:i+1],np.array([k['p']],float))[0]-PR).tolist()) for i,k in enumerate(J['kosci'])]
import os; open(WY+'.bin.tmp','wb').write(BIN); fj=open(WY+'.json.tmp','w'); json.dump(dict(kosci=KO,siatki=S,rl=J['rl'],wlosy=W,oczy=oc,strefy=st,punkty=pu,parametry=J['parametry'],bin=len(BIN),skora_l=1),fj); fj.close(); os.replace(WY+'.bin.tmp',WY+'.bin'); os.replace(WY+'.json.tmp',WY+'.json'); print('ZAPIS',WY,len(BIN)/1e6,'oczy',np.round(oc,3).tolist(),'nos',np.round(pu['nos'],3))
