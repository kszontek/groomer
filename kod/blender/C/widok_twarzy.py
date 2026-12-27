import numpy as np; from PIL import Image,ImageDraw
M=np.load('D:/gra/groomer_prace/C/blender/pod/mapa.npy'); im=np.asarray(Image.open('D:/gra/blender_wagon12/postacie/baza/assets/skins/middleage_caucasian_female/'+__import__('os').listdir('D:/gra/blender_wagon12/postacie/baza/assets/skins/middleage_caucasian_female')[0]).convert('RGB').resize((2048,2048))) if 0 else np.asarray(Image.open(__import__('glob').glob('D:/gra/blender_wagon12/postacie/baza/assets/skins/middleage_caucasian_female/*.png')[0]).convert('RGB').resize((2048,2048)))
S=560; m=(M[...,3]>0)&(M[...,1]>5.8)&(M[...,2]>.3); p=M[m]; c=im[m]; o=np.argsort(p[:,2]); p,c=p[o],c[o]; I=np.zeros((int(2.6*S),int(1.8*S),3),np.uint8); y=((8.4-p[:,1])*S).astype(int); x=((p[:,0]+.9)*S).astype(int); k=(y>=0)&(y<I.shape[0])&(x>=0)&(x<I.shape[1]); I[y[k],x[k]]=c[k]
i=Image.fromarray(I); d=ImageDraw.Draw(i)
for q in np.arange(5.8,8.4,.1): d.line([(0,(8.4-q)*S),(I.shape[1],(8.4-q)*S)],fill=(0,90,0)); d.text((2,(8.4-q)*S),'%.1f'%q,fill=(255,255,0))
for q in np.arange(-.9,.9,.1): d.line([((q+.9)*S,0),((q+.9)*S,I.shape[0])],fill=(0,90,0)); d.text(((q+.9)*S,2),'%.1f'%q,fill=(255,255,0))
i.save('D:/gra/groomer_prace/C/pod/t.png')
