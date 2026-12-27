# Fryzura kazdej postaci; kolory sRGB (kol = ciemniejsze, kon = jasniejsze pasma)
from wl_style import *
FRYZ={
 'groomer':dict(kol=(58,39,28),kon=(116,82,56),f=lambda g,r:kok(g,r,el=50,R=.031,luz=1.,pasma=[(60,.19,48,.007,1),(69,.23,46,.008,1),(62,.17,34,.007,-1),(70,.22,40,.008,-1),(150,.08,26,.004,1),(158,.09,26,.004,-1)])),
 'k7':dict(kol=(52,36,27),kon=(98,68,48),siwa=(150,142,134),f=lambda g,r:krotkie(g,r,gora=.058,boki=.009,styl='bok')+broda(g,r,dl=(.0062,.018,.011),siwe=.05)),
 'k8':dict(kol=(104,100,96),kon=(196,192,186),siwa=(206,202,196),f=lambda g,r:krotkie(g,r,gora=.044,boki=.011,styl='bok',px=.030,kat_g=34,kat_k=2,rozrz=.14,kl=.25)+broda(g,r,dl=(.0032,.0048,.0050),N=20000,gr=.00015,siwe=.62,skret=.0003)),
 'k1':dict(kol=(112,82,52),kon=(196,158,110),f=lambda g,r:dlugie(g,r,px=.012,zc=-.17,warstwy=.06,objetosc=.022,fala=(.011,.125),kark=.02)),
 'k2':dict(kol=(66,42,30),kon=(118,78,52),f=lambda g,r:dlugie(g,r,px=-.026,zc=-.015,warstwy=.07,objetosc=.024,fala=(.007,.13),kark=.01)),
 'k5':dict(kol=(40,32,30),kon=(80,63,56),f=lambda g,r:dlugie(g,r,px=.0,zc=-.19,warstwy=.06,objetosc=.013,gladkie=.75,kark=.01,zwarte=True,grzywka=dict(szer=47,glab=18,zc=.019,N=13500,lukh=.022,kepek=110))),
 'a2':dict(kol=(74,34,24),kon=(136,68,44),f=lambda g,r:dlugie(g,r,px=.0,zc=.030,warstwy=.03,objetosc=.022,gladkie=.6,kark=.0,zwarte=True,grzywka=dict(szer=49,glab=19,zc=.026,N=15000,lukh=.022,kepek=120))),
 'k4':dict(kol=(140,136,132),kon=(222,218,212),siwa=(230,228,224),f=lambda g,r:krotkie(g,r,gora=.078,boki=.040,styl='pixie',kat_g=62,kat_k=6,rozrz=.26,kl=.35,N=64000)),
 'k3':dict(kol=(36,28,24),kon=(70,53,42),f=lambda g,r:afro(g,r,R=.152)),
 'a3':dict(kol=(34,27,23),kon=(64,48,38),f=lambda g,r:pufek(g,r)),
 'k6':dict(kol=(98,54,36),kon=(176,108,72),f=lambda g,r:kucyk(g,r,el=36,L=.335,luz=.75,fala=(.006,.12),pasma=[(58,.20,40,.007,1),(68,.25,46,.009,1),(66,.22,34,.009,-1)])),
 'kurier':dict(kol=(66,48,35),kon=(120,92,66),siwa=(150,140,130),f=lambda g,r:pod_nakryciem(g,krotkie(g,r,gora=.040,boki=.010,styl='bok'),'czapka')+broda(g,r,dl=(.0026,.0052,.0042),N=21000,gr=.00015,siwe=.02,skret=.0004)),
 'robotnik':dict(kol=(92,80,70),kon=(158,146,134),siwa=(198,192,186),f=lambda g,r:pod_nakryciem(g,krotkie(g,r,gora=.030,boki=.009,styl='bok'),'kask')+wasy(g,r)+zarost(g,r,N=9000,siwe=.45)),
 'a1':dict(kol=(138,104,64),kon=(222,188,136),f=lambda g,r:warkocz(g,r,luz=.95,pasma=[(64,.19,34,.007,1),(60,.15,26,.006,-1),(70,.21,34,.008,-1),(150,.07,20,.004,-1)])),
}
