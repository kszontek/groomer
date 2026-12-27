import sys
D='D:/gra/groomer_prace/C/blender/'
def z(p,*r):
    s=open(D+p,encoding='utf-8').read()
    for a,b in r:
        assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
    open(D+p,'w',encoding='utf-8').write(s)
