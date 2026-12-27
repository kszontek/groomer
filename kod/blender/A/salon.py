# Buduje salon. blender -b --factory-startup -P salon.py -- [podglad]
import bpy,bmesh,math,json,sys,random
import numpy as np
from mathutils import Vector,Matrix
B='D:/gra/groomer/blender/'; random.seed(3); rng=np.random.default_rng(3)
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
# ---- kamera wzoru: piksel -> plaszczyzna
F=765; CX,CY=672,378; PI_=math.atan(303/765); AZ=math.radians(43.4); HC=2.05
fw=np.array([math.cos(AZ)*math.cos(PI_),math.sin(AZ)*math.cos(PI_),-math.sin(PI_)]); ri=np.cross(fw,[0,0,1]); ri/=np.linalg.norm(ri); up=np.cross(ri,fw)
def px(u,v,os,w): d=fw*F+ri*(u-CX)-up*(v-CY); o=np.array([0,0,HC]); return o+d*((w-o[os])/d[os])
YS,XO=5.6,8.45                                        # sciana tylna, sciana okienna
def sc(u,v,y=YS): q=px(u,v,1,y); return q[0],q[2]     # x,z na scianie tylnej
# ---- materialy: tex, kolor, chropowatosc, metal, skala uv [1/m]
M={}
def m(n,tex=None,k=(1,1,1),r=.5,me=0,s=1,arm=True,nor=1,**kw): M[n]=dict(tex=tex,k=k,r=r,m=me,s=s,arm=arm,nor=nor,**kw); return n
m('gres','gres',r=1,s=1/2.7); m('glazura','glazura',r=1,s=1/1.2); m('tynk','tynk',r=1,s=1/1.6); m('sufit','tynk',(1.04,1.10,1.2),r=1,s=1/1.6)
m('stal','stal',r=1,me=1,s=1.3); m('stal_c','stal',(.62,.62,.63),r=1.05,me=1,s=1.6); m('chrom',None,(.80,.80,.80),r=.10,me=1); m('blat','blat',r=1,me=1,s=1.0); m('rama',None,(.095,.082,.072),r=.42,me=.6)
m('lakier',None,(.62,.62,.60),r=.42); m('dab','oak',(.95,.86,.76),r=.55,s=1.1,arm=False); m('dab_c','oak',(.62,.47,.36),r=.5,s=1.1,arm=False); m('mata','mata',r=1,s=5.5); m('guma',None,(.018,.018,.019),r=.62); m('czarny',None,(.026,.026,.028),r=.38); m('szary',None,(.16,.16,.165),r=.5)
m('druty',None,(.075,.075,.08),r=.38,me=.7); m('kremowy',None,(.70,.67,.60),r=.42); m('ciemnoszary',None,(.13,.125,.12),r=.55); m('bialy',None,(.80,.79,.76),r=.32); m('papier',None,(.83,.82,.79),r=.95)
for n,k in dict(niebieski=(.16,.40,.62),rozowy=(.80,.50,.48),szary=(.58,.54,.50),granat=(.075,.115,.175),krem=(.72,.66,.56),brudny=(.50,.33,.27)).items(): m('rec_'+n,'frotte',k,r=1,s=3.0,arm=False,nor=1.6)
m('kartka',None,(.9,.88,.84),r=.5,uv='wlasne'); m('ekran',None,(.02,.02,.025),r=.15,uv='wlasne'); m('etyk','etykiety',r=.38,s=1,arm=False,nor=0,uv='wlasne')
BK=dict(biel=(.82,.81,.78),mleko=(.75,.77,.74),grafit=(.10,.115,.125),roz=(.78,.30,.38),pudrowy=(.78,.58,.57),blekit=(.10,.42,.58),jasnobl=(.42,.66,.74),bursztyn=(.52,.21,.04),zolty=(.78,.55,.16),zielen=(.07,.42,.24),mieta=(.45,.72,.62),fiolet=(.16,.055,.26),lila=(.55,.45,.66),czern=(.028,.028,.03),czerwien=(.50,.035,.03),turkus=(.10,.45,.46),rudy=(.26,.085,.03))
for n,k in BK.items(): m('pl_'+n,None,k,r=.27)
m('fiolet_l',None,(.13,.045,.22),r=.16); m('drewno_u','oak',(.50,.30,.18),r=.45,s=3,arm=False); m('wlosie',None,(.30,.24,.17),r=.9); m('wiklina','oak',(1.0,.82,.58),r=.8,s=9,arm=False); m('lisc',None,(.075,.20,.035),r=.45); m('lodyga',None,(.22,.30,.07),r=.6); m('donica',None,(.50,.47,.43),r=.7); m('ziemia',None,(.05,.035,.025),r=.95); m('lampa',None,(1,1,1),r=.5,emis=34); m('lustro',None,(.85,.86,.86),r=.03,me=1); m('drzwi',None,(.36,.40,.40),r=.45)
def bmat(n):
    if n in bpy.data.materials: return bpy.data.materials[n]
    d=M[n]; a=bpy.data.materials.new(n); a.use_nodes=True; nt=a.node_tree; b=nt.nodes['Principled BSDF']; L=nt.links.new; b.inputs['Base Color'].default_value=(*d['k'],1); b.inputs['Roughness'].default_value=min(1,d['r']); b.inputs['Metallic'].default_value=d['m']
    if d.get('emis'): b.inputs['Emission Color'].default_value=(1,.94,.86,1); b.inputs['Emission Strength'].default_value=d['emis']
    if d['tex']:
        def im(s,nc):
            import os
            p=B+'tex/%s_%s.png'%(d['tex'],s) if d['tex']!='etykiety' else B+'tex/etykiety.png'
            if d['tex']=='oak': p='D:/gra/groomer/assets_src/tex/oak_veneer_01/%s.jpg'%s
            ZEW=dict(cegla='red_brick_03',cegla_b='painted_brick',chodnik='concrete_pavement',asfalt='asphalt_floor')
            if d['tex'] in ZEW: p='D:/gra/groomer/assets_src/tex/%s/%s.jpg'%(ZEW[d['tex']],s)
            if d['tex']=='frotte' and s=='normal': p='D:/gra/groomer/assets_src/tex/terry_cloth/normal.jpg'
            t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(p,check_existing=True)
            if nc: t.image.colorspace_settings.name='Non-Color'
            u=nt.nodes.new('ShaderNodeUVMap'); u.uv_map='UV'; mp=nt.nodes.new('ShaderNodeMapping'); s_=1 if d.get('uv') else d['s']; mp.inputs['Scale'].default_value=(s_,s_,1); L(u.outputs[0],mp.inputs[0]); L(mp.outputs[0],t.inputs[0]); return t
        t=im('kolor',0); x=nt.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1; x.inputs[7].default_value=(*d['k'],1); L(t.outputs[0],x.inputs[6]); L(x.outputs[2],b.inputs['Base Color'])
        if d['arm']:
            t=im('arm',1); s=nt.nodes.new('ShaderNodeSeparateColor'); L(t.outputs[0],s.inputs[0]); L(s.outputs[1],b.inputs['Roughness'])
        if d['nor']: t=im('normal',1); q=nt.nodes.new('ShaderNodeNormalMap'); q.uv_map='UV'; q.inputs[0].default_value=d['nor']; L(t.outputs[0],q.inputs[1]); L(q.outputs[0],b.inputs['Normal'])
    return a
# ---- siatki
GR={}                                                  # grupa -> obiekty
def ob(n,me,mt,g):
    if mt: me.materials.append(bmat(mt))
    o=bpy.data.objects.new(n,me); bpy.context.collection.objects.link(o); GR.setdefault(g,[]).append(o); return o
def uvbox(me,obr=0):
    if 'UV' in me.uv_layers: return
    u=me.uv_layers.new(name='UV').data; v=me.vertices
    for p in me.polygons:
        n=p.normal; a=max(range(3),key=lambda i:abs(n[i]))
        for li in p.loop_indices:
            c=v[me.loops[li].vertex_index].co; q=(c.y,c.z) if a==0 else (c.x,c.z) if a==1 else (c.x,c.y); u[li].uv=q if not obr else (q[1],q[0])
def zbm(n,bm,mt,g,gl=False,obr=0,kat=None):
    me=bpy.data.meshes.new(n); bm.normal_update(); bm.to_mesh(me); bm.free()
    if gl or kat:
        for p in me.polygons: p.use_smooth=True
        if kat: me.set_sharp_from_angle(angle=math.radians(kat))
    uvbox(me,obr); return ob(n,me,mt,g)
def pud(a,b,mt,g='meble',f=.004,seg=2,obr=0,T=None):
    """prostopadloscian od a do b z fazowanymi krawedziami"""
    a,b=np.minimum(a,b),np.maximum(a,b); bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); s=b-a; c=(a+b)/2
    for v in bm.verts: v.co=Vector((v.co.x*s[0],v.co.y*s[1],v.co.z*s[2]))
    f=min(f,min(s)*.45)
    if f>0: bmesh.ops.bevel(bm,geom=bm.edges[:],offset=f,segments=seg,profile=.5,affect='EDGES')
    M4=Matrix.Translation(c) if T is None else T@Matrix.Translation(c); bm.transform(M4); return zbm('p',bm,mt,g,kat=40,obr=obr)
def rura(pts,r,mt,g='drobne',seg=10,zam=False,czapy=True,plask=None,up=None):
    """rura po lamanej; r liczba lub lista; plask=(a,b) przekroj prostokatny"""
    P=[Vector(p) for p in pts]; n=len(P); bm=bmesh.new(); W=[]; pr=None; L=0
    for i in range(n):
        t=(P[(i+1)%n]-P[i-1]) if zam else (P[min(i+1,n-1)]-P[max(i-1,0)]); t.normalize()
        if pr is None: pr=Vector(up) if up else (Vector((0,0,1)) if abs(t.z)<.9 else Vector((1,0,0)))
        x=(pr-t*pr.dot(t)).normalized(); y=t.cross(x); pr=x; ri=r[i] if hasattr(r,'__len__') else r
        if plask: q=[(plask[0],plask[1]),(-plask[0],plask[1]),(-plask[0],-plask[1]),(plask[0],-plask[1])]
        else: q=[(math.cos(k*2*math.pi/seg)*ri,math.sin(k*2*math.pi/seg)*ri) for k in range(seg)]
        W.append([bm.verts.new(P[i]+x*a+y*b) for a,b in q])
    s=len(W[0])
    for i in range(n if zam else n-1):
        for k in range(s): bm.faces.new([W[i][k],W[i][(k+1)%s],W[(i+1)%n][(k+1)%s],W[(i+1)%n][k]])
    if not zam and czapy: bm.faces.new(W[0][::-1]); bm.faces.new(W[-1])
    if plask: bmesh.ops.bevel(bm,geom=[e for e in bm.edges if not e.is_boundary and e.calc_face_angle(0)>1.2],offset=min(plask)*.3,segments=2,affect='EDGES')
    return zbm('r',bm,mt,g,kat=42)
