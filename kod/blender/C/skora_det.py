# skora_det.webp: kafel mikroreliefu skory: RG = normalna, B = zaglebienia (1 = plasko), A = zmiennosc barwy/polysku
import sys; sys.argv=['x']; sys.path.insert(0,'D:/gra/groomer_prace/C/blender')
import numpy as np; from PIL import Image; from scipy.spatial import cKDTree; from scipy.ndimage import gaussian_filter as gf
O='D:/gra/groomer_prace/C/dane/ludzie/tex/'; N=1024; y,x=np.mgrid[0:N,0:N]/N; r=np.random.default_rng(4)
def sm(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def fbm(b,lo,hi,s):
    q=np.random.default_rng(s); f=np.fft.fft2(q.normal(size=(N,N))); k=np.fft.fftfreq(N)*N; K=np.hypot(k[:,None],k[None]); K[0,0]=1; f*=K**(-b/2)*(K>=lo)*(K<=hi); f[0,0]=0; z=np.fft.ifft2(f).real; return z/z.std()
def pkt(n,it=12):                                       # punkty o rownym rozstawie, zawijane
    P=r.random((n,2))
    for _ in range(it):
        kd=cKDTree(P,boxsize=1); d,i=kd.query(P,k=2); v=P-P[i[:,1]]; v-=np.round(v); P=(P+v*.18*np.clip(1/np.sqrt(n)/np.maximum(d[:,1:],1e-4)-.75,0,2))%1
    return P
G=np.stack([x.ravel(),y.ravel()],1)
A_=G+np.stack([fbm(2.2,3,60,1).ravel(),fbm(2.2,3,60,2).ravel()],1)*.0035
P=pkt(1900); d,_=cKDTree(P,boxsize=1).query(A_%1,k=2); br=((d[:,1]-d[:,0])*N).reshape(N,N)                      # siatka drobnych bruzd (~0.7 mm)
rowki=1-sm(0,4.2,br); moc=np.clip(.55+.45*fbm(1.5,2,14,3),.1,1.4)
Q=pkt(760); w=r.lognormal(0,.38,len(Q)); d,i=cKDTree(Q,boxsize=1).query(A_%1,k=1); pr_=(3.1+2.2*np.clip(w,.4,2.4))[i].reshape(N,N); por=np.exp(-((d.reshape(N,N)*N)/pr_)**2.4)*np.clip(w,.35,1.5)[i].reshape(N,N)
fal=fbm(1.6,5,26,5); h=-.9*rowki*moc-1.9*por+.95*fal+.16*fbm(.6,60,260,6)
h=gf(h,.8,mode='wrap'); m=.55; dx=(np.roll(h,-1,1)-np.roll(h,1,1))*m; dy=(np.roll(h,-1,0)-np.roll(h,1,0))*m; l=np.sqrt(dx*dx+dy*dy+1)
cav=np.clip(1-.30*rowki*moc-.75*por,0,1); mot=np.clip(.5+.17*fbm(1.3,3,40,8),0,1)
a=np.stack([-dx/l*.5+.5,dy/l*.5+.5,cav,mot],-1); Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8)).save(O+'skora_det.webp',lossless=True,exact=True); print('ok',np.abs(dx).mean())
