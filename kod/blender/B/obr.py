# cztery ujecia siadu pod czterema ujeciami wzoru: obr.py wynik przedrostek 1|0
import sys; from PIL import Image
wy,pre,wz=sys.argv[1:4]; L=[Image.open(f'{pre}{i}.png').convert('RGB').resize((500,600),1) for i in range(4)]
o=Image.new('RGB',(2000,1200 if wz=='1' else 600)); y=0
if wz=='1':
    R=Image.open('D:/gra/groomer_godot/blender/wzor_doodle_obrot.png').convert('RGB'); y=600
    for i,x in enumerate((168,512,848,1176)): o.paste(R.crop((x-210,150,x+210,654)).resize((500,600),3),(500*i,0))
for i,m in enumerate(L): o.paste(m,(i*500,y))
o.save(wy,quality=93)
