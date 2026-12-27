# zlep.sh wyn.png kolumny pliki... (pod/)
cd /d/gra/groomer_prace/C/blender/pod; o=$1; c=$2; shift 2; python -c "
import sys;from PIL import Image
o,c=sys.argv[1],int(sys.argv[2]);I=[Image.open(p).convert('RGB') for p in sys.argv[3:]];w,h=I[0].size;s=Image.new('RGB',(w*c,h*((len(I)+c-1)//c)))
for i,x in enumerate(I): s.paste(x.resize((w,h)),((i%c)*w,(i//c)*h))
s.save(o)" $o $c "$@"
