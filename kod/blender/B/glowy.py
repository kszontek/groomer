# zblizenia glow: wzor / gra (pod/o_) / Cycles (pod/c_) -> pod/gl.jpg
import os; from PIL import Image
R=Image.open('D:/gra/groomer_godot/blender/wzor_doodle_obrot.png').convert('RGB'); o=Image.new('RGB',(1600,1080)); y=0
for i,b in enumerate(((68,160,268,340),(300,165,500,345),(720,165,920,345),(1080,165,1280,345))): o.paste(R.crop(b).resize((400,360),3),(400*i,0))
for r,p in enumerate(('o','c')):
    for i in range(4):
        f=f'pod/{p}_doodle_{i}.png'
        if os.path.exists(f): x={0:155,1:20,2:95,3:175}[i]; o.paste(Image.open(f).convert('RGB').crop((x,40,x+420,418)).resize((400,360),1),(400*i,360*(r+1)))
o.save('pod/gl.jpg',quality=92)
