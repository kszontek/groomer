# czapka, naszywki zmyslonej firmy kurierskiej PAW EXPRESS, tasma odblaskowa
import sys; sys.path.insert(0,'D:/gra/groomer_prace/C/blender'); from tekstury_ludzi import *
from PIL import ImageFont
F=lambda s,b=1:ImageFont.truetype('C:/Windows/Fonts/'+('ariblk.ttf' if b else 'arialbd.ttf'),s)
def fnt(p,s): return ImageFont.truetype('C:/Windows/Fonts/'+p,int(s))
def lapka(D,x,y,s,k): D.ellipse((x-.36*s,y-.02*s,x+.36*s,y+.52*s),fill=k); [D.ellipse((x+a*s-.13*s,y+b*s-.18*s,x+a*s+.13*s,y+b*s+.18*s),fill=k) for a,b in((-.42,-.08),(-.16,-.36),(.16,-.36),(.42,-.08))]
def znak(w,h,tlo,k1,k2,pod=True):                      # znak PAW EXPRESS jak na furgonetce (blender/kurier_tex.py czesci A)
    S=3; W,H=w*S,h*S; im=Image.new('RGB',(W,H),tlo); d=ImageDraw.Draw(im); u=H/170.; y0=-10*u if pod else 0
    lapka(d,W*.175,H*.46+y0,H*.47,k2); x=W*.335
    for t,yy in(('PAW',H*.30),('EXPRESS',H*.68)):
        z=60*u; f=fnt('seguibl.ttf',z); b=d.textbbox((0,0),t,font=f); l=W*.60 if t=='EXPRESS' else W*.36; z*=min(l/(b[2]-b[0]),1.25 if t=='PAW' else 9); f=fnt('seguibl.ttf',z); d.text((x,yy+y0),t,font=f,fill=k1,anchor='lm')
    if pod: d.text((W/2,H*.88),'pet supplies delivered with care',font=fnt('segoeuib.ttf',H*.088),fill=k1,anchor='mm')
    return np.asarray(im.resize((w,h),Image.LANCZOS)).astype(np.float32)/255
BIA,POM,MOR=(240,238,230),(236,128,42),(24,80,73)
def czapka_():
    n=1024; y,x=np.mgrid[0:n,0:n]/n; v=1-y; kor=v>.20; r=np.random.default_rng(3); c=np.where(kor[...,None],np.array(MOR)/255*1.0,np.array(POM)/255*.92); pl=fbm(n,.5,60,s=5)*.03+1; c=c*pl[...,None]; h=fbm(n,.4,120,s=6)*.10
    for k in range(6):
        d=np.abs(((x-k/6-0.0)+.5)%1-.5); s=np.abs(d-.0085)<.0011; s=s&(np.sin(y*n*.55)>-.1)&kor; c=np.where(s[...,None],c*1.35+.05,c); h=h-2.2*np.exp(-(d/.0022)**2)*kor+1.0*s
    for yy in(.225,.235): s=(np.abs(v-yy)<.0012)&(np.sin(x*n*.6)>-.1); c=np.where(s[...,None],c*1.3+.05,c); h=h+s
    for yy in np.linspace(.03,.165,6): s=(np.abs(v-yy)<.0012)&(np.sin(x*n*.45)>-.2); c=np.where(s[...,None],c*.72,c); h=h+s*.8
    d2=lambda a:np.stack([np.asarray(Image.fromarray(q.astype(np.float32)).resize((2*n,2*n),Image.BICUBIC)) for q in np.moveaxis(np.atleast_3d(a),-1,0)],-1); c=d2(c); h=d2(h)[...,0]; n=2*n
    L_=np.asarray(Image.fromarray((znak(800,340,MOR,BIA,POM,False)*255).astype(np.uint8)).resize((440,440),Image.LANCZOS)).astype(np.float32)/255; Y0=int((1-.632)*n); X0=n//2-220; c[Y0:Y0+440,X0:X0+440]=np.where((np.abs(L_-np.array(MOR)/255).max(-1)>.05)[...,None],L_,c[Y0:Y0+440,X0:X0+440]); h[Y0:Y0+440,X0:X0+440]+=(np.abs(L_-np.array(MOR)/255).max(-1)>.12)*1.6
    zap('czapka_k',c); zap('czapka_n',nor(gf(h,.7),1.1))
def naszywka_():
    n=1024; a=np.zeros((n,n,3),np.float32); g=znak(n,n//2,MOR,BIA,POM); m=znak(n,n//2,BIA,MOR,POM); a[:n//2]=g; a[n//2:]=m; r=fbm(n,.5,100,s=8)*.02+1; y,x=np.mgrid[0:n,0:n]; b=np.minimum(np.minimum(x,n-1-x),np.minimum(y%(n//2),n//2-1-y%(n//2))); a=np.where((b<10)[...,None],a*.0+np.array(POM)/255*.8,a)*r[...,None]; zap('naszywka_k',a); zap('naszywka_n',nor(sm(0,14,b)*2+fbm(n,.4,150,s=9)*.12,1.2))
def odblask_():
    n=512; y,x=np.mgrid[0:n,0:n]/n; f=fbm(n,.6,40,s=4)*.03+1; c=np.array([.80,.90,.10])*np.ones((n,n,3)); sr=np.abs(x-.5)<.24; kr=.80+.10*np.sign(np.sin((x+y)*n*.40))*np.sign(np.sin((x-y)*n*.40)); c=np.where(sr[...,None],np.array([.78,.79,.80])*kr[...,None],c); s=(np.abs(np.abs(x-.5)-.27)<.006)&(np.sin(y*n*.7)>-.2); c=np.where(s[...,None],c*.7,c)*f[...,None]; h=sr*1.5+s*-1.+.15*np.sin(y*n*.9)*~sr+.4*np.sign(np.sin((x+y)*n*.40))*np.sign(np.sin((x-y)*n*.40))*sr*.25; zap('odblask_k',c); zap('odblask_n',nor(gf(h,.6),.8))
czapka_(); naszywka_(); odblask_()
