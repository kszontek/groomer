# lightmapy -> dane/salon/lm (z .import), sondy -> dane/salon/sondy.*
import numpy as np,json,os,shutil,glob
A='D:/gra/groomer_prace/A/'; W=A+'dane/salon/'; os.makedirs(W+'lm',exist_ok=True)
for p in glob.glob(A+'blender/lm/*_ods.exr'):
    n=os.path.basename(p).replace('_ods','')
    if os.path.exists(W+'lm/'+n) and os.path.getmtime(W+'lm/'+n)>=os.path.getmtime(p): continue
    shutil.copy2(p,W+'lm/'+n)
    if not os.path.exists(W+'lm/'+n+'.import'): open(W+'lm/'+n+'.import','w').write('[remap]\nimporter="texture"\ntype="CompressedTexture2D"\n[deps]\nsource_file="res://dane/salon/lm/%s"\n[params]\ncompress/mode=2\ncompress/high_quality=true\nmipmaps/generate=false\ndetect_3d/compress_to=0\nprocess/fix_alpha_border=false\n'%n)
    print(n)
V=np.load(A+'blender/lm/kulka.npy'); S=[A+'blender/lm/%s_sondy.npy'%t for t in 'SBL']
if all(map(os.path.exists,S)):
    from scipy.ndimage import median_filter
    # siatka obejmuje salon, pokoje i chodnik: x od -6.65, y od -7.05 co 0.5; salon wpisany od (9,9)
    NX,NY=42,26; XG=-6.65+.5*np.arange(NX); YG=-7.05+.5*np.arange(NY); Y=np.stack([np.ones(len(V)),V[:,0],V[:,2],-V[:,1]],1); inv=np.linalg.pinv(Y); out=[]   # Godot: x, y=z, z=-y
    Z=np.array([.06,.45,.85,1.25,1.7,2.3,3.0]); ZR=np.linspace(.06,3.06,13); PK=[json.load(open(p)) for p in sorted(glob.glob(A+'blender/pok_*.json'))]
    def dopasuj(a,zz): return np.einsum('kv,zyxvc->kzyxc',inv,a)      # k z y x c
    def napraw(c):
        nz=c.shape[1]; L=c[0].mean(-1); m=np.stack([median_filter(L[k],size=3,mode='nearest') for k in range(nz)]); zle=L<.45*m
        for z,y,x in zip(*np.where(zle)):
            s=np.s_[max(0,z-1):z+2,max(0,y-1):y+2,max(0,x-1):x+2]; w=~zle[s]
            if w.any(): c[:,z,y,x]=np.einsum('kzyxc,zyx->kc',c[(slice(None),)+s],w)/w.sum()
        return int(zle.sum())
    def pion(c,zz): return np.stack([np.interp(ZR,zz,c[k,:,y,x,q]) for k in range(4) for y in range(c.shape[2]) for x in range(c.shape[3]) for q in range(3)]).reshape(4,c.shape[2],c.shape[3],3,len(ZR)).transpose(0,1,2,4,3)   # k y x zr c
    for p,T in zip(S,'SBL'):
        W_=np.zeros((4,NY,NX,len(ZR),3)); ma=np.zeros((NY,NX),bool); c=dopasuj(np.load(p).reshape(7,17,33,len(V),3),Z); print(T,'salon zle',napraw(c)); W_[:,9:26,9:42]=pion(c,Z); ma[9:26,9:42]=1
        for q in PK:
            f=A+'blender/lm/%s_sondy_%s.npy'%(T,q['id']); xi=[int(round((x+6.65)/.5)) for x in q['sx']]; yi=[int(round((y+7.05)/.5)) for y in q['sy']]; ma[np.ix_(yi,xi)]=1
            if not os.path.exists(f): print('brak',f); continue
            c=dict(magazynek=.72,lazienka=.80).get(q['id'],1.)**(T=='L')*dopasuj(np.load(f).reshape(len(q['sz']),len(yi),len(xi),len(V),3),q['sz']); print(T,q['id'],'zle',napraw(c),'sr',round(float(c[0].mean()),3)); W_[:,np.array(yi)[:,None],np.array(xi)[None]]=pion(c,q['sz'])
        ma[:9,31:]|=False
        for y in range(9): W_[:,y,31:]=W_[:,9,31:]; ma[y,31:]=1      # chodnik na poludnie od salonu
        while not ma.all():
            n=ma.copy(); 
            for y,x in zip(*np.where(~ma)):
                s=[(y+a,x+b) for a in(-1,0,1) for b in(-1,0,1) if 0<=y+a<NY and 0<=x+b<NX and ma[y+a,x+b]]
                if s: W_[:,y,x]=np.mean([W_[:,a,b] for a,b in s],0); n[y,x]=1
            ma=n
        l0=np.maximum(W_[0],1e-5); d=np.sqrt((W_[1:]**2).sum(0)); W_[1:]*=np.minimum(1,.95*l0/np.maximum(d,1e-6)); out.append(W_[:,::-1].transpose(0,1,3,2,4))    # tekstura: warstwa=z Godota (=-y), wiersz=y, kolumna=x
    o=np.stack(out).astype(np.float32); print(o.shape); o.tofile(W+'sondy.bin'); json.dump(dict(n=[NX,len(ZR),NY],min=[-6.9,.06-.125,-5.7],roz=[NX*.5,13*.25,NY*.5]),open(W+'sondy.json','w'))

    # udzial malowanych scian i podlogi (wypiek_b.py): barwa.bin = [S,B,L]x[sciany,podloga]x4xnzxnyxnxx rgb float16, na koncu numer pokoju dla (ny,nx)
    ID=np.full((NY,NX),255,np.uint8); BW=np.zeros((3,2,4,NY,NX,len(ZR),3),np.float32); PO=['salon','lazienka','magazynek','poczekalnia']
    for ti,T in enumerate('SBL'):
        for w in(0,1):
            for q in [dict(id='salon')]+PK:
                f=A+'blender/lm/barwa_%s_%s.npy'%(T,q['id'])
                if q['id']=='salon': xi,yi,zz=np.arange(9,42),np.arange(9,26),Z
                else: xi=[int(round((x+6.65)/.5)) for x in q['sx']]; yi=[int(round((y+7.05)/.5)) for y in q['sy']]; zz=q['sz']
                ix=np.ix_(yi,xi); ID[ix]=PO.index(q['id'])
                if not os.path.exists(f): BW[(ti,w,slice(None),*ix)]=0; continue
                c=dopasuj(np.load(f)[w].reshape(len(zz),len(yi),len(xi),len(V),3),zz)*dict(magazynek=.72,lazienka=.80).get(q['id'],1.)**(T=='L'); c=np.stack([[median_filter(c[k,...,x],size=(1,3,3),mode='nearest') for x in range(3)] for k in range(4)]).transpose(0,2,3,4,1); c[0]=np.maximum(c[0],0)
                print('barwa',T,q['id'],'sciany' if w==0 else 'podloga',c[0].mean((0,1,2)).round(3)); BW[(ti,w,slice(None),*ix)]=pion(c,zz).transpose(1,2,0,3,4)
    ID=np.where(ID==255,0,ID).astype(np.uint8)
    b=BW[:,:,:,::-1].transpose(0,1,2,3,5,4,6).astype(np.float16); print(b.shape); open(W+'barwa.bin','wb').write(b.tobytes()+ID[::-1].tobytes())
