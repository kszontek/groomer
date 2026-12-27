import sys; from PIL import Image
o,n,c,p=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; I=[Image.open(p+'%d.png'%i).convert('RGB') for i in range(n)]; w,h=I[0].size; r=(n+c-1)//c; s=Image.new('RGB',(w*c,h*r))
for i,x in enumerate(I): s.paste(x.resize((w,h)),((i%c)*w,(i//c)*h))
s.save(o)
