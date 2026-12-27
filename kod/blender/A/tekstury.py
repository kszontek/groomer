# Nowe tekstury podlog i scian pokojow -> blender/tex/n_*_{kolor,normal,arm}.png (do wypieku) i dane/salon/tex/*.webp (+.import)
import numpy as np,os; from PIL import Image,ImageFilter
A='D:/gra/groomer_prace/A/'; Z='D:/gra/groomer/assets_src/tex/'; W=A+'dane/salon/tex/'; T=A+'blender/tex/'; R=np.random.default_rng(5); os.makedirs(T,exist_ok=True)
IMP='[remap]\nimporter="texture"\ntype="CompressedTexture2D"\n[deps]\nsource_file="res://dane/salon/tex/%s"\n[params]\ncompress/mode=2\ncompress/high_quality=true\nmipmaps/generate=true\ndetect_3d/compress_to=0\nprocess/fix_alpha_border=false\n'
def zap(n,s,im):
    im=im.convert('RGB'); im.save(T+'%s_%s.png'%(n,s)); f='%s_%s.webp'%(n,s); im.save(W+f,quality=92,method=5)
    if not os.path.exists(W+f+'.import'): open(W+f+'.import','w').write(IMP%f)
def wez(z,s): return Image.open(Z+'%s/%s.jpg'%(z,s)).convert('RGB').resize((2048,2048),3)
# deski: kafel 2.0 x 2.0 m, 12 rzedow desek, dluga os = x
def deski(n,k,kontr,jodla=False):
    a=[np.asarray(wez('oak_veneer_01',s).rotate(90),np.float32)/255 for s in('kolor','normal')]; K=np.zeros((2048,2048,3),np.float32); No=np.zeros_like(K); Rg=np.zeros((2048,2048),np.float32); rz=12; h=2048//rz+1
    for j in range(rz):
        y0,y1=j*2048//rz,(j+1)*2048//rz; x=int(R.uniform(0,1300))-2048; w=0
        while x<2048:
            L=int(R.uniform(900,1350)); 
            if x+L>w+2048 and w: pass
            sy,sx=int(R.integers(0,2048-(y1-y0))),int(R.integers(0,2048)); t=1+R.normal()*kontr; cc=np.array([1,1+R.normal()*.012,1+R.normal()*.025]); ro=R.normal()*.04
            for q in range(max(0,x),min(2048,x+L)): pass
            i0,i1=max(0,x),min(2048,x+L)
            if i1>i0:
                ix=(np.arange(i0,i1)-x+sx)%2048; K[y0:y1,i0:i1]=a[0][sy:sy+y1-y0][:,ix]*t*cc; No[y0:y1,i0:i1]=a[1][sy:sy+y1-y0][:,ix]; Rg[y0:y1,i0:i1]=.42+ro
                # fazowane krawedzie desek
                for e,(xx,nn) in enumerate(((i0,-1),(i1-3,1))):
                    if (e==0 and x>0) or (e==1 and x+L<2048): K[y0:y1,xx:xx+3]*=.38; No[y0:y1,xx:xx+3,0]=.5+nn*.22; Rg[y0:y1,xx:xx+3]=.8
            x+=L
        K[y0:y0+2]*=.36; K[y1-2:y1]*=.45; No[y0:y0+4,:,1]=.72; No[y1-4:y1,:,1]=.28; Rg[y0:y0+2]=Rg[y1-2:y1]=.8
    l=K.mean(2,keepdims=True); K=(l+(K-l)*.92)*np.array(k); Rg+=(.5-l[...,0])*.18
    im=lambda q:Image.fromarray(np.clip(q*255,0,255).astype(np.uint8)); zap(n,'kolor',im(K)); zap(n,'normal',im(No)); zap(n,'arm',im(np.stack([np.ones_like(Rg),Rg,np.zeros_like(Rg)],2)))
if __name__=='__main__':
    deski('deski',(1.04,.98,.90),.09)
    for n,z in dict(lupek='large_floor_tiles_02',szach='floor_tiles_06',mozaika='marble_tiles',kafel='long_white_tiles',beton='plastered_wall_04',terakota='floor_tiles_08').items():
        for s in('kolor','normal','arm'):
            if os.path.exists(Z+'%s/%s.jpg'%(z,s)):
                im=wez(z,s)
                if s=='kolor' and n=='kafel': a=np.asarray(im,np.float32)/255; l=a.mean(2,keepdims=True); im=Image.fromarray(np.clip((l*.75+a*.25)*np.array([1.02,1.03,1.03])*255*1.06,0,255).astype(np.uint8))
                zap(n,s,im)
    for n,z in dict(cegla_b='painted_brick').items():
        for s in('kolor','normal'): wez(z,s).save(T+'%s_%s.png'%(n,s))
    o=Image.new('RGB',(1500,900))
    for i,n in enumerate(('deski','lupek','szach','mozaika','kafel','beton','terakota','cegla_b')): o.paste(Image.open(T+n+'_kolor.png').resize((370,440)),(i%4*375,i//4*450))
    o.save(A+'pod/tex.png')
    a=np.asarray(wez('painted_brick','kolor'),np.float32)/255; l=a.max(2); l=l/np.percentile(l,60); l=np.clip(l,0,1.12)**.8; l=np.where(l<.8,.8-(.8-l)*.62,l); zap('cegla_w','kolor',Image.fromarray(np.clip(l[...,None]*np.array([.90,.885,.85])*215,0,255).astype(np.uint8))); zap('cegla_w','normal',wez('painted_brick','normal'))
