# u_logo_kolor: napisy furgonetki i nalepka kontenera (zwykly python + PIL)
from PIL import Image,ImageDraw,ImageFont
A_='D:/gra/groomer_prace/A/blender/'
# tekstura: logo boczne (1024x512), logo drzwi, tablica, nalepki
def czc(s,b=1): return ImageFont.truetype('C:/Windows/Fonts/'+('seguibl.ttf' if b else 'segoeuib.ttf'),s)
L_=Image.new('RGB',(1024,1024),(255,255,255)); D=ImageDraw.Draw(L_)
def lapka(x,y,s,k):
    D.ellipse((x-.36*s,y-.02*s,x+.36*s,y+.52*s),fill=k); [D.ellipse((x+a*s-.13*s,y+b*s-.18*s,x+a*s+.13*s,y+b*s+.18*s),fill=k) for a,b in((-.42,-.08),(-.16,-.36),(.16,-.36),(.42,-.08))]
Z1,Z2=(18,92,82),(236,128,42)
D.polygon([(0,330),(1024,210),(1024,330),(0,440)],fill=Z1); D.polygon([(0,450),(1024,340),(1024,372),(0,484)],fill=Z2); lapka(120,120,130,Z2); D.text((215,28),'PAW EXPRESS',font=czc(108),fill=Z1); D.text((222,150),'pet supplies delivered with care',font=czc(38,0),fill=(90,100,100))
D.rectangle((0,512,511,1023),fill=(255,255,255)); lapka(256,640,200,Z2); D.text((256,840),'PAW EXPRESS',font=czc(62),fill=Z1,anchor='mm'); D.text((256,905),'www.pawexpress.pet',font=czc(34,0),fill=(90,100,100),anchor='mm')
D.rectangle((512,512,1023,639),fill=(232,230,214)); D.rectangle((518,518,1017,633),outline=(30,40,90),width=5); D.text((768,578),'PAW 2468',font=czc(88),fill=(28,38,88),anchor='mm'); D.rectangle((512,640,1023,1023),fill=(238,236,228)); D.text((768,740),'MIXED WASTE',font=czc(58),fill=(30,60,40),anchor='mm'); D.text((768,820),'odpady zmieszane',font=czc(42,0),fill=(60,80,66),anchor='mm'); D.line((560,880,976,880),fill=(30,60,40),width=6); D.text((768,940),'No. 14',font=czc(54),fill=(30,60,40),anchor='mm')
L_.save(A_+'tex/u_logo_kolor.png'); L_.save(A_+'../dane/salon/tex/u_logo_kolor.webp',quality=93,method=5)
_im='[remap]\nimporter="texture"\ntype="CompressedTexture2D"\n[deps]\nsource_file="res://dane/salon/tex/u_logo_kolor.webp"\n[params]\ncompress/mode=2\ncompress/high_quality=true\nmipmaps/generate=true\ndetect_3d/compress_to=0\nprocess/fix_alpha_border=false\n'
_p=A_+'../dane/salon/tex/u_logo_kolor.webp.import'; os_=__import__('os'); os_.path.exists(_p) or open(_p,'w').write(_im)

S=Image.new('RGB',(1024,1024),(244,240,230)); D=ImageDraw.Draw(S); D.rectangle((0,0,511,1023),fill=(18,92,82)); D.rectangle((22,22,489,1001),outline=(236,196,120),width=6); lapka(256,250,230,(236,196,120)); D.text((256,520),'COMING',font=czc(92),fill=(250,246,236),anchor='mm'); D.text((256,612),'SOON',font=czc(92),fill=(250,246,236),anchor='mm'); D.text((256,720),'more room',font=czc(50,0),fill=(236,196,120),anchor='mm'); D.text((256,780),'for your pets',font=czc(50,0),fill=(236,196,120),anchor='mm'); D.text((256,900),'GROOMER',font=czc(54),fill=(250,246,236),anchor='mm')
S.save(A_+'tex/u_szyld_kolor.png'); S.save(A_+'../dane/salon/tex/u_szyld_kolor.webp',quality=93,method=5); open(A_+'../dane/salon/tex/u_szyld_kolor.webp.import','w').write(_im.replace('u_logo','u_szyld'))