def tocz(pr,mt,loc=(0,0,0),g='drobne',seg=28,sk=(1,1),T=None,kw=0,rot=0,kat=35):
    """bryla obrotowa z profilu [(r,z)]; kw: kwadratowosc przekroju"""
    bm=bmesh.new(); W=[]
    for r,z in pr:
        w=[]
        for k in range(seg):
            a=k*2*math.pi/seg; c,s=math.cos(a),math.sin(a)
            if kw: e=2/(2+kw); c,s=math.copysign(abs(c)**e,c),math.copysign(abs(s)**e,s)
            w.append(bm.verts.new((c*r*sk[0],s*r*sk[1],z)))
        W.append(w)
    for i in range(len(W)-1):
        for k in range(seg): bm.faces.new([W[i][k],W[i][(k+1)%seg],W[i+1][(k+1)%seg],W[i+1][k]])
    if pr[0][0]>1e-4: bm.faces.new(W[0][::-1])
    if pr[-1][0]>1e-4: bm.faces.new(W[-1])
    bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-6)
    bm.transform((T or Matrix.Identity(4)) if T else Matrix.Translation(loc)@Matrix.Rotation(rot,4,'Z')); return zbm('t',bm,mt,g,kat=kat)
def zaokr(pr,r=.004,n=3):
    """zaokragla naroza profilu"""
    o=[pr[0]]
    for i in range(1,len(pr)-1):
        a,b,c=map(np.array,(pr[i-1],pr[i],pr[i+1])); u=a-b; v=c-b; lu,lv=np.linalg.norm(u),np.linalg.norm(v); q=min(r,lu*.45,lv*.45); p0,p1=b+u/lu*q,b+v/lv*q
        for k in range(n+1): t=k/n; o.append(tuple((1-t)**2*p0+2*t*(1-t)*b+t*t*p1))
    o.append(pr[-1]); return o
def etykieta(i,r,z0,z1,loc,sk,rot,kat=62,kw=0):
    bm=bmesh.new(); u=bm.loops.layers.uv.new('UV'); n=12; W=[]
    for z in(z0,z1):
        w=[]
        for k in range(n+1):
            a=-math.pi/2+math.radians(-kat+2*kat*k/n); c,s=math.cos(a),math.sin(a)
            if kw: e=2/(2+kw); c,s=math.copysign(abs(c)**e,c),math.copysign(abs(s)**e,s)
            w.append(bm.verts.new((c*(r+.0006)*sk[0],s*(r+.0006)*sk[1],z)))
        W.append(w)
    cx,cy=i%8,1-i//8
    for k in range(n):
        f=bm.faces.new([W[0][k],W[0][k+1],W[1][k+1],W[1][k]])
        for l,(a,b) in zip(f.loops,((k,0),(k+1,0),(k+1,1),(k,1))): l[u].uv=((cx+.03+.94*a/n)/8,(cy+.02+.96*b)/2)
    bm.transform(Matrix.Translation(loc)@Matrix.Rotation(rot,4,'Z')); zbm('e',bm,'etyk','drobne',gl=True)
def butla(typ,kol,et,loc,h=.2,r=.034,rot=0.,kor='pl_biel'):
    """typ: pompka, spray, klik, bank(a)"""
    x,y,z=loc; K='pl_'+kol; rot=rot-.75+rng.normal()*.12          # etykieta mniej wiecej do kamery
    sk=(1,.72) if typ in('klik','spray') and h>.17 else (1,1); kw=1.2 if typ=='bank' else 0
    T=Matrix.Translation(loc)@Matrix.Rotation(rot,4,'Z'); q=lambda *p:T@Vector(p)
    pr=zaokr([(0,0),(r*.96,0),(r,h*.04),(r,h*.70),(r*.80,h*.80),(r*.36,h*.865),(r*.36,h*.93),(0,h*.93)],.012 if h>.15 else .006,4)
    if typ=='bank': pr=zaokr([(0,0),(r,0),(r,h*.62),(r*.45,h*.88),(r*.32,h*.9),(r*.32,h*.95),(0,h*.95)],.03,5)
    tocz(pr,K,loc,sk=sk,rot=rot,kw=kw); etykieta(et,r,h*.10,h*.62 if typ!='bank' else h*.52,loc,sk,rot,kw=kw)
    zt=h*.93
    if typ=='pompka':
        tocz([(r*.42,zt-.012),(r*.44,zt+.012),(r*.2,zt+.016),(r*.13,zt+.018),(r*.13,zt+.038),(0,zt+.038)],kor,loc,rot=rot,seg=16); rura([q(0,.008,zt+.042),q(0,-.012,zt+.043),q(0,-.036,zt+.037),q(0,-.042,zt+.030)],[.0085,.009,.0055,.004],kor,seg=10)
    elif typ=='spray':
        tocz([(r*.45,zt-.01),(r*.45,zt+.014),(r*.28,zt+.018),(r*.26,zt+.04),(0,zt+.04)],kor,loc,rot=rot,seg=16); rura([q(0,.030,zt+.050),q(0,.02,zt+.056),q(0,-.02,zt+.054),q(0,-.044,zt+.050)],[.008,.013,.012,.008],kor,seg=10); rura([q(0,-.022,zt+.044),q(0,-.034,zt+.028),q(0,-.033,zt+.006),q(0,-.040,zt-.006)],.0045,kor,seg=8)
    elif typ=='klik': tocz(zaokr([(r*.50,zt-.012),(r*.50,zt+.022),(0,zt+.022)],.004),kor,loc,sk=(1,.9),rot=rot,seg=20)
    else:
        tocz([(r*.40,h*.93),(r*.40,h*1.0),(0,h*1.0)],kor,loc,rot=rot,seg=18); rura([q(r*.75,0,h*.52),q(r*1.18,0,h*.60),q(r*1.05,0,h*.78),q(r*.42,0,h*.84)],.011,K,seg=10)
def recznik(x0,y0,z0,w,d,n,kol,rot=0,g='drobne',gr=.028):
    """zlozony recznik: n warstw, miekkie brzegi"""
    T=Matrix.Translation((x0,y0,0))@Matrix.Rotation(rot,4,'Z'); z=z0
    for i in range(n):
        bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); 
        for v in bm.verts: v.co=Vector((v.co.x*(w+rng.normal()*.006),v.co.y*(d+rng.normal()*.006),v.co.z*gr))
        bmesh.ops.bevel(bm,geom=bm.edges[:],offset=gr*.46,segments=3,affect='EDGES'); bmesh.ops.subdivide_edges(bm,edges=[e for e in bm.edges if e.calc_length()>.06],cuts=9,use_grid_fill=True)
        a,b,c=rng.uniform(0,6,3); ox,oy=rng.normal(size=2)*.004
        for v in bm.verts:
            p=v.co; k=min(1,max(0,(w/2-abs(p.x))/.05))*min(1,max(0,(d/2-abs(p.y))/.05)); p.z+=(.005*math.sin(p.x*17+a)*math.cos(p.y*15+b)+.004*math.sin(p.x*9+p.y*21+c))-(1-k)*.004*(p.z>0); p.z+=z+gr/2; p.x+=ox; p.y+=oy
        bm.transform(T); zbm('rec',bm,'rec_'+kol,g,gl=True); z+=gr*.93
    return z
def poducha(x0,y0,x1,y1,z,h,kol):
    bm=bmesh.new(); N=26; V=[[None]*(N+1) for _ in range(N+1)]; a,b=rng.uniform(0,6,2)
    for i in range(N+1):
        for j in range(N+1):
            u,v=i/N,j/N; k=(min(u,1-u,v,1-v)*5); k=min(1,k)**.5; x=x0+(x1-x0)*u; y=y0+(y1-y0)*v; V[i][j]=bm.verts.new((x,y,z+h*k*(.8+.16*math.sin(x*19+a+2*math.sin(y*11))+.14*math.sin(y*23+b)+.1*math.sin((x+y)*37))))
    for i in range(N):
        for j in range(N): bm.faces.new([V[i][j],V[i+1][j],V[i+1][j+1],V[i][j+1]])
    zbm('pod',bm,'rec_'+kol,'drobne',gl=True)
def szczotka(p,rot=0,d=.19,kol='drewno_u',stoi=False):
    T=Matrix.Translation(p)@Matrix.Rotation(rot,4,'Z'); q=lambda *a:T@Vector(a)
    pud((-d/2,-.028,.018),(d/2,.028,.042),kol,'drobne',.010,3,T=T); pud((-d/2+.012,-.022,0),(d/2-.012,.022,.018),'wlosie','drobne',.003,1,T=T)
def szczotka_u(p,rot=0,tilt=0):
    T=Matrix.Translation(p)@Matrix.Rotation(rot,4,'Z')@Matrix.Rotation(tilt,4,'X'); pud((-.045,-.03,0),(.045,.03,.014),'czarny','drobne',.006,2,T=T); pud((-.04,-.026,-.012),(.04,.026,0),'wlosie','drobne',.002,1,T=T)
    rura([T@Vector((.04,0,.007)),T@Vector((.08,0,.008)),T@Vector((.13,0,.006)),T@Vector((.18,0,.004))],[.007,.009,.0115,.008],'drewno_u')
