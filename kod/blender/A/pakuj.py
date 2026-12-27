import numpy as np,json,os,shutil
from PIL import Image
B='D:/gra/groomer/blender/'; W='D:/gra/groomer/web/dane/'; R=np.random.default_rng(1); os.makedirs(W+'tex',exist_ok=True); z={}
for g in('podloga','sciany','meble','stol'):
    a=np.maximum(np.load(B+'lm/%s_lm.npy'%g),0); r=min(8.,float(np.percentile(a,99.9))); x=np.sqrt(np.clip(a/r,0,1))*255+R.random(a.shape)-.5; Image.fromarray(np.clip(x+.5,0,255).astype(np.uint8)).save(W+'lm_%s.webp'%g,quality=93,method=4); z[g]=r; print(g,r,a.mean(0).mean(0))
p=np.load(B+'lm/pano.npy'); h,w,_=p.shape; q=p.reshape(h//2,2,w//2,2,3).mean((1,3)); print('pano',q.max(),q.mean((0,1)))
m=np.maximum(q.max(2),1e-9); e=np.ceil(np.log2(m)); s=256/2**e; rgbe=np.concatenate([np.clip(q*s[...,None],0,255),(e+128)[...,None]],2).astype(np.uint8)
with open(W+'pano.hdr','wb') as f: f.write(b'#?RADIANCE\nFORMAT=32-bit_rle_rgbe\n\n-Y %d +X %d\n'%(q.shape[0],q.shape[1])); f.write(rgbe.tobytes())
json.dump(z,open(W+'lm.json','w'))
ZEW=dict(cegla='red_brick_03',cegla_b='painted_brick',chodnik='concrete_pavement',asfalt='asphalt_floor',oak='oak_veneer_01',frotte='terry_cloth',dzersej='cotton_jersey',denim='denim_fabric_04',skaj='fabric_leather_01',len='rough_linen')
def z_(src,n,q=88,mx=2048): im=Image.open(src).convert('RGB'); im.thumbnail((mx,mx)); im.save(W+'tex/'+n+'.webp',quality=q,method=4)
for t in('gres','glazura','tynk','stal','blat','mata','etykiety','frotte','cegla','cegla_b','chodnik','asfalt','oak','dzersej','denim','skaj','len'):
    for s in('kolor','normal','arm'):
        p=B+'tex/%s_%s.png'%(t,s) if t!='etykiety' else B+'tex/etykiety.png'
        if t=='etykiety' and s!='kolor': continue
        if not os.path.exists(p) and t in ZEW: p='D:/gra/groomer/assets_src/tex/%s/%s.jpg'%(ZEW[t],s)
        if os.path.exists(p): z_(p,t+'_'+s,92 if s=='normal' else 88,1024 if t in('cegla','cegla_b','chodnik','asfalt') else 2048)
