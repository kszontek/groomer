# ark.py wyj.png kol szer plik...  -> arkusz
import sys; from PIL import Image
o,k,s=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); L=[Image.open(f).convert('RGB') for f in sys.argv[4:]]; h=max(int(i.height*s/i.width) for i in L); W=Image.new('RGB',(k*s,h*((len(L)+k-1)//k)))
for n,i in enumerate(L): W.paste(i.resize((s,int(i.height*s/i.width)),3),(n%k*s,n//k*h))
W.save(o)