def zluk(p0,p1,p2,n=8): return [tuple((1-t)**2*np.array(p0)+2*t*(1-t)*np.array(p1)+t*t*np.array(p2)) for t in np.linspace(0,1,n+1)]
# ============ BRYLA ============
X0,Y0,ZS=-2.3,-2.7,3.15
def plasz(a,b,c,d,mt,g,n=1):
    a,b,c,d=map(lambda q:np.array(q,float),(a,b,c,d)); ku=np.array([3.,1.4,1.5]) if g!='ulica' else np.array([15.,0,50])
    if np.cross(b-a,d-a)@(ku-a)<0: b,d=d,b
    bm=bmesh.new(); V=[[bm.verts.new((a*(1-i/n)+b*(i/n))*(1-j/n)+(d*(1-i/n)+c*(i/n))*(j/n)) for j in range(n+1)] for i in range(n+1)]
    for i in range(n):
        for j in range(n): bm.faces.new([V[i][j],V[i+1][j],V[i+1][j+1],V[i][j+1]])
    return zbm('pl',bm,mt,g)
plasz((X0,Y0,0),(XO,Y0,0),(XO,YS,0),(X0,YS,0),'gres','podloga')
ZK=1.65                                                # wysokosc glazury
def sciana(a,b,n):
    a,b=np.array(a),np.array(b); w=np.array(n)*.010
    plasz((*(a),0),(*(b),0),(*b,ZS),(*a,ZS),'tynk','sciany')
    c=np.stack([a,b,a+w,b+w]); pud((*c.min(0),0),(*c.max(0),ZK),'glazura','sciany',.002,1)
sciana((XO,YS),(X0,YS),(0,-1)); sciana((X0,YS),(X0,Y0),(1,0)); sciana((X0,Y0),(XO,Y0),(0,1))
plasz((X0,YS,ZS),(XO,YS,ZS),(XO,Y0,ZS),(X0,Y0,ZS),'sufit','sciany')
# sciana okienna
ZP=.52; GL=.28
pud((XO,-1.0,0),(XO+GL,YS,ZP),'tynk','sciany',.002); pud((XO,Y0,2.95),(XO+GL,YS,ZS),'tynk','sciany',.002); pud((XO,5.15,0),(XO+GL,YS+.0,ZS),'tynk','sciany',.002); pud((XO,Y0,0),(XO+GL,-2.30,ZS),'tynk','sciany',.002); pud((XO,-1.0,0),(XO+GL,-.94,2.95),'tynk','sciany',.002); pud((XO,-2.3,-.02),(XO+GL+.1,-1.0,.012),'stal_c','meble',.004)
pud((XO-.035,-1.0,ZP),(XO+GL,5.18,ZP+.035),'bialy','sciany',.005); pud((XO-.012,-1.0,0),(XO,YS,.10),'glazura','sciany',.003)
for y in(5.12,3.55,1.75,.15,-.90): pud((XO+.10,y-.035,ZP),(XO+.19,y+.035,2.95),'rama','meble',.004)
for z in(ZP+.06,2.92): pud((XO+.11,-.92,z-.035),(XO+.18,5.12,z+.035),'rama','meble',.004)
# drzwi wejsciowe (szklane, ruchome) i oscieznica
DY0,DY1,DXX=-2.22,-1.08,XO+.12
for y in(-2.26,-1.04): pud((XO+.08,y-.04,0),(XO+.18,y+.04,2.95),'rama','meble',.004)
for z in(2.26,2.92): pud((XO+.08,-2.3,z-.035),(XO+.18,-1.0,z+.035),'rama','meble',.004)
g='dyn_drzwi'
for y in(DY0+.035,DY1-.035): pud((DXX-.02,y-.035,.02),(DXX+.02,y+.035,2.215),'rama',g,.004)
for z,q in((.10,.08),(2.18,.035)): pud((DXX-.02,DY0+.07,z-q),(DXX+.02,DY1-.07,z+q),'rama',g,.004)
for s_ in(-1,1): rura([(DXX+s_*.02,DY1-.10,.85),(DXX+s_*.065,DY1-.10,.88),(DXX+s_*.065,DY1-.10,1.42),(DXX+s_*.02,DY1-.10,1.45)],.012,'chrom',g)
g='dyn_kartka'; ky=(DY0+DY1)/2
bm=bmesh.new(); u=bm.loops.layers.uv.new('UV')
for s_ in(-1,1):
    f=bm.faces.new([bm.verts.new((DXX-.032-.002*s_,ky+a*s_*-1,1.42+b)) for a,b in((-.17,0),(.17,0),(.17,.21),(-.17,.21))]); 
    for l,q in zip(f.loops,((0,0),(1,0),(1,1),(0,1))): l[u].uv=((q[0]+(0 if s_>0 else 1))/2,q[1])
zbm('kk',bm,'kartka',g); rura([(DXX-.032,ky-.14,1.63),(DXX-.030,ky,1.78),(DXX-.032,ky+.14,1.63)],.0015,'guma',g,seg=5); tocz([(0,0),(.012,.0),(.010,.008),(0,.010)],'chrom',g=g,T=Matrix.Translation((DXX-.026,ky,1.78))@Matrix.Rotation(-math.pi/2,4,'Y'),seg=12)
# drzwi zaplecza i lustro za plecami kamery
pud((X0,-1.2,0),(X0+.045,-.2,2.12),'drzwi','meble',.004); pud((X0,-1.29,0),(X0+.06,-1.2,2.21),'bialy','meble',.004); pud((X0,-.2,0),(X0+.06,-.11,2.21),'bialy','meble',.004); pud((X0,-1.29,2.12),(X0+.06,-.11,2.21),'bialy','meble',.004); rura([(X0+.045,-.33,1.03),(X0+.10,-.33,1.03),(X0+.10,-.46,1.03)],.010,'chrom')
pud((1.0,Y0+.01,.95),(3.4,Y0+.035,2.15),'lustro','meble',.003); pud((.96,Y0+.008,.91),(3.44,Y0+.028,2.19),'rama','meble',.003)
pud((.9,Y0+.01,.80),(3.5,Y0+.45,.84),'dab','meble',.004,obr=0)
for i in range(7): butla(['pompka','spray','klik'][i%3],['biel','jasnobl','grafit','mieta','roz'][i%5],i,(1.2+i*.12,Y0+.2,.84),rot=math.pi)
for (x,y) in((1.4,1.4),(4.6,1.4),(1.4,4.1),(4.6,4.1),(7.2,2.6)): pud((x-.6,y-.07,ZS-.05),(x+.6,y+.07,ZS-.02),'lampa','meble',.004); pud((x-.62,y-.09,ZS-.04),(x+.62,y+.09,ZS),'bialy','meble',.003)
# ============ STOL ============
TX0,TX1,TY0,TY1,TZ=.92,2.10,1.10,1.98,.82
def plyta(x0,y0,x1,y1,z0,z1,r,mt,g='meble',f=.006,n=8):
    bm=bmesh.new(); v=[]
    for cx,cy,a0 in((x1-r,y1-r,0),(x0+r,y1-r,90),(x0+r,y0+r,180),(x1-r,y0+r,270)):
        for k in range(n+1): a=math.radians(a0+90*k/n); v.append(bm.verts.new((cx+r*math.cos(a),cy+r*math.sin(a),z0)))
    fc=bm.faces.new(v); e=bmesh.ops.extrude_face_region(bm,geom=[fc]); bmesh.ops.translate(bm,verts=[q for q in e['geom'] if isinstance(q,bmesh.types.BMVert)],vec=(0,0,z1-z0)); bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    if f: bmesh.ops.bevel(bm,geom=[x for x in bm.edges if abs(x.verts[0].co.z-x.verts[1].co.z)<1e-6],offset=f,segments=3,affect='EDGES')
    return zbm('pt',bm,mt,g,kat=35)
plyta(TX0,TY0,TX1,TY1,TZ-.045,TZ-.004,.07,'stal','stol',.008); plyta(TX0+.012,TY0+.012,TX1-.012,TY1-.012,TZ-.02,TZ,.06,'blat','stol',.003)
plyta(TX0+.05,TY0+.05,TX1-.05,TY1-.05,TZ-.075,TZ-.045,.05,'stal_c','stol',.004)
pud((1.0,1.17,TZ-.13),(2.02,1.22,TZ-.075),'lakier','stol'); pud((1.0,1.86,TZ-.13),(2.02,1.91,TZ-.075),'lakier','stol')
pud((.98,1.17,.03),(2.04,1.23,.09),'lakier','stol'); pud((.98,1.85,.03),(2.04,1.91,.09),'lakier','stol'); pud((.98,1.23,.03),(1.04,1.85,.09),'lakier','stol'); pud((1.98,1.23,.03),(2.04,1.85,.09),'lakier','stol')
for y in(1.255,1.80):
    for a,b in(((1.05,.10),(1.95,TZ-.13)),((1.95,.10),(1.05,TZ-.13))): rura([(a[0],y+(.022 if a[0]<1.5 else 0),a[1]),(b[0],y+(.022 if a[0]<1.5 else 0),b[1])],0,'lakier','stol',plask=(.028,.010),up=(0,0,1))
    tocz([(0,-.03),(.016,-.03),(.016,.03),(0,.03)],'chrom',g='stol',T=Matrix.Translation((1.5,y+.01,(TZ-.03)/2))@Matrix.Rotation(math.pi/2,4,'X'),seg=16)
for q in((1.0,1.2),(2.02,1.2),(1.0,1.88),(2.02,1.88)): tocz(zaokr([(0,0),(.028,0),(.028,.03),(0,.03)],.004),'guma',(*q,0),'stol',seg=18)
tocz([(.045,.05),(.045,.42),(.032,.42),(.032,TZ-.08)],'stal_c',(1.5,1.54,0),'stol'); tocz([(.0,.03),(.09,.03),(.09,.075),(.05,.085),(0,.085)],'lakier',(1.5,1.54,0),'stol')
# ramie
AX,AY=TX0-.035,1.60
pud((AX-.01,AY-.05,TZ-.10),(TX0+.105,AY+.05,TZ+.010),'stal_c','stol',.008); pud((AX-.026,AY-.026,TZ-.20),(AX+.026,AY+.026,TZ+.42),'stal','stol',.005)
rura([(AX,AY,TZ+.20),(AX,AY,TZ+.97)]+[(AX+(1-math.cos(a))*.20,AY,TZ+.97+math.sin(a)*.20) for a in np.linspace(0,math.pi/2,12)[1:]]+[(AX+.50,AY,TZ+1.17)],0,'stal','stol',plask=(.0175,.0175),up=(1,0,0))
for z,s in((TZ+.33,1),(TZ-.08,1),(TZ-.16,-1)):
    T=Matrix.Translation((AX,AY-.026,z))@Matrix.Rotation(math.pi/2,4,'X'); tocz([(.006,0),(.006,.022)],'chrom',g='stol',T=T,seg=10); tocz(zaokr([(.010,.018),(.021,.022),(.021,.040),(0,.042)],.004),'czarny',g='stol',T=T,seg=12)
