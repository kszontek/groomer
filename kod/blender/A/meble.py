# Meble przestawialne -> dane/salon/meble.json/.bin.  D:/blender.exe -b --factory-startup -P meble.py [-- typ ... podglad]
# Uklad mebla (Blender): srodek obrysu na podlodze, PRZOD = +X, szerokosc wzdluz Y, tyl (sciana) = -X. AO w kolorze wierzcholkow.
import sys
_s=open('D:/gra/groomer_prace/A/blender/salon_a.py',encoding='utf8').read(); NOWE=('teddy','len','skora','deski','beton'); _s=_s.replace("            if d['tex']=='obrazy'","            if d['tex'] in NOWE: p=A_+'tex/%s_%s.png'%(d['tex'],s)\n            if d['tex']=='obrazy'"); exec(_s[:_s.index('# ============ BRYLA')])
from mathutils.bvhtree import BVHTree
_i=_s.index('def plyta('); exec(_s[_i:_s.index("plyta(TX0,TY0,TX1,TY1,TZ-.045")])
MB={}; ORD=[]
class Meb:
    """szer (Y), gl (X), wys; sloty: [(x,y,z,(gl,szer,wys),rodzaj)]; kol: bryly kolizji [(a,b)]; okl: kapsuly cienia [(a,b,r)]"""
    def __init__(s,typ,szer,gl,wys,en,pl,open_,oppl,cena,masa,kat,sciana=0,pod=0,wymaga=None,z0=0.,obs=.55):
        s.typ=typ; s.d=dict(szer=szer,gl=gl,wys=wys,en=en,pl=pl,open=open_,oppl=oppl,cena=cena,masa=masa,kat=kat,sciana=sciana,pod=pod,wymaga=wymaga,z0=z0,obs=obs); s.sloty=[]; s.kol=[]; s.okl=[]; s.dod={}
    def __enter__(s):
        GR.clear(); MB[s.typ]=s; return s
    def __exit__(s,*a): s.ob=[o for l in GR.values() for o in l]; GR.clear()
    def k(s,a,b): s.kol.append((tuple(a),tuple(b)))
    def o(s,a,b,r): s.okl.append((a,b,r))
    def rzad(s,x,z,y0,y1,n,wym=(.11,.10,.27),rodzaj=None):
        for i in range(n): s.sloty.append((x,y0+(y1-y0)*(i+.5)/n,z,wym,rodzaj))
P=lambda *a,**k:pud(*a,**{'g':'m',**k})
def rur(pts,r,mt,**k): return rura(pts,r,mt,g='m',**k)
def toc(pr,mt,loc=(0,0,0),**k): return tocz(pr,mt,loc,g='m',**k)
m('dab_j','oak',(1.10,1.10,1.06),r=.5,s=1.1,arm=False); m('orzech','oak',(.42,.27,.17),r=.45,s=1.1,arm=False); m('czern_mat',None,(.022,.022,.024),r=.55,me=.0); m('mosiadz',None,(.62,.43,.18),r=.28,me=1); m('biel_mat',None,(.74,.73,.70),r=.45)
exec(open(A_+'meble_lista.py',encoding='utf8').read()); exec(open(A_+'meble_lista2.py',encoding='utf8').read())
# ---------------- eksport
def gest(o,mx=.13):
    """dzieli dlugie krawedzie, zeby AO w wierzcholkach bylo gladkie"""
    bm=bmesh.new(); bm.from_mesh(o.data)
    for _ in range(5):
        e=[q for q in bm.edges if q.calc_length()>mx*1.5]
        if not e or len(bm.verts)>60000: break
        bmesh.ops.subdivide_edges(bm,edges=e,cuts=1,use_grid_fill=True)
    bmesh.ops.triangulate(bm,faces=[f for f in bm.faces if len(f.verts)>4]); bm.to_mesh(o.data); bm.free()
