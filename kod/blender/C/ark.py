import sys,glob; from PIL import Image
B='D:/gra/blender_wagon12/postacie/baza/assets/'; F=sorted(glob.glob(B+'clothes/*/*.thumb')+glob.glob(B+'skins/*/*.thumb')); s=Image.new('RGB',(128*12,128*((len(F)+11)//12)))
for i,f in enumerate(F): s.paste(Image.open(f).convert('RGB').resize((128,128)),(i%12*128,i//12*128)); print(i,f.replace('\\','/').split('/')[-2],end=' ')
s.save('D:/gra/groomer_prace/C/pod/t.png')