def lancuch(p,n,g='stol'):
    x,y,z=p
    for i in range(n):
        c=z-.012-i*.026; rura([(x+(math.cos(a)*.007 if i%2 else 0),y+(0 if i%2 else math.cos(a)*.007),c+math.sin(a)*.017) for a in np.linspace(0,2*math.pi,13)[:-1]],.0022,'chrom',g,seg=6,zam=True)
    return z-n*.026
rura([(AX+.46,AY,TZ+1.155),(AX+.46,AY,TZ+1.135)],.004,'chrom','stol'); lancuch((AX+.46,AY,TZ+1.142),6)
# ============ ZLEW ============
ZX0,ZX1,ZY0,ZY1=.95,2.42,4.72,5.585; ZD,ZR,ZT=.46,.97,1.52; g='meble'
pud((ZX0,ZY0,ZD),(ZX1,ZY0+.02,ZR),'stal',g); pud((ZX0,ZY0,ZD),(ZX1,ZY1,ZD+.02),'stal',g); pud((ZX0,ZY1-.02,ZD),(ZX1,ZY1,ZT),'stal',g)
for x in(ZX0,ZX1-.02):
    bm=bmesh.new(); pr=[(ZY0,ZD),(ZY1,ZD),(ZY1,ZT),(ZY1-.09,ZT),(ZY0,ZR)]; v=[bm.verts.new((x,y,z)) for y,z in pr]; f=bm.faces.new(v); e=bmesh.ops.extrude_face_region(bm,geom=[f]); bmesh.ops.translate(bm,verts=[q for q in e['geom'] if isinstance(q,bmesh.types.BMVert)],vec=(.02,0,0)); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bmesh.ops.bevel(bm,geom=bm.edges[:],offset=.003,segments=2,affect='EDGES'); zbm('bok',bm,'stal',g,kat=40)
    rura([(x+.01,ZY0+.005,ZR+.006),(x+.01,ZY1-.09,ZT+.006),(x+.01,ZY1,ZT+.006)],0,'stal',g,plask=(.007,.017),up=(0,0,1))
rura([(ZX0,ZY0+.008,ZR+.006),(ZX1,ZY0+.008,ZR+.006)],0,'stal',g,plask=(.007,.018),up=(0,0,1)); rura([(ZX0,ZY1-.012,ZT+.004),(ZX1,ZY1-.012,ZT+.004)],0,'stal',g,plask=(.006,.013),up=(0,0,1))
pud((ZX0+.02,ZY0+.02,.70),(ZX1-.02,ZY1-.02,.715),'stal',g)
DX0,DX1=ZX0+.11,ZX0+.75                                # drzwiczki
pud((DX0,ZY0-.014,ZD+.09),(DX1,ZY0,ZR-.012),'stal',g,.004); 
for x in(DX0-.004,DX1+.002): pud((x,ZY0-.003,ZD+.09),(x+.004,ZY0+.001,ZR-.01),'czarny',g,0)
for z in(ZD+.16,ZR-.11):
    pud((DX0-.035,ZY0-.020,z-.03),(DX0+.035,ZY0-.012,z+.03),'chrom',g,.002); rura([(DX0,ZY0-.022,z-.032),(DX0,ZY0-.022,z+.032)],.006,'chrom',g)
rura([(DX1-.05,ZY0-.022,ZR-.16),(DX1+.05,ZY0-.022,ZR-.16)],.006,'chrom',g); rura([(DX1-.025,ZY0-.020,ZR-.16),(DX1-.025,ZY0-.045,ZR-.16)],.007,'chrom',g); pud((DX1+.02,ZY0-.026,ZR-.18),(DX1+.05,ZY0-.012,ZR-.14),'chrom',g,.002)
for x in(ZX0+.05,ZX1-.05):
    for y in(ZY0+.06,ZY1-.05): rura([(x,y,.02),(x,y,ZD)],.021,'stal',g,seg=16); tocz([(0,0),(.026,0),(.026,.035),(.02,.04)],'guma',(x,y,0),g,seg=14)
    rura([(x,ZY0+.06,.17),(x,ZY1-.05,.17)],.013,'stal',g)
rura([(ZX0+.05,ZY1-.05,.17),(ZX1-.05,ZY1-.05,.17)],.013,'stal',g)
sx=ZX0+.62; rura([(sx,5.15,ZD),(sx,5.15,.30)]+[(sx+.065-.065*math.cos(a),5.15,.30-.075*math.sin(a)) for a in np.linspace(0,math.pi,10)[1:]]+[(sx+.13,5.15,.33),(sx+.20,5.2,.37),(sx+.5,5.4,.40),(sx+.5,5.6,.40)],[.032]*3+[.028+.003*(i%2) for i in range(9)]+[.026]*3,'bialy',g,seg=16)
# bateria, sluchawka, waz
bx=ZX0+.86; yb=ZY1-.02
for dx in(-.075,.075): tocz([(.026,0),(.026,.006),(.013,.010),(.013,.045)],'chrom',T=Matrix.Translation((bx+dx,yb,1.32))@Matrix.Rotation(math.pi/2,4,'X'),seg=18)
rura([(bx-.10,yb-.05,1.32),(bx+.10,yb-.05,1.32)],.018,'chrom',seg=16)
for s in(-1,1): tocz(zaokr([(.013,0),(.024,.004),(.022,.036),(0,.038)],.004),'chrom',T=Matrix.Translation((bx+s*.095,yb-.05,1.32))@Matrix.Rotation(s*math.pi/2,4,'Y'),seg=14)
rura([(bx,yb-.05,1.33),(bx,yb-.07,1.37),(bx,yb-.12,1.38),(bx,yb-.15,1.35)],[.014,.014,.012,.012],'chrom'); hx=bx+.27
tocz([(.018,0),(.018,.05)],'chrom',T=Matrix.Translation((hx,yb,1.36))@Matrix.Rotation(math.pi/2,4,'X'),seg=14); rura([(hx,yb-.055,1.24),(hx,yb-.06,1.30),(hx,yb-.065,1.40),(hx,yb-.075,1.46)],[.011,.013,.013,.016],'chrom'); tocz(zaokr([(.012,-.02),(.045,0),(.045,.012),(0,.016)],.005),'chrom',T=Matrix.Translation((hx,yb-.07,1.48))@Matrix.Rotation(math.radians(115),4,'X'),seg=24)
rura(sum([zluk((bx,yb-.05,1.30),(bx+.01,yb-.12,.88),(bx+.15,yb-.13,.86),12)[:-1],zluk((bx+.15,yb-.13,.86),(bx+.30,yb-.12,.88),(hx,yb-.055,1.24),12)],[]),.0075,'chrom',seg=8)
rx=ZX1-.15; rura([(rx-.05,yb-.045,1.22),(rx+.05,yb-.045,1.22)],.012,'chrom'); rura([(rx-.05,yb-.045,1.22),(rx-.09,yb-.075,1.215),(rx-.095,yb-.08,1.19)],.008,'chrom'); rura([(rx,yb,1.22),(rx,yb-.05,1.22)],.012,'chrom'); rura(zluk((rx,yb-.05,1.21),(rx+.03,yb-.09,1.0),(rx+.0,yb-.10,.80),8),.006,'chrom',seg=8); rura([(rx+.045,yb-.045,1.24),(rx+.055,yb-.06,1.20)],.007,'chrom')
# kosz druciany na szampony
kx0,kx1,kz=ZX0+.10,ZX0+.44,1.20
for z in(kz,kz+.07): rura([(kx0,yb,z),(kx0,yb-.11,z),(kx1,yb-.11,z),(kx1,yb,z)],.0028,'chrom',seg=6)
for i in range(12): x=kx0+(kx1-kx0)*i/11; rura([(x,yb,kz),(x,yb-.11,kz),(x,yb-.11,kz+.07)],.0016,'chrom',seg=5)
butla('pompka','biel',0,(kx0+.07,yb-.058,kz+.003),.19,.036); butla('pompka','biel',8,(kx0+.17,yb-.058,kz+.003),.19,.036); butla('pompka','bursztyn',10,(kx0+.27,yb-.058,kz+.003),.165,.034,kor='pl_czern')
# mata
plyta(1.02,4.02,2.32,4.62,0,.012,.02,'mata','stol',.004)
# ============ REGAL LEWY ============
def regal(x0,x1,y0,y1,zt,polki,blat,g='meble',n=.02,gr=.035):
    for x in(x0+n,x1-n):
        for y in(y0+n,y1-n): pud((x-n,y-n,.015),(x+n,y+n,zt-gr),'stal',g,.003); tocz([(0,0),(n*.9,0),(n*.9,.016)],'guma',(x,y,0),g,seg=10)
    pud((x0-.015,y0-.015,zt-gr),(x1+.015,y1,zt),blat,g,.004); pud((x0,y0,zt-gr-.05),(x1,y0+.02,zt-gr),'stal',g,.002); pud((x0,y0,zt-gr-.05),(x0+.02,y1,zt-gr),'stal',g,.002)
    for z in polki: pud((x0+.002,y0+.002,z-.03),(x1-.002,y1,z),'stal',g,.004)
