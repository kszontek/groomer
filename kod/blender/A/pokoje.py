# blender -b --factory-startup -P pokoje.py -- magazynek|lazienka|poczekalnia [podglad] -> pok_<id>.blend (siatka p_<id> z UV LM, sondy pokoju, reszta sceny do wypieku)
import sys,bpy,os
ID=sys.argv[sys.argv.index('--')+1]; A_='D:/gra/groomer_prace/A/blender/'
_s=open(A_+'salon_a.py',encoding='utf8').read(); _s=_s[:_s.index('# ============ BRYLA')].replace('for o in list(bpy.data.objects): bpy.data.objects.remove(o)','')
_s=_s.replace("            if d['tex']=='obrazy'","            if d['tex'] in NOWE: p=A_+'tex/%s_%s.png'%(d['tex'],s)\n            if d['tex']=='obrazy'"); NOWE=('deski','lupek','szach','mozaika','kafel','beton','terakota','cegla_w'); exec(_s)
bpy.ops.wm.open_mainfile(filepath=A_+'salon_ciety.blend'); GR.clear(); CUR=None; G='p_'+ID
P=lambda *a,**k:pud(*a,**{'g':G,**k})
def rur(pts,r,mt,**k): return rura(pts,r,mt,g=G,**k)
def toc(pr,mt,loc=(0,0,0),**k): return tocz(pr,mt,loc,g=G,**k)
def pla(a,b,c,d,mt,ku):
    a,b,c,d=[np.array(q,float) for q in(a,b,c,d)]
    if np.cross(b-a,d-a)@(np.array(ku)-a)<0: b,d=d,b
    bm=bmesh.new(); bm.faces.new([bm.verts.new(q) for q in(a,b,c,d)]); return zbm('pl',bm,mt,G)
m('scia_tynk','tynk',r=1,s=1/1.6); m('scia_cegla','cegla_w',(1,1,1),r=.72,s=1/1.7,arm=False,nor=.8); m('podl_beton','beton',(1.25,1.23,1.18),r=.62,s=1/2.6,nor=.6); m('podl_deski','deski',(.90,.95,1.02),r=1.,s=1/2.0); m('podl_lupek','lupek',(1.0,1.02,1.05),r=1.,s=1/1.8); m('kafel','kafel',(.93,.94,.93),r=.55,s=1/1.25); m('mozaika','mozaika',(.9,.9,.88),r=.8,s=1/1.1)
m('turkus_k','kafel',(.10,.30,.31),r=.5,s=1/1.25); m('lampa_c',None,(1,.86,.68),r=.5,emis=110); m('miedz',None,(.72,.36,.20),r=.30,me=1); m('ocynk',None,(.60,.62,.64),r=.36,me=.9); m('zawor',None,(.45,.05,.03),r=.4); m('czern_mat',None,(.040,.040,.042),r=.48); m('dab_l','oak',(.92,.95,.98),r=.55,s=1.1,arm=False); m('mleczne',None,(.85,.88,.90),r=.4); m('neon',None,(1,.45,.25),r=.5,emis=6); m('korek',None,(.45,.29,.17),r=.95)
m('mosiadz',None,(.62,.43,.18),r=.28,me=1); m('zielen_f',None,(.085,.135,.115),r=.42); m('niebieski_z',None,(.04,.13,.35),r=.4)
for q,k in(('lampa_c',(1,.80,.58)),('neon',(1,.36,.20))):
    b=bmat(q).node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=(*k,1); b.inputs['Emission Strength'].default_value=M[q]['emis']
