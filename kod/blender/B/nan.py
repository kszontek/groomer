# nan.py pliki...: szuka plam przepalenia i czarnych punktow w srodku (objaw NaN)
import sys,glob,numpy as np; from PIL import Image; from scipy import ndimage as nd
for w in sys.argv[1:]:
    L=sorted(glob.glob(w)); z=0; mx=0; gdzie=[]
    for p in L:
        a=np.asarray(Image.open(p).convert('RGB')).astype(int); j=a.min(2)>=250; l,n=nd.label(j); s=nd.sum(j,l,range(1,n+1)) if n else []; cz=(a.max(2)<=1); naj=nd.maximum_filter(a.min(2),15)>=250; c=int((cz&naj).sum()); m=int(j.sum())
        if m>30 or c: z+=1; gdzie.append((p[-6:-4],m,c))
    print(w.split('/')[-1],'klatek',len(L),'podejrzanych',z,gdzie[:6])
