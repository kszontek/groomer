# Cycles: te same pasma co w grze (dane/zwierz) jako natywne Hair Curves, w pozie i ujeciach zrzuconych przez gre (pod/poza_<gat>.txt).  blender -b -P cyk.py -- <gat> [ujecia 0123] [probki]
import bpy,sys,math,json,os,numpy as np
from mathutils import Vector
A=sys.argv[sys.argv.index('--')+1:]; ID=A[0]; UJ=A[1] if len(A)>1 else '0123'; PR=int(A[2]) if len(A)>2 else 48; K=os.path.dirname(os.path.abspath(__file__)).replace(chr(92),'/')+'/../'
J=json.load(open(K+'dane/zwierz/pies_%s.json'%ID)); BI=open(K+'dane/zwierz/pies_%s.bin'%ID,'rb').read(); g=lambda a:np.frombuffer(BI,a[2],a[1],a[0])
kam={};B=[]
for l in open(K+'pod/poza_%s.txt'%ID):
    q=l.split()
    if q[0]=='B': B.append(list(map(float,q[1:])))
    elif q[0]=='T': T=np.array(list(map(float,q[1:]))).reshape(4,3)
    else: kam[q[0]]=np.array(list(map(float,q[1:]))).reshape(4,3)
B=np.array(B).reshape(-1,3,4); G=lambda p:np.stack([p[...,0],p[...,2],-p[...,1]],-1); Z=lambda p:np.stack([p[...,0],-p[...,2],p[...,1]],-1)   # blender<->godot
def skin(p,bi,bw,v=None):                                # p w ukladzie godot; v: wektory wzgledem p
    bi=bi.reshape(-1,4).astype(int); bw=bw.reshape(-1,4)/255.; bw/=bw.sum(1,keepdims=True); M=(B[bi]*bw[...,None,None]).sum(1); q=np.einsum('nij,nj->ni',M[:,:,:3],p)+M[:,:,3]; q=q@T[:3]+T[3]
    return q if v is None else (q,np.einsum('nij,nkj->nki',M[:,:,:3],v)@T[:3])
sc=bpy.context.scene; [bpy.data.objects.remove(o) for o in list(bpy.data.objects)]
def mat(n,k,r,sss=0,coat=0,at=None):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*k,1); b.inputs['Roughness'].default_value=r; b.inputs['Coat Weight'].default_value=coat; b.inputs['Subsurface Weight'].default_value=sss; b.inputs['Subsurface Scale'].default_value=.01
    if at: a=m.node_tree.nodes.new('ShaderNodeAttribute'); a.attribute_name=at; m.node_tree.links.new(a.outputs['Color'],b.inputs['Base Color'])
    return m
KM=dict(oko=((.02,.009,.004),.08,0,1),nos_k=((.012,.010,.010),.38,0,.2),powieka=((.02,.013,.01),.4),jezyk=((.55,.17,.18),.35,.4,.2),zab=((.8,.74,.62),.25),pazur=((.05,.04,.035),.4),wasy=((.8,.78,.75),.5))
for d in J['siatki']:
    if d['m'] in('strefa','obroza'): continue
    P=Z(skin(G(g(d['p']).reshape(-1,3).astype(float)),g(d['bi']),g(d['bw']).astype(float))); F=g(d['i']).reshape(-1,3); me=bpy.data.meshes.new(d['n']); me.from_pydata(P.tolist(),[],F.tolist()); me.shade_smooth()
    if 'k' in d and d['m'] not in KM: k=np.ones((len(P),4),np.float32); k[:,:3]=(g(d['k']).reshape(-1,3)/255.)**2.2*(.75 if d['m']=='skora' else 1); me.color_attributes.new('kol','FLOAT_COLOR','POINT').data.foreach_set('color',k.ravel()); me.materials.append(mat(d['n'],(1,1,1),.7,at='kol'))
    else: me.materials.append(mat(d['n'],*KM.get(d['m'],((.3,.2,.12),.6))))
    sc.collection.objects.link(bpy.data.objects.new(d['n'],me))
