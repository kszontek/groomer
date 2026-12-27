# srednie barwy (sRGB) i kontrast: wzor / gra w tych samych miejscach arkusza pod/obr.jpg
from PIL import Image; import numpy as np,sys
I=np.asarray(Image.open(sys.argv[1] if len(sys.argv)>1 else 'pod/obr.jpg').convert('RGB')).astype(float)
for n,(x,y,X,Y) in dict(tlo=(300,10,420,30),podloga=(1010,540,1060,590),piers=(190,260,310,340),bok=(720,280,830,380),noga=(645,400,700,470),plecy=(1700,230,1800,360),zad=(1690,420,1810,500),ucho=(640,80,690,160),czolo=(215,40,285,70)).items():
    r=[]
    for d in(0,600): q=I[y+d:Y+d,x:X].reshape(-1,3); r.append('%s sr %.0f p5 %.0f p95 %.0f'%(q.mean(0).round().astype(int).tolist(),q.mean(),np.percentile(q.mean(1),5),np.percentile(q.mean(1),95)))
    print('%-8s wzor %-46s gra %s'%(n,*r))