regal(-.75,.62,4.72,5.55,.90,(.50,.14),'stal')
tocz(zaokr([(.018,0),(.055,0),(.055,.22),(.018,.22)],.004),'papier',(.12,5.20,.90)); butla('pompka','blekit',5,(.40,5.10,.90),.215,.045,kor='pl_czern'); szczotka((.33,4.85,.90),.15,.20)
butla('klik','zolty',7,(.33,5.35,.50),.24,.045); butla('bank','biel',15,(.47,5.05,.50),.25,.062,kor='pl_czerwien')
def koszyk(x0,y0,x1,y1,z,h,mt,uch=False,gr=.005,G='meble'):
    for a,b in(((x0,y0),(x1,y0+gr)),((x0,y1-gr),(x1,y1)),((x0,y0),(x0+gr,y1)),((x1-gr,y0),(x1,y1))): pud((*a,z),(*b,z+h),mt,G,.002,1)
    pud((x0,y0,z),(x1,y1,z+.006),mt,G,0); rura([(x0,y0,z+h),(x1,y0,z+h),(x1,y1,z+h),(x0,y1,z+h)],.006,mt,G,seg=6,zam=True)
    if uch: pud(((x0+x1)/2-.035,y0-.003,z+h*.62),((x0+x1)/2+.035,y0+.002,z+h*.80),'czarny',G,.003)
koszyk(-.10,4.85,.20,5.20,.50,.13,'pl_turkus'); 
for i in range(6): x,y=rng.uniform(-.05,.15),rng.uniform(4.9,5.15); rura([(x,y,.53),(x+rng.normal()*.03,y+rng.normal()*.03,.70)],.013,['czarny','drewno_u','szary'][i%3])
recznik(.36,5.05,.14,.40,.34,4,'szary',.03,gr=.045); butla('klik','jasnobl',6,(.04,5.0,.14),.24,.05,kor='pl_biel'); butla('klik','jasnobl',9,(-.10,5.1,.14),.24,.05)
# ============ KOSZ, STOLIKI ============
tocz(zaokr([(.0,.0),(.165,.0),(.165,.03),(.160,.032),(.160,.56),(.0,.56)],.006),'stal',(2.80,5.20,0),'meble',36,sk=(1,.95),kw=.9); tocz(zaokr([(.170,.555),(.172,.60),(.155,.625),(0,.63)],.012,4),'czarny',(2.80,5.20,0),'meble',36,sk=(1,.95),kw=.9); pud((2.76,4.98,.012),(2.84,5.05,.026),'czarny','meble',.005)
regal(3.12,4.58,4.98,5.54,.92,(.52,.12),'dab')
regal(6.20,7.80,4.98,5.54,.92,(.55,.16),'dab')
z=.92; butla('spray','biel',12,(3.30,5.25,z),.20,.040,kor='pl_zielen'); szczotka((3.42,5.12,z),.35,.18); butla('klik','grafit',2,(3.62,5.36,z),.17,.028,kor='pl_czern'); szczotka((3.66,5.12,z),.1,.20,'pl_czerwien'); szczotka((3.66,5.12,z+.042),.16,.19); butla('spray','grafit',2,(4.10,5.42,z),.19,.032,kor='pl_czern'); recznik(3.95,5.25,z,.22,.18,2,'brudny',.2)
i=0
for zz,l in((.52,'biel mleko biel grafit biel biel'),(.12,'biel biel mleko biel jasnobl biel')):
    for k in l.split(): 
        butla(['pompka','klik','pompka'][i%3],k,(i*3)%16,(3.27+(i%6)*.105+rng.normal()*.01,5.13+rng.normal()*.02,zz),.21,.040); butla('klik',['biel','jasnobl','mleko'][i%3],(i*5+1)%16,(3.30+(i%6)*.105,5.35,zz),.22,.038); i+=1
for q in(4.05,4.3): recznik(q,5.25,.52,.20,.30,4,['krem','szary'][q>4.1],gr=.035); koszyk(q-.10,5.08,q+.11,5.40,.12,.18,'kremowy',1)
# suszarki
def suszarka(p,rot,mt='fiolet_l',sk=1.,tilt=0.):
    T=Matrix.Translation(p)@Matrix.Rotation(rot,4,'Z')@Matrix.Rotation(tilt,4,'Y')@Matrix.Scale(sk,4); R=T@Matrix.Rotation(math.pi/2,4,'Y')
    tocz(zaokr([(0,-.075),(.030,-.075),(.043,-.045),(.043,.01),(.030,.07),(.026,.10)],.012,4),mt,T=R,seg=26); tocz([(.027,.095),(.027,.105),(.021,.15),(.018,.15),(.018,.10)],'czarny',T=R,seg=22); tocz([(.030,-.078),(.034,-.070)],'czarny',T=R,seg=22)
    q=lambda *a:T@Vector(a); rura([q(-.015,0,-.03),q(-.018,0,-.08),q(-.022,0,-.13),q(-.028,0,-.165)],[.018,.016,.0155,.012],mt,seg=16); pud((-.005,-.006,-.085),(.002,.006,-.055),'czarny','drobne',.002,1,T=T); return q(-.028,0,-.165)
u=suszarka((4.32,5.32,1.36),math.pi+.35); rura([u,(4.35,5.34,1.10),(4.36,5.34,.95)],.010,'czarny'); tocz([(0,0),(.09,0),(.09,.012),(0,.018)],'czarny',(4.36,5.34,.92)); rura([(4.30,5.25,.93),(4.40,5.13,.93),(4.52,5.2,.93),(4.50,5.35,.93)],.004,'guma',seg=6)
# stolik 2
z=.92; butla('spray','pudrowy',3,(6.34,5.33,z),.19,.036,kor='pl_roz'); recznik(6.56,5.22,z,.26,.18,2,'szary',.1); butla('klik','rudy',4,(7.42,5.38,z),.17,.028,kor='pl_czern'); szczotka((6.95,5.18,z),-.3,.2); szczotka_u((7.12,5.12,z+.014),.4); recznik(7.2,5.35,z,.2,.16,1,'brudny',.3); koszyk(6.72,5.28,6.92,5.46,z,.09,'chrom')
for i,(k,c,ko) in enumerate((('klik','rudy','pl_czern'),('klik','roz','pl_biel'),('klik','bursztyn','pl_czern'),('klik','mleko','pl_grafit'))): butla(k,c,(i*4+3)%16,(6.72+i*.095,5.15,.55),.17,.036,kor=ko)
koszyk(6.28,5.05,6.62,5.42,.55,.15,'kremowy',1); koszyk(7.14,5.05,7.40,5.42,.55,.15,'kremowy',1); koszyk(7.44,5.05,7.70,5.42,.55,.15,'wiklina',1); koszyk(6.26,5.05,6.68,5.42,.16,.20,'kremowy',1); koszyk(6.74,5.05,7.12,5.42,.16,.20,'bialy',1); koszyk(7.18,5.05,7.68,5.42,.16,.22,'wiklina',1)
for i in range(7): recznik([6.45,6.93,7.42][i%3],5.24,[.30,.62,.30][i%3]+.001*i,.22,.26,1,['krem','szary','rozowy'][i%3])
# ============ RZECZY NA SCIANIE (wspolrzedne z obrazka) ============
YW=YS-.012
def polka(u0,v0,u1,v1):
    x0,z=sc(u0,v0); x1,_=sc(u1,v1); pud((x0,YS-.23,z-.03),(x1,YS,z),'dab','meble',.004)
    for x in(x0+.10,x1-.14): pud((x-.012,YS-.20,z-.036),(x+.012,YS,z-.030),'rama','meble',.001); pud((x-.012,YS-.006,z-.22),(x+.012,YS,z-.03),'rama','meble',.001); rura([(x,YS-.006,z-.19),(x,YS-.17,z-.036)],0,'rama','meble',plask=(.003,.011),up=(0,1,1))
    return x0,x1,z
x0,x1,z=polka(423,76,588,76); w=(x1-x0)
for i,(t,k,e,h,r,ko) in enumerate((('pompka','biel',0,.235,.044,'pl_biel'),('pompka','biel',1,.225,.040,'pl_biel'),('klik','grafit',2,.185,.034,'pl_czern'),('spray','roz',3,.215,.045,'pl_biel'),('klik','biel',8,.115,.026,'pl_biel'),('klik','pudrowy',4,.185,.036,'pl_czern'),('spray','blekit',5,.215,.040,'pl_czern'))): butla(t,k,e,(x0+w*(.15+.093*i),YS-.12,z),h,r,kor=ko)
pud((x0+w*.80,YS-.17,z),(x0+w*.97,YS-.09,z+.05),'drewno_u','drobne',.01,3); pud((x0+w*.805,YS-.165,z+.05),(x0+w*.965,YS-.095,z+.09),'wlosie','drobne',.003)
x0,x1,z=polka(702,71,812,69); w=x1-x0
recznik(x0+w*.28,YS-.12,z,w*.34,.17,5,'szary',gr=.040)
for i,(k,e) in enumerate((('blekit',5),('roz',3),('pudrowy',4),('zolty',7),('mieta',14),('turkus',9))): butla('klik',k,e,(x0+w*(.52+.082*i),YS-.11,z),[.23,.19,.17,.24,.24,.23][i],.036,kor=['pl_jasnobl','pl_biel','pl_biel','pl_czern','pl_biel','pl_czern'][i])
def listwa(u0,v0,u1,v1,h=.05):
    a,za=sc(u0,v0); b,zb=sc(u1,v1); zz=(za+zb)/2; pud((a,YW-.018,zz-h/2),(b,YW,zz+h/2),'szary','meble',.004); return a,b,zz
def maszynka(p,mt='czarny',k2='szary',T=None):
    """maszynka do strzyzenia, ostrze w gore (+z), os z"""
    T=T or Matrix.Translation(p); tocz([(.019,-.085),(.023,-.075),(.021,-.02),(.022,.03),(.026,.055),(.025,.075),(.0,.075)],mt,T=T@Matrix.Scale(.72,4,(0,1,0)),seg=22); pud((-.021,-.010,.075),(.021,.008,.092),'chrom','drobne',.002,1,T=T)
    for i in range(9): pud((-.0195+i*.0045,-.010,.092),(-.0172+i*.0045,.0,.100),'chrom','drobne',0,T=T)
    pud((-.009,-.0195,.0),(.009,-.014,.035),k2,'drobne',.003,2,T=T); rura([T@Vector((0,0,-.085)),T@Vector((0,0,-.10))],.006,'guma',seg=8)