W=J['wlosy']; n=W['n']; sg=W['seg']; pk=g(W['pk']).reshape(n,sg); X=np.stack([pk&1023,(pk>>10)&1023,(pk>>20)&1023],-1)/511.5-1; X=X*g(W['ls'])[:,None,None]; X=np.concatenate([np.zeros((n,1,3)),X],1); R,V=skin(G(g(W['p']).reshape(-1,3).astype(float)),g(W['bi']),g(W['bw']).astype(float),X); C=Z(R[:,None]+V); C[...,2]=np.maximum(C[...,2],.001)
kol=(g(W['k']).reshape(-1,3)/255.)**2.2; sz_=kol@np.array([.3,.5,.2]); kol=np.clip(sz_[:,None]+(kol-sz_[:,None])*1.25,.01,1)**1.25*.92; ok=g(W['L'])>.0006; C=C[ok]; kol=kol[ok]; n=len(C); print('PASMA',n)
hc=bpy.data.hair_curves.new('Futro'); hc.add_curves([sg+1]*n); hc.set_types(type='CATMULL_ROM'); hc.attributes['position'].data.foreach_set('vector',C.astype(np.float32).ravel()); gr=J['parametry']['futro'].get('gr',.0005)
r=hc.attributes.get('radius') or hc.attributes.new('radius','FLOAT','POINT'); r.data.foreach_set('value',np.tile(gr*.42*(1-.75*np.linspace(0,1,sg+1)**1.5),n).astype(np.float32)); a=hc.attributes.new('kol','FLOAT_COLOR','CURVE'); a.data.foreach_set('color',np.concatenate([kol,np.ones((n,1))],1).astype(np.float32).ravel())
m=bpy.data.materials.new('Wlos'); m.use_nodes=True; N,L=m.node_tree.nodes,m.node_tree.links; N.clear(); o=N.new('ShaderNodeOutputMaterial'); h=N.new('ShaderNodeBsdfHairPrincipled'); h.model='CHIANG'; h.parametrization='COLOR'; h.inputs['Roughness'].default_value=.38; h.inputs['Radial Roughness'].default_value=.55; h.inputs['Random Roughness'].default_value=.2; at=N.new('ShaderNodeAttribute'); at.attribute_name='kol'; L.new(at.outputs['Color'],h.inputs['Color']); L.new(h.outputs[0],o.inputs['Surface']); hc.materials.append(m); ho=bpy.data.objects.new('Futro',hc); sc.collection.objects.link(ho)
me=bpy.data.meshes.new('pod'); me.from_pydata([(-15,-15,0),(15,-15,0),(15,15,0),(-15,15,0)],[],[(0,1,2,3)]); me.materials.append(mat('pod',(.030,.030,.032),.9)); sc.collection.objects.link(bpy.data.objects.new('pod',me))
w=bpy.data.worlds.new('w'); w.use_nodes=True; bg=w.node_tree.nodes['Background']; bg.inputs[0].default_value=(.40,.40,.42,1); bg.inputs[1].default_value=.75; lp=w.node_tree.nodes.new('ShaderNodeLightPath'); b2=w.node_tree.nodes.new('ShaderNodeBackground'); b2.inputs[0].default_value=(.028,.028,.029,1); mx_=w.node_tree.nodes.new('ShaderNodeMixShader'); lk=w.node_tree.links; lk.new(lp.outputs['Is Camera Ray'],mx_.inputs[0]); lk.new(bg.outputs[0],mx_.inputs[1]); lk.new(b2.outputs[0],mx_.inputs[2]); lk.new(mx_.outputs[0],w.node_tree.nodes['World Output'].inputs[0]); sc.world=w
def patrz(o,c): o.rotation_euler=(Vector(c)-o.location).to_track_quat('-Z','Y').to_euler()
LI=[]
for nz,en,rz,kl in(('glowne',95,1.1,(1,.94,.86)),('kontra',75,1.0,(1,.98,.95))): l=bpy.data.lights.new(nz,'AREA'); l.energy=en; l.size=rz; l.color=kl; o=bpy.data.objects.new(nz,l); sc.collection.objects.link(o); LI.append(o)
c=bpy.data.cameras.new('k'); c.sensor_fit='VERTICAL'; c.angle=math.radians(16); co=bpy.data.objects.new('k',c); sc.collection.objects.link(co); sc.camera=co
sc.render.engine='CYCLES'; cy=sc.cycles; cy.samples=PR; cy.use_denoising=True; cy.max_bounces=12; cy.transmission_bounces=12; cy.glossy_bounces=6; cy.sample_clamp_indirect=4; sc.cycles_curves.shape='RIBBONS'; sc.cycles_curves.subdivisions=2; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.35
try:
    pr=bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type='OPTIX'; pr.get_devices()
    for d in pr.devices: d.use=d.type=='OPTIX'
    cy.device='GPU'
except Exception as e: print('CPU',e)
sc.render.resolution_x,sc.render.resolution_y=750,900
for i in UJ:
    p,ce,l1,l2=[Z(v) for v in kam[i]]; co.location=p; patrz(co,ce)
    for o,q in zip(LI,(l1,l2)): o.location=ce+(q-ce)*1.15; patrz(o,ce)
    sc.render.filepath=K+'pod/c_%s_%s.png'%(ID,i); bpy.ops.render.render(write_still=True); print('RENDER',i)