KOL=[]
def kol(a,b): KOL.append([a,b])
def sciana_(a,b,n,h,mt,otw=(),grub=.16,zew=False):
    """sciana wewnetrzna a->b (x,y), normalna n do srodka; otw: [(t0,t1,z0,z1)] odcinki wzdluz; osciez na glebokosc grub"""
    a,b=np.array(a,float),np.array(b,float); L=np.linalg.norm(b-a); o=(b-a)/L; n3=(*n,0); mid=a+o*L/2+np.array(n); ku=(*mid,1.5); pt=lambda t,z,d=0:(*(a+o*t-np.array(n)*d),z)
    T=sorted({0,L,*[q for w in otw for q in w[:2]]}); Z=sorted({0,h,*[q for w in otw for q in w[2:]]})
    for t0,t1 in zip(T,T[1:]):
        for z0,z1 in zip(Z,Z[1:]):
            if any(w[0]<=(t0+t1)/2<=w[1] and w[2]<=(z0+z1)/2<=w[3] for w in otw): continue
            pla(pt(t0,z0),pt(t1,z0),pt(t1,z1),pt(t0,z1),mt,ku)
def listwa_p(a,b,n,z0,z1,g_,mt,otw=()):
    a,b=np.array(a,float),np.array(b,float); L=np.linalg.norm(b-a); o=(b-a)/L; t=0
    for x,y in [*sorted(otw),(L,L)]:
        if x-t>.02: p,q=a+o*t,a+o*x+np.array(n)*g_; P((*np.minimum(p,q),z0),(*np.maximum(p,q),z1),mt,f=.004)
        t=y
def oprawa(x,y,h,dx,dy):
    P((x-dx/2,y-dy/2,h-.052),(x+dx/2,y+dy/2,h-.048),'lampa',f=0); P((x-dx/2-.012,y-dy/2-.012,h-.050),(x+dx/2+.012,y+dy/2+.012,h),'bialy',f=.003); 
def okno_male(xw,y0,y1,z0,z1,gl=.22):
    """okno w scianie x=xw (pokoj po +x), szyba mleczna"""
    for a,b in(((xw-gl,y0-.0,z0-.02),(xw+.03,y1+.0,z0)),): P(a,b,'bialy',f=.004)
    pla((xw,y0,z1),(xw-gl,y0,z1),(xw-gl,y1,z1),(xw,y1,z1),'scia_tynk',(xw,(y0+y1)/2,z0)); 
    for y,s in((y0,1),(y1,-1)): pla((xw,y,z0),(xw-gl,y,z0),(xw-gl,y,z1),(xw,y,z1),'scia_tynk',(xw-.1,(y0+y1)/2,(z0+z1)/2))
    X=xw-gl+.05
    for y in(y0,y1-.045,(y0+y1)/2-.0225): P((X-.03,y,z0),(X+.03,y+.045,z1),'bialy',f=.004)
    for z in(z0,z1-.045): P((X-.03,y0,z),(X+.03,y1,z+.045),'bialy',f=.004)
    rur([(X+.03,(y0+y1)/2+.05,z0+.10),(X+.05,(y0+y1)/2+.05,z0+.10),(X+.05,(y0+y1)/2+.05,z0+.20)],.006,'chrom',seg=8)
    pla((X,y0,z0),(X,y1,z0),(X,y1,z1),(X,y0,z1),'mleczne',(xw+1,(y0+y1)/2,z0)); return X
def rama_otw(os,w,a,b,h,sz,g1,g2,mt,gr=.02):
    """oscieznica przejscia: os=0 mur prostopadly do X; w0..w1 = zakres muru; opaska szer sz po obu stronach"""
    w0,w1=w; 
    def pu(p0,p1,q0,q1,z0,z1,f=.004): P(((p0,q0,z0) if os==0 else (q0,p0,z0)),((p1,q1,z1) if os==0 else (q1,p1,z1)),mt,f=f)
    pu(w0,w1,a-.001,a+gr,0,h); pu(w0,w1,b-gr,b+.001,0,h); pu(w0,w1,a+gr,b-gr,h-gr,h+.001)
    for p0,p1 in((w0-g1,w0),(w1,w1+g2)):
        if p1-p0<1e-3: continue
        pu(p0,p1,a-sz,a+.004,0,h+sz); pu(p0,p1,b-.004,b+sz,0,h+sz); pu(p0,p1,a+.004,b-.004,h-.004,h+sz)
