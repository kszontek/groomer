import sys,numpy as np; from PIL import Image
w=np.asarray(Image.open('D:/gra/groomer/blender/wzor.png').convert('RGB').resize((1344,756)),float)/255; a=np.asarray(Image.open(sys.argv[1]).convert('RGB').resize((1344,756)),float)/255
P=dict(podl_L=(250,560,330,620),podl_P=(1000,500,1120,570),podl_jas=(1080,420,1180,480),sciana=(560,20,690,60),kafle=(330,130,372,170),zlew=(170,170,260,200),zlew_p=(290,280,390,330),stol=(700,560,790,600),nog=(470,300,500,400),okno=(1010,60,1140,130),okno2=(1100,215,1180,235),klatka=(1160,290,1230,320),polka=(700,195,790,215))
for n,(x0,y0,x1,y1) in P.items(): f=lambda q:' '.join('%.2f'%v for v in q[y0:y1,x0:x1].mean((0,1))); print('%-9s wzor %s | gra %s'%(n,f(w),f(a)))
print('calosc',w.mean((0,1)).round(3),w.std().round(3),a.mean((0,1)).round(3),a.std().round(3))