def ao(M_,N=56):
    V=[];F=[]
    for o in M_.ob:
        b=len(V); V+=[v.co.copy() for v in o.data.vertices]; o.data.calc_loop_triangles(); F+=[tuple(b+i for i in t.vertices) for t in o.data.loop_triangles]
    b=len(V); q=4; V+=[Vector(p) for p in((-q,-q,0),(q,-q,0),(q,q,0),(-q,q,0))]; F+=[(b,b+1,b+2),(b,b+2,b+3)]
    if M_.d['sciana'] or M_.dod.get('przy_scianie',1) and not M_.d['pod']:
        x=-M_.d['gl']/2-.012; b=len(V); V+=[Vector(p) for p in((x,-q,-1),(x,q,-1),(x,q,4),(x,-q,4))]; F+=[(b,b+1,b+2),(b,b+2,b+3)]
    T=BVHTree.FromPolygons(V,F); r=np.random.default_rng(1); u=r.random((N,2)); ph=u[:,0]*2*np.pi; ct=np.sqrt(1-u[:,1]); st=np.sqrt(u[:,1]); H=np.stack([np.cos(ph)*st,np.sin(ph)*st,ct],1)
    for o in M_.ob:
        me=o.data; w=np.empty(len(me.loops)); C={}
        no=np.empty(len(me.loops)*3); me.corner_normals.foreach_get('vector',no); no=no.reshape(-1,3)
        for l in me.loops:
            n=no[l.index]; k=(l.vertex_index,tuple(np.round(n,1)))
            if k not in C:
                a=np.array([1.,0,0]) if abs(n[0])<.8 else np.array([0,1.,0]); t=np.cross(n,a); t/=np.linalg.norm(t); b_=np.cross(n,t); D=H@np.stack([t,b_,n]); p=me.vertices[l.vertex_index].co+Vector(n)*.004; s=0
                for d in D:
                    h=T.ray_cast(p,Vector(d),.9)
                    if h[0] is not None: s+=(1-h[3]/.9)**.6
                C[k]=max(1-s/N,.62 if n[0]<-.7 else 0)   # tyl mebla nie jest czarny, gdy stoi na srodku
            w[l.index]=C[k]
        o['ao']=0; M_.dod.setdefault('_ao',{})[o.name]=np.clip(w,0,1)**.9
def siatki_ao(M_,BIN):
    G={}
    for o in M_.ob:
        me=o.data; me.calc_loop_triangles(); nl=len(me.loops); t=np.empty(len(me.loop_triangles)*3,int); me.loop_triangles.foreach_get('loops',t); vi=np.empty(nl,int); me.loops.foreach_get('vertex_index',vi); co=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',co); co=co.reshape(-1,3)[vi]; no=np.empty(nl*3); me.corner_normals.foreach_get('vector',no); no=no.reshape(-1,3); u=np.zeros(nl*2); me.uv_layers['UV'].data.foreach_get('uv',u); u=u.reshape(-1,2)
        n=o.material_slots[0].material.name; d=M[n]; t=t if not n.startswith('lisc') else np.concatenate([t,t.reshape(-1,3)[:,::-1].ravel()]); nn=no[t].copy(); (nn.__setitem__(slice(len(nn)//2,None),-nn[len(nn)//2:]) if n.startswith('lisc') else None); G.setdefault((o.get('cz',''),n),[]).append((co[t],nn,u[t]*(1 if d.get('uv') else d['s']),M_.dod['_ao'][o.name][t]))
    out=[]
    for (cz,n),l in G.items():
        c,q,u,w=[np.concatenate([x[i] for x in l]) for i in range(4)]; K_=np.concatenate([np.round(c,5),np.round(q*127),np.round(u,4),np.round(w[:,None],2)],1); _,i,inv=np.unique(K_,axis=0,return_index=True,return_inverse=True); c,q,u,w=c[i],q[i],u[i],w[i]
        sw=lambda a:np.stack([a[:,0],a[:,2],-a[:,1]],1).astype(np.float32)
        out.append(dict(cz=cz,m=n,p=dop_(BIN,sw(c)),nr=dop_(BIN,sw(q)),uv=dop_(BIN,np.stack([u[:,0],1-u[:,1]],1).astype(np.float32)),kol=dop_(BIN,np.stack([w,w,w,np.ones_like(w)],1).astype(np.float32)),i=dop_(BIN,inv.ravel().astype(np.int32))))
    return out
BIN=bytearray(); J=[]
for t,q in MB.items():
    for o in q.ob: gest(o)
    ao(q); s=siatki_ao(q,BIN); J.append(dict(typ=t,**q.d,siatki=s,kol=[[gd(a),gd(b)] for a,b in q.kol],okl=[[gd(a),gd(b),r] for a,b,r in q.okl],sloty=[[*gd(x[:3]),x[3][0],x[3][2],x[3][1],x[4]] for x in q.sloty],**{k:v for k,v in q.dod.items() if k[0]!='_'})); print(t,sum(e['i'][1]//3 for e in s),'tr',len(q.sloty),'slotow',flush=True)
W=A_+'../dane/salon/'; mu={s['m'] for e in J for s in e['siatki']}
open(W+'meble.bin','wb').write(BIN); json.dump(dict(mat={k:{q:M[k].get(q) for q in('tex','k','r','m','arm','nor','p','emis')} for k in sorted(mu)},meble=J),open(W+'meble.json','w',encoding='utf8'),separators=(',',':'),ensure_ascii=False); print('MEBLE',len(J),len(BIN)/1e6,'MB')