a,b,zz=listwa(456,134,547,130)
for i,k in enumerate(('czarny','pl_fiolet','pl_blekit','nozyce','pl_grafit')):
    x=a+(b-a)*(.14+.18*i)
    if k=='nozyce':
        for s in(-1,1): rura([(x+s*.004,YW-.03,zz+.09),(x-s*.003,YW-.03,zz),(x+s*.012,YW-.03,zz-.05)],[.002,.005,.004],'chrom',seg=6); rura([(x+s*.016+math.cos(t)*.014,YW-.03,zz-.065+math.sin(t)*.018) for t in np.linspace(0,6.28,11)[:-1]],.003,'chrom',seg=6,zam=True)
    else: maszynka((x,YW-.042,zz-.02+(.01 if i%2 else 0)),k)
a,b,zz=listwa(612,67,678,66)
def hak(x,z): rura([(x,YW-.018,z+.01),(x,YW-.045,z+.005),(x,YW-.050,z-.02),(x,YW-.038,z-.03)],.003,'chrom',seg=6)
hx=[a+(b-a)*q for q in(.12,.33,.5,.64,.77,.93)]
for x in hx: hak(x,zz)
u=suszarka((hx[0]+.04,YW-.07,zz-.62),0.0,tilt=0); rura([(hx[0],YW-.04,zz-.03),(hx[0]+.01,YW-.045,zz-.20),(hx[0]-.0,YW-.05,zz-.40),(hx[0]+.02,YW-.06,zz-.58)],[.004,.004,.012,.012],'fiolet_l'); rura([(hx[1],YW-.045,zz-.03),(hx[1]+.03,YW-.045,zz-.25),(hx[1]+.05,YW-.05,zz-.5),(hx[1]+.02,YW-.05,zz-.6)],.0045,'guma',seg=6)
for s in(-1,1): rura([(hx[4]+s*.012+math.cos(t)*.012,YW-.045,zz-.13+math.sin(t)*.018) for t in np.linspace(0,6.28,11)[:-1]],.003,'chrom',seg=6,zam=True); rura([(hx[4]+s*.012,YW-.045,zz-.11),(hx[4]-s*.004,YW-.045,zz-.03)],.0035,'chrom',seg=6)
def szmata(x,z,w,h,kol,n=6,amp=.018):
    bm=bmesh.new(); NU,NV=30,34; V=[]
    for j in range(NV+1):
        t=j/NV; W=w*(.10+.90*min(1,(t*1.6))**.7); r=[]
        for i in range(NU+1): u=i/NU-.5; r.append(bm.verts.new((x+u*W+.01*math.sin(t*3+x*9),YW-.045-amp*(1-.3*t)*math.sin(u*n*6.28+1.3*math.sin(t*2.5)+x*7)-.004,z-t*h-.05*h*abs(u)*2*t*(1 if u>0 else .3))))
        V.append(r)
    for j in range(NV):
        for i in range(NU): bm.faces.new([V[j][i],V[j+1][i],V[j+1][i+1],V[j][i+1]])
    zbm('sz',bm,'rec_'+kol,'drobne',gl=True)
szmata(hx[3],zz-.42,.13,1.0,'brudny',3,.012); rura([(hx[2],YW-.045,zz-.03),(hx[2]+.02,YW-.045,zz-.2),(hx[3],YW-.045,zz-.44)],.005,'guma',seg=6); szmata(hx[5]+.05,zz-.05,.34,1.25,'szary',4,.026)
a,b,zz=listwa(714,118,778,115)
for i in range(8):
    x=a+(b-a)*(.10+.115*i); L=[.17,.16,.20,.15,.13,.17,.12,.21][i]; k=['chrom','chrom','pl_roz','chrom','pl_mleko','chrom','chrom','czarny'][i]; rura([(x,YW-.03,zz+.06),(x+.003,YW-.03,zz),(x-.004,YW-.032,zz-L)],[.002,.005,.0035],'chrom',seg=6); rura([(x-.004,YW-.032,zz-L*.55),(x-.006,YW-.033,zz-L-.05)],[.006,.005],k,seg=8)
x,z=sc(395,157); pud((x-.075,YS-.11,z-.13),(x+.075,YS-.01,z+.13),'bialy','drobne',.025,4); pud((x-.03,YS-.11,z-.155),(x+.03,YS-.05,z-.125),'szary','drobne',.006); tocz([(0,0),(.016,0),(.012,.012),(0,.030)],'szary',T=Matrix.Translation((x,YS-.112,z-.03))@Matrix.Scale(.15,4,(0,1,0)),seg=14)
# zgrzeblo/wieszak po lewej
x,z=sc(20,180); pud((x-.35,YW-.02,z-.03),(x+.12,YW,z+.03),'czarny','drobne',.006); pud((x-.10,YW-.05,z-.01),(x+.10,YW-.02,z+.04),'szary','drobne',.012,3); rura([(x+.03,YW-.04,z-.01),(x+.05,YW-.045,z-.09),(x+.075,YW-.045,z-.20),(x+.10,YW-.045,z-.30)],[.010,.014,.017,.013],'czarny'); rura([(x+.03,YW-.041,z+.0),(x+.047,YW-.0455,z-.08)],[.012,.0155],'drewno_u')
# sciagaczka (stoi przy scianie)
x=5.92; rura([(x,YS-.05,1.18),(x,YS-.16,.18)],.011,'pl_turkus'); rura([(x,YS-.05,1.30),(x,YS-.05,1.17)],.014,'czarny'); rura([(x,YS-.16,.18),(x-.02,YS-.17,.10),(x-.12,YS-.19,.04)],.008,'chrom'); rura([(x,YS-.16,.18),(x+.02,YS-.17,.10),(x+.12,YS-.19,.04)],.008,'chrom'); pud((x-.24,YS-.21,.012),(x+.24,YS-.175,.05),'stal','drobne',.004); pud((x-.25,YS-.20,0),(x+.25,YS-.19,.014),'guma','drobne',0)
# wozek przy scianie
for xx in(5.05,5.40):
    for yy in(5.12,5.45): rura([(xx,yy,.04),(xx,yy,.86)],.010,'stal'); tocz([(0,-.012),(.028,-.012),(.028,.012),(0,.012)],'guma',T=Matrix.Translation((xx,yy,.028))@Matrix.Rotation(math.pi/2,4,'X'),seg=14)
koszyk(5.04,5.11,5.41,5.46,.62,.16,'bialy'); koszyk(5.04,5.11,5.41,5.46,.24,.12,'bialy')
for i in range(5): butla('klik',['biel','grafit','czerwien','mleko','jasnobl'][i],i*2,(5.11+.06*i,5.22+.1*(i%2),.63),[.24,.28,.26,.22,.25][i],.028,kor=['pl_biel','pl_czern','pl_czerwien','pl_biel','pl_czern'][i])
# ============ ROSLINA ============
px_,py_=8.02,4.98; tocz(zaokr([(0,0),(.13,0),(.18,.36),(.19,.36),(.19,.40),(.165,.40),(.16,.35),(0,.35)],.006),'donica',(px_,py_,0),'drobne',32); tocz([(0,.352),(.16,.352)],'ziemia',(px_,py_,0),'drobne',20)
for i in range(30):
    a=i*2.399+rng.normal()*.2; L=rng.uniform(.75,1.25); st=rng.uniform(.25,.95); d=np.array([math.cos(a),math.sin(a)]); 
    if d[0]>.25: d[0]*=.35
    if d[1]>.3: d[1]*=.45
    p0=np.array([px_+d[0]*.05,py_+d[1]*.05,.35]); H=L*(1.15-.35*st); pts=[]
    for k in range(15): t=k/14; pts.append(p0+np.array([d[0]*st*L*.75*t**1.35,d[1]*st*L*.75*t**1.35,H*1.15*(t-.50*st*t**2.6)]))
    rura(pts,[.006*(1-.8*k/14)+.001 for k in range(15)],'lodyga','roslina',seg=5)
    bm=bmesh.new()
    for k in np.arange(4.5,14.2,.42):
        i0=min(13,int(k)); f=k-i0; p=pts[i0]*(1-f)+pts[min(14,i0+1)]*f; t_=pts[min(14,i0+1)]-pts[i0]; t_/=np.linalg.norm(t_)+1e-9; s_=np.cross(t_,[0,0,1]); s_/=np.linalg.norm(s_)+1e-9; n_=np.cross(s_,t_)
        for s in(-1,1):
            l=.23*math.sin(min(1,(k-3.6)/10.6)*2.75+.25)*rng.uniform(.85,1.1); dr=(s_*s*.80+t_*.62+n_*.12); dr/=np.linalg.norm(dr); w=np.cross(dr,n_); w/=np.linalg.norm(w); w*=.0095; q=[p,p+dr*l*.35+w,p+dr*l*.7+w*.8-np.array([0,0,l*.07]),p+dr*l-np.array([0,0,l*.24]),p+dr*l*.7-w*.8-np.array([0,0,l*.07]),p+dr*l*.35-w]
            v=[bm.verts.new(x) for x in q]; bm.faces.new([v[0],v[1],v[5]]); bm.faces.new([v[1],v[2],v[4],v[5]]); bm.faces.new([v[2],v[3],v[4]])
    zbm('lisc',bm,'lisc','roslina',gl=True)
