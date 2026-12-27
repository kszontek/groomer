# arkusz.py wyjscie kolumny szer pliki... -> sklejony arkusz z podpisami
import sys; from PIL import Image,ImageDraw
w,k,s=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); L=sys.argv[4:]; I=[(p,Image.open(p).convert('RGB')) for p in L]; h=max(int(s*i.height/i.width) for _,i in I); o=Image.new('RGB',(k*s,-(-len(I)//k)*h)); d=ImageDraw.Draw(o)
for n,(p,i) in enumerate(I): x,y=n%k*s,n//k*h; o.paste(i.resize((s,int(s*i.height/i.width)),Image.LANCZOS),(x,y)); d.text((x+4,y+3),p.replace('\\','/').split('/')[-1][:-4],fill=(255,255,0))
o.save(w,quality=92)