exec(open(A_+'pokoj_%s.py'%ID,encoding='utf8').read())
# ---- scalenie, UV lightmapy, sondy
for g_,l in GR.items():
    if not l: continue
    bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in l]; bpy.context.view_layer.objects.active=l[0]; bpy.ops.object.join(); o=l[0]; o.name=o.data.name=g_; print(g_,len(o.data.polygons))
o=bpy.data.objects[G]; me=o.data; me.uv_layers.new(name='LM'); me.uv_layers.active=me.uv_layers['LM']; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(50),island_margin=.0016,area_weight=0,correct_aspect=True,scale_to_bounds=False); bpy.ops.object.mode_set(mode='OBJECT')
x0,y0,x1,y1=R; SX=[-2.15+.5*i for i in range(-9,33)]; SY=[-2.55+.5*i for i in range(-9,17)]; SX=[x for x in SX if x0+.03<x<x1-.03]; SY=[y for y in SY if y0+.03<y<y1-.03]; SZ=[.06,.45,.85,1.25,1.7,2.3,2.72]
bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=2,radius=.008); V=np.array([v.co for v in bm.verts]); F_=[[v.index for v in f.verts] for f in bm.faces]; Q=np.array([(x,y,z) for z in SZ for y in SY for x in SX]); vv=(Q[:,None]+V[None]).reshape(-1,3); ff=(np.array(F_)[None]+(np.arange(len(Q))*len(V))[:,None,None]).reshape(-1,3)
if 'sondy' in bpy.data.objects: bpy.data.objects.remove(bpy.data.objects['sondy'])
me=bpy.data.meshes.new('sondy'); me.from_pydata(vv.tolist(),[],ff.tolist()); [setattr(p,'use_smooth',True) for p in me.polygons]; me.color_attributes.new('SW','FLOAT_COLOR','POINT'); mt=bpy.data.materials.new('son'); mt.use_nodes=True; me.materials.append(mt); s=bpy.data.objects.new('sondy',me); bpy.context.scene.collection.objects.link(s)
for q in('visible_camera','visible_diffuse','visible_glossy','visible_transmission','visible_volume_scatter','visible_shadow'): setattr(s,q,False)
for n in list(bpy.data.objects):
    if n.name=='lata_'+ID or ID=='magazynek' and n.name=='dyn_mag': bpy.data.objects.remove(n)
json.dump(dict(id=ID,r=R,h=H,sx=SX,sy=SY,sz=SZ,kol=KOL),open(A_+'pok_%s.json'%ID,'w')); json.dump({k:{q:M[k].get(q) for q in('tex','k','r','m','arm','nor','p','emis','s','uv')} for k in M},open(A_+'materialy_p.json','w'))
if 'mleczne' in bpy.data.materials:   # szyba mleczna przepuszcza swiatlo rozproszone
    nt=bpy.data.materials['mleczne'].node_tree; q=nt.nodes.new('ShaderNodeBsdfTranslucent'); q.inputs[0].default_value=(.8,.82,.84,1); nt.links.new(q.outputs[0],[n for n in nt.nodes if n.type=='OUTPUT_MATERIAL'][0].inputs[0])
if not bpy.context.scene.camera: c=bpy.data.objects.new('kam',bpy.data.cameras.new('kam')); bpy.context.scene.collection.objects.link(c); bpy.context.scene.camera=c
bpy.ops.wm.save_as_mainfile(filepath=A_+'pok_%s.blend'%ID)
if 'podglad' in sys.argv:
    pr=bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type='OPTIX'; pr.get_devices(); [setattr(d,'use',d.type!='CPU') for d in pr.devices]; sc=bpy.context.scene; sc.cycles.device='GPU'; sc.cycles.use_denoising=True; sc.cycles.samples=64; sc.render.resolution_x=1280; sc.render.resolution_y=720; c=sc.camera
    for i,(p,k,po) in enumerate(KAM): c.location=p; c.rotation_euler=(math.radians(90+po),0,math.radians(k-90)); c.data.lens=20; sc.render.filepath=A_+'../pod/pk%d.png'%i; bpy.ops.render.render(write_still=True)