# ============ KLATKI ============
def klatka(x0,x1,y0,y1,h,pod='krem',otw=False):
    g='druty'; z0=.045; r=.0021; plyta(x0+.01,y0+.01,x1-.01,y1-.01,.008,.04,.02,'czarny','drobne',.006)
    def ln(a,b,rr=r): rura([a,b],rr,'druty',g,seg=5,czapy=False)
    for x,y in((x0,y0),(x1,y0),(x0,y1),(x1,y1)): ln((x,y,.01),(x,y,h),.0032)
    nx=int((x1-x0)/.032); ny=int((y1-y0)/.032)
    for i in range(nx+1):
        x=x0+(x1-x0)*i/nx
        for y in(y0,y1): ln((x,y,.01),(x,y,h))
        ln((x,y0,h),(x,y1,h))
    for i in range(ny+1):
        y=y0+(y1-y0)*i/ny; ln((x1,y,.01),(x1,y,h))
        if not otw or i<ny*.28: ln((x0,y,.01),(x0,y,h))
    for z in np.arange(.01,h+.01,(h-.01)/5):
        ln((x0,y0,z),(x1,y0,z),.0028); ln((x0,y1,z),(x1,y1,z),.0028); ln((x1,y0,z),(x1,y1,z),.0028); ln((x0,y0,z),(x0,y1 if not otw else y0+(y1-y0)*.28,z),.0028)
    for i in range(1,5): x=x0+(x1-x0)*i/5; ln((x,y0,h),(x,y1,h),.0028)
    if otw:                                            # otwarte drzwiczki
        w=(y1-y0)*.62; a=math.radians(28); ya=y0+(y1-y0)*.28
        for i in range(16): t=i/15; p=(x0-w*t*math.cos(a),ya-w*t*math.sin(a)*.3); ln((*p,.06),(*p,h-.08))
        for z in np.linspace(.06,h-.08,5): ln((x0,ya,z),(x0-w*math.cos(a),ya-w*math.sin(a)*.3,z),.0028)
    poducha(x0+.03,y0+.03,x1-.03,y1-.03,.04,.075,pod)
klatka(7.48,8.30,3.02,3.78,.60,'krem',True); klatka(7.40,8.30,.72,1.50,.62,'krem'); klatka(7.34,8.30,-.42,.56,.62,'granat'); 
recznik(7.90,3.38,.602,.36,.30,2,'niebieski',.15,gr=.034); recznik(7.86,1.12,.622,.40,.34,2,'rozowy',.1,gr=.034); recznik(7.80,.05,.622,.44,.36,2,'niebieski',-.08,gr=.036)
# transporter
tx0,tx1,ty0,ty1=7.50,8.28,1.86,2.46
def skorupa(z0,z1,r0,r1,mt,wys=None):
    bm=bmesh.new(); W=[]; n=10
    pr=[(z0,r0),(z0+(z1-z0)*.1,r0-.02),(z1,r1)]
    for z,ins in pr:
        w=[]
        for cx,cy,a0 in((tx1-ins-.09,ty1-ins-.09,0),(tx0+ins+.09,ty1-ins-.09,90),(tx0+ins+.09,ty0+ins+.09,180),(tx1-ins-.09,ty0+ins+.09,270)):
            for k in range(n+1): a=math.radians(a0+90*k/n); w.append(bm.verts.new((cx+.09*math.cos(a),cy+.09*math.sin(a),z)))
        W.append(w)
    s=len(W[0])
    for i in range(len(W)-1):
        for k in range(s): bm.faces.new([W[i][k],W[i][(k+1)%s],W[i+1][(k+1)%s],W[i+1][k]])
    return bm,W
def wytnij(bm):                                       # otwor drzwi z przodu (-x) i kratki z bokow
    d=[f for f in bm.faces if f.calc_center_median().x<tx0+.10 and abs(f.normal.x)>.7 and abs(f.calc_center_median().y-(ty0+ty1)/2)<.24]; bmesh.ops.delete(bm,geom=d,context='FACES')
bm,W=skorupa(.02,.30,.045,.0,'ciemnoszary'); bm.faces.new(W[0][::-1]); bm.normal_update(); wytnij(bm); o=zbm('trd',bm,'ciemnoszary','drobne',kat=40); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.012
bm,W=skorupa(.33,.58,.0,.05,'kremowy'); f=bm.faces.new(W[-1]); bm.normal_update(); bmesh.ops.bevel(bm,geom=[e for e in f.edges],offset=.035,segments=4,affect='EDGES'); bm.normal_update(); wytnij(bm); o=zbm('trg',bm,'kremowy','drobne',kat=50); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.012
for z,mt in((.305,'ciemnoszary'),(.325,'kremowy')): rura([(tx0+.09-.09,ty0+.09,z)]+[(tx0+.09-.10*math.cos(a),ty0+.09-.10*math.sin(a),z) for a in np.linspace(0,1.57,6)]+[(tx1-.09+.10*math.sin(a),ty0+.09-.10*math.cos(a),z) for a in np.linspace(0,1.57,6)]+[(tx1-.09+.10*math.cos(a),ty1-.09+.10*math.sin(a),z) for a in np.linspace(0,1.57,6)]+[(tx0+.09-.10*math.sin(a),ty1-.09+.10*math.cos(a),z) for a in np.linspace(0,1.57,6)],0,mt,plask=(.010,.012),up=(0,0,1))
rura([(tx0+.012,(ty0+ty1)/2+q[0],q[1]) for q in((-.24,.05),(-.245,.30),(-.21,.50),(-.16,.55),(.16,.55),(.21,.50),(.245,.30),(.24,.05))],.013,'kremowy',seg=8)
for i in range(9):
    for y,s in((ty0+.012,-1),): pud((tx0+.20+i*.042,y-.006,.40),(tx0+.218+i*.042,y+.012,.50),'czarny','drobne',.003,1,T=None)
pud((7.78,2.05,.575),(8.02,2.27,.60),'kremowy','drobne',.012,3); pud((7.80,2.13,.60),(8.0,2.19,.618),'ciemnoszary','drobne',.008,2); poducha(tx0+.05,ty0+.07,tx1-.08,ty1-.07,.035,.09,'szary')
# ============ LADA PO PRAWEJ ============
lx0,lx1,ly0,ly1,lz=4.34,5.10,-1.9,.12,.93
pud((lx0-.03,ly0-.03,lz-.045),(lx1+.03,ly1+.03,lz),'dab_c','meble',.006); pud((lx0+.02,ly0+.03,lz-.24),(lx1-.02,ly1-.02,lz-.045),'dab_c','meble',.003); pud((lx0+.03,ly0+.03,.25),(lx1-.03,ly1-.03,.285),'dab_c','meble',.004)
for x in(lx0+.035,lx1-.035):
    for y in(ly0+.035,ly1-.035): pud((x-.035,y-.035,0),(x+.035,y+.035,lz-.045),'dab_c','meble',.005,obr=1)
for i,(t,k,e) in enumerate((('bank','biel',15),('bank','zielen',12),('bank','biel',11),('bank','jasnobl',6),('bank','mleko',8),('bank','zolty',10))): butla(t,k,e,(4.52+.02*(i%2),-.14-i*.17,.285),.29,.068,kor='pl_czern',rot=.3); butla('pompka','biel',i,(4.75,-.1-i*.18,.285),.25,.045)
butla('pompka','roz',3,(4.92,-.05,lz),.2,.04); szczotka((4.50,-.03,lz),1.3,.2); recznik(4.80,-.28,lz,.22,.28,3,'krem',.1)
# komputer, klawiatura, terminal, kubek, stolek
pud((4.80,-1.22,lz+.10),(4.828,-.68,lz+.43),'czarny','drobne',.006,3); pud((4.828,-1.12,lz+.16),(4.85,-.78,lz+.36),'czarny','drobne',.01,3)
bm=bmesh.new(); u=bm.loops.layers.uv.new('UV'); f=bm.faces.new([bm.verts.new((4.7988,y,z)) for y,z in((-.692,lz+.115),(-1.208,lz+.115),(-1.208,lz+.418),(-.692,lz+.418))])
for l,q in zip(f.loops,((0,0),(1,0),(1,1),(0,1))): l[u].uv=q
zbm('ek',bm,'ekran','dyn_ekran'); rura([(4.84,-.95,lz+.25),(4.86,-.95,lz+.12),(4.85,-.95,lz+.01)],0,'szary','drobne',plask=(.012,.03),up=(0,1,0)); tocz(zaokr([(0,0),(.10,0),(.10,.008),(0,.012)],.004),'szary',(4.84,-.95,lz),sk=(.8,1.1))
pud((4.50,-1.17,lz),(4.64,-.73,lz+.014),'czarny','drobne',.005,2)
for i in range(5):
    for j in range(15): pud((4.512+i*.0245,-1.16+j*.028,lz+.014),(4.532+i*.0245,-1.136+j*.028,lz+.020),'szary','drobne',.002,1)
tocz(zaokr([(0,0),(.030,0),(.028,.02),(0,.032)],.01),'czarny',(4.57,-.62,lz),sk=(1.6,1)); tocz(zaokr([(0,0),(.036,0),(.038,.09),(.034,.09),(.032,.012),(0,.012)],.003),'pl_turkus',(4.62,-1.34,lz)); rura([(4.62,-1.378,lz+.07),(4.62,-1.40,lz+.065),(4.62,-1.405,lz+.045),(4.62,-1.378,lz+.022)],.005,'pl_turkus')
T=Matrix.Translation((4.93,-1.45,lz+.03))@Matrix.Rotation(.45,4,'Y'); pud((-.08,-.04,-.012),(.08,.04,.018),'czarny','drobne',.008,3,T=T); pud((-.07,-.032,.018),(0,.032,.0195),'pl_blekit','drobne',0,T=T)
pud((4.72,-1.80,lz),(4.98,-1.60,lz+.004),'papier','drobne',0); rura([(4.8,-1.72,lz+.008),(4.93,-1.66,lz+.008)],.004,'pl_blekit')
tocz(zaokr([(0,.62),(.18,.62),(.19,.66),(.17,.70),(0,.71)],.02,4),'czarny',(3.86,-.95,0),'meble',30); tocz([(.022,.10),(.022,.62)],'chrom',(3.86,-.95,0),'meble')
for a in range(5): q=a*1.2566+.3; rura([(3.86,-.95,.12),(3.86+.15*math.cos(q),-.95+.15*math.sin(q),.10),(3.86+.27*math.cos(q),-.95+.27*math.sin(q),.065)],[.018,.014,.012],'chrom','meble',seg=8); tocz([(0,-.012),(.026,-.012),(.026,.012),(0,.012)],'guma',g='meble',T=Matrix.Translation((3.86+.27*math.cos(q),-.95+.27*math.sin(q),.027))@Matrix.Rotation(math.pi/2,4,'X'),seg=14)
# ============ KRATKI ============
for x,y in((.74,3.0),(3.42,.30)):
    pud((x-.09,y-.09,.0),(x+.09,y+.09,.004),'stal_c','stol',.001); tocz([(.072,.0045),(.072,.006),(.066,.006),(.066,.0045)],'stal','%s'%0 and (x,y,0),'stol',28); tocz([(0,.0046),(.064,.0046)],'czarny',(x,y,0),'stol',28)
    for r_ in(.016,.032,.048): rura([(x+math.cos(a)*r_,y+math.sin(a)*r_,.006) for a in np.linspace(0,6.283,25)[:-1]],0,'stal','stol',zam=True,plask=(.0015,.004),up=(0,0,1))
    for a in range(6): c,s=math.cos(a*1.047),math.sin(a*1.047); rura([(x+c*.01,y+s*.01,.006),(x+c*.068,y+s*.068,.006)],0,'stal','stol',plask=(.0015,.003),up=(0,0,1))
