import sys; sys.path.insert(0,'D:/gra/groomer_prace/C/blender')
from ludzie_baza import *
from obsada_groomer import OBSADA
C=Cialo(OBSADA['k1'])
for k in('eyelashes/eyelashes02','eyelashes/eyelashes01','eyebrows/eyebrow004'):
    m=C.ubierz(k,True); s=skladowe(m); print(k,len(m['v']),len(s))
    for q in s[:4]:
        i=sorted({x for f in q for x in m['f'][f]}); v=m['v'][i]; e=C.st('l-eye' if v[:,0].mean()>0 else 'r-eye'); d=np.linalg.norm(v-e,axis=1); uv={x:u for f in q for x,u in zip(m['f'][f],m['uv'][f])}
        print(' ',len(q),len(i),'z',(v[:,2].mean()-e[2]).round(4)); 
        for a in i[:24]: print('   ',(m['v'][a]-e).round(4),np.round(uv[a],3),round(float(np.linalg.norm(m['v'][a]-e)),4)) if q is s[0] else 0
