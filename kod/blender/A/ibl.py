# Prefiltrowana panorama GGX (mipy) + SH9
import numpy as np,json
B='D:/gra/groomer/blender/lm/'; W='D:/gra/groomer/web/dane/'; p=np.load(B+'pano.npy').astype(np.float32)
def zm(a,f): h,w,_=a.shape; return a.reshape(h//f,f,w//f,f,3).mean((1,3))
def kier(w,h): u=(np.arange(w)+.5)/w; v=(np.arange(h)+.5)/h; U,V=np.meshgrid(u,v); f=(U-.5)*2*np.pi; t=(.5-V)*np.pi; return np.stack([np.sin(f)*np.cos(t),np.cos(f)*np.cos(t),np.sin(t)],-1).astype(np.float32),np.cos(t).astype(np.float32)   # swiat: srodek=+Y, prawo=+X
p=np.minimum(p,30.); P=[zm(p,2)]
def ggx(src,w,h,r):
    D,c=kier(src.shape[1],src.shape[0]); D=D.reshape(-1,3); s=src.reshape(-1,3)*c.reshape(-1,1); c=c.ravel(); N=kier(w,h)[0].reshape(-1,3); a2=r**4; o=np.empty((len(N),3),np.float32)
    for i in range(0,len(N),512):
        d=np.clip(N[i:i+512]@D.T,0,1); nh2=(1+d)/2; W_=d*a2/(nh2*(a2-1)+1)**2; W_*=1; o[i:i+512]=(W_@s)/(W_@c)[:,None]
    return o.reshape(h,w,3)
def pow2(a): return np.repeat(np.repeat(a,2,0),2,1)
s1=zm(p,8); s2=zm(p,16)
from scipy.ndimage import zoom
P.append(zoom(ggx(s1,256,128,.17),(2,2,1),order=1)); P.append(ggx(s1,256,128,.32)); P.append(ggx(s2,128,64,.5)); P.append(ggx(s2,64,32,.75)); P.append(ggx(s2,32,16,1.))
b=b''.join(np.concatenate([a,np.ones((*a.shape[:2],1))],-1)[::-1].astype(np.float16).tobytes() for a in P); open(W+'env.bin','wb').write(b)
D,c=kier(128,64); s=s2.reshape(-1,3); x,y,z=D.reshape(-1,3).T; w=c.ravel()*(2*np.pi/128)*(np.pi/64); Y=np.stack([.282095+0*x,.488603*y,.488603*z,.488603*x,1.092548*x*y,1.092548*y*z,.315392*(3*z*z-1),1.092548*x*z,.546274*(x*x-y*y)]); A=np.array([np.pi]+[2*np.pi/3]*3+[np.pi/4]*5)/np.pi
sh=((Y*w)@s)*A[:,None]; json.dump(dict(rozm=[[a.shape[1],a.shape[0]] for a in P],sh=sh.tolist()),open(W+'env.json','w')); print(len(b)/1e6,sh[0]*.282095)