# ============ ULICA ============
for n,k in dict(ceglany=(.62,.40,.33),kremowa=(.95,.88,.78),szarawa=(.72,.72,.70)).items(): m('u_'+n,'cegla' if n!='kremowa' else 'cegla_b',k,r=.9,s=.45,arm=False)
m('u_chodnik','chodnik',(1.25,1.2,1.1),r=.9,s=.5,arm=False); m('u_jezdnia','asfalt',(1.5,1.5,1.5),r=.9,s=.4,arm=False); m('u_markiza',None,(.10,.33,.30),r=.8); m('u_markiza2',None,(.55,.14,.10),r=.8); m('u_szyba',None,(.10,.12,.12),r=.05); m('u_rama',None,(.78,.75,.68),r=.6); m('u_ciemna',None,(.09,.10,.10),r=.6); m('u_linia',None,(.75,.62,.25),r=.8); m('u_gzyms',None,(.70,.64,.55),r=.8)
g='ulica'
plasz((8.75,-30,-.02),(12.2,-30,-.02),(12.2,34,-.02),(8.75,34,-.02),'u_chodnik',g); pud((12.2,-30,-.2),(12.4,34,-.02),'u_gzyms',g,.01); plasz((12.4,-30,-.15),(20,-30,-.15),(20,34,-.15),(12.4,34,-.15),'u_jezdnia',g); pud((20,-30,-.2),(20.2,34,-.02),'u_gzyms',g,.01); plasz((20.2,-30,-.02),(24,-30,-.02),(24,34,-.02),(20.2,34,-.02),'u_chodnik',g)
for y in np.arange(-28,32,2.4): pud((16.1,y,-.152),(16.22,y+1.3,-.147),'u_linia',g,0)
y=-24.0; FX=23.6
for i,(w,h,ma,mk) in enumerate(((8,7.5,'ceglany','u_markiza2'),(7,8.6,'szarawa','u_markiza'),(8.5,7.2,'kremowa',None),(7.5,8.2,'ceglany','u_markiza'),(8,7.6,'kremowa','u_markiza2'),(7.5,8.8,'szarawa',None),(8,7.4,'ceglany','u_markiza'))):
    pud((FX,y,-.02),(FX+4,y+w-.02,h),'u_'+ma,g,.02,1); pud((FX-.25,y,h-.35),(FX+.1,y+w,h),'u_gzyms',g,.05,2); pud((FX-.12,y,3.35),(FX,y+w,3.65),'u_gzyms',g,.03,1)
    n=3 if w<8 else 4; ww=(w-.8)/n
    for k in range(n):
        a=y+.4+k*ww; dr=(k==1); pud((FX-.04,a+.08,.5 if not dr else 0),(FX+.02,a+ww-.08,3.0),'u_szyba',g,0); 
        for q in(a+.06,a+ww-.12,a+ww*.5): pud((FX-.09,q,.45 if not dr else 0),(FX-.02,q+.07,3.05),'u_rama' if i%2 else 'u_ciemna',g,0)
        for zz in(.45,2.35,3.0): pud((FX-.09,a+.06,zz),(FX-.02,a+ww-.06,zz+.07),'u_rama' if i%2 else 'u_ciemna',g,0)
        pud((FX-.05,a+.35,4.3),(FX+.02,a+ww-.35,6.3),'u_szyba',g,0)
        for q in(a+.30,a+ww-.38,a+ww*.5-.03): pud((FX-.09,q,4.25),(FX-.02,q+.07,6.35),'u_rama',g,0)
        for zz in(4.22,5.25,6.32): pud((FX-.12,a+.28,zz),(FX-.02,a+ww-.28,zz+.08),'u_rama',g,0)
    if mk:
        bm=bmesh.new(); v=[bm.verts.new(p) for p in((FX,y+.3,3.35),(FX,y+w-.3,3.35),(FX-1.3,y+w-.3,2.65),(FX-1.3,y+.3,2.65),(FX-1.3,y+w-.3,2.42),(FX-1.3,y+.3,2.42))]; bm.faces.new(v[:4]); bm.faces.new([v[3],v[2],v[4],v[5]]); zbm('mk',bm,mk,g)
    y+=w
for ty,s_ in((9.5,1.),(1.6,.9),(-6.5,1.),(17,1.1)):
    rura([(21.2,ty,-.05),(21.15,ty+.05,1.6),(21.25,ty,3.2)],[.13,.10,.08],'drewno_u',g,seg=8); bm=bmesh.new()
    for _ in range(2600):
        d=rng.normal(size=3); d/=np.linalg.norm(d); c=np.array([21.2,ty,4.6])+d*np.array([1.5,1.7,1.5])*s_*rng.uniform(.4,1)**.5*(1+.2*math.sin(d[0]*7+d[1]*5)); u=rng.normal(size=3); u/=np.linalg.norm(u); t=np.cross(u,rng.normal(size=3)); t/=np.linalg.norm(t); r_=.11; bm.faces.new([bm.verts.new(c+u*r_),bm.verts.new(c+t*r_*.6),bm.verts.new(c-u*r_),bm.verts.new(c-t*r_*.6)])
    zbm('kor',bm,'lisc',g)
rura([(11.7,3.2,0),(11.7,3.2,.85)]+[(11.7,3.2+.18-.18*math.cos(a),.85+.18*math.sin(a)) for a in np.linspace(0,math.pi,9)[1:]]+[(11.7,3.56,0)],.028,'stal',g)
# ============ SCALANIE ============
bpy.ops.object.select_all(action='DESELECT'); print('OBIEKTY',{k:len(v) for k,v in GR.items()})
for g,l in GR.items():
    for o in l:
        for md in list(o.modifiers):
            bpy.context.view_layer.objects.active=o; bpy.ops.object.modifier_apply(modifier=md.name)
    bpy.ops.object.select_all(action='DESELECT')
    for o in l: o.select_set(True)
    bpy.context.view_layer.objects.active=l[0]; bpy.ops.object.join(); o=l[0]; o.name=g; o.data.name=g; GR[g]=o; print(g,len(o.data.polygons),[s.name for s in o.material_slots][:40])
GR['ulica'].visible_shadow=False
# ============ SWIATLO ============
sc_=bpy.context.scene; w=bpy.data.worlds.new('w'); sc_.world=w; w.use_nodes=True; nt=w.node_tree; L=nt.links.new; bg=nt.nodes['Background']; bg.inputs[1].default_value=9
e=nt.nodes.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load('D:/gra/groomer/assets_src/urban_street_01.hdr'); mp=nt.nodes.new('ShaderNodeMapping'); tc=nt.nodes.new('ShaderNodeTexCoord'); L(tc.outputs[0],mp.inputs[0]); mp.inputs['Rotation'].default_value=(0,0,math.radians(float(__import__('os').environ.get('ROT','0')))); L(mp.outputs[0],e.inputs[0]); L(e.outputs[0],bg.inputs[0])
s=bpy.data.lights.new('slonce','SUN'); s.energy=42; s.color=(1,.86,.68); s.angle=math.radians(1.1); so=bpy.data.objects.new('slonce',s); so.rotation_euler=Vector((-.80,.42,-.46)).to_track_quat('-Z','Y').to_euler(); sc_.collection.objects.link(so)
p=bpy.data.lights.new('portal','AREA'); p.shape='RECTANGLE'; p.size=7.5; p.size_y=2.4; p.cycles.is_portal=True; po=bpy.data.objects.new('portal',p); po.location=(XO+.2,1.4,1.74); po.rotation_euler=(math.pi/2,0,math.pi/2); sc_.collection.objects.link(po)
# korona drzewa za oknem: cetkowane cienie
bm=bmesh.new()
sd=Vector((-.80,.42,-.46)).normalized()
for _ in range(2600):
    c=Vector((5.2+rng.normal()*1.0,2.2+rng.normal()*1.5,0))-sd*(9.5+rng.normal()*.5)+Vector((0,rng.normal()*.8,rng.normal()*.7)); q=[c+Vector(rng.normal(size=3)*.10) for _ in range(4)]; bm.faces.new([bm.verts.new(v) for v in q])
me=bpy.data.meshes.new('drzewo'); bm.to_mesh(me); me.materials.append(bmat('lisc')); dz=bpy.data.objects.new('drzewo',me); sc_.collection.objects.link(dz); dz.visible_camera=False; dz.visible_glossy=False
c=bpy.data.cameras.new('k'); c.sensor_fit='HORIZONTAL'; c.sensor_width=36; c.lens=36*F/1344; c.clip_start=.02; ko=bpy.data.objects.new('k',c); sc_.collection.objects.link(ko); ko.location=(0,0,HC); ko.rotation_euler=Vector(fw).to_track_quat('-Z','Y').to_euler(); sc_.camera=ko
sc_.render.engine='CYCLES'; pr=bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type='OPTIX'; pr.get_devices(); [setattr(d,'use',d.type!='CPU') for d in pr.devices]; sc_.cycles.device='GPU'; sc_.cycles.use_denoising=True; sc_.cycles.denoiser='OPENIMAGEDENOISE'; sc_.view_settings.view_transform='AgX'; sc_.view_settings.exposure=-.35
json.dump(M,open(B+'materialy.json','w')); bpy.ops.wm.save_as_mainfile(filepath=B+'salon.blend')
if 'podglad' in sys.argv:
    sc_.cycles.samples=96; sc_.render.resolution_x=1344; sc_.render.resolution_y=756; sc_.render.filepath=B+'pod_salon.png'; bpy.ops.render.render(write_still=True)
