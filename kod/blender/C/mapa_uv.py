# UV -> polozenie w neutralnym ciele bazowym (dm; x bok, y gora, z przod): wspolna mapa dla wszystkich skor
import numpy as np
P='D:/gra/blender_wagon12/postacie/baza/mpfb/3dobjs/base.obj'; n=2048
def main():
    v,t,F,g=[],[],[],''
    for l in open(P):
        s=l.split()
        if not s: continue
        if s[0]=='v': v.append([float(x) for x in s[1:4]])
        elif s[0]=='vt': t.append([float(x) for x in s[1:3]])
        elif s[0]=='g': g=s[1]
        elif s[0]=='f' and g=='body': q=[c.split('/') for c in s[1:]]; F+=[(q[0],q[i],q[i+1]) for i in range(1,len(q)-1)]
    v=np.array(v,np.float32); t=np.array(t,np.float32); M=np.zeros((n,n,4),np.float32)
    for f in F:
        i=[int(c[0])-1 for c in f]; u=t[[int(c[1])-1 for c in f]]*[n,n]; u[:,1]=n-u[:,1]; a,b=np.floor(u.min(0)-1.5).astype(int),np.ceil(u.max(0)+1.5).astype(int); a=np.maximum(a,0); b=np.minimum(b,n)
        if (b<=a).any(): continue
        x,y=np.meshgrid(np.arange(a[0],b[0])+.5,np.arange(a[1],b[1])+.5); d=(u[1,1]-u[2,1])*(u[0,0]-u[2,0])+(u[2,0]-u[1,0])*(u[0,1]-u[2,1])
        if abs(d)<1e-9: continue
        p=((u[1,1]-u[2,1])*(x-u[2,0])+(u[2,0]-u[1,0])*(y-u[2,1]))/d; q=((u[2,1]-u[0,1])*(x-u[2,0])+(u[0,0]-u[2,0])*(y-u[2,1]))/d; r=1-p-q; m=np.minimum(np.minimum(p,q),r)>-.12; w=np.stack([p,q,r],-1)[m]; o=w@v[i]; M[y[m].astype(int),x[m].astype(int)]=np.concatenate([o,np.ones((len(o),1))],1)
    np.save('D:/gra/groomer_prace/C/blender/pod/mapa.npy',M)
if __name__=='__main__': main()
