# blender -b salon.blend -P wypiek_a.py -- uv            -> salon_lm.blend (UV lightmap, kulki sond)
# blender -b salon_lm.blend -P wypiek_a.py -- S|B|L <grupa|sondy>...   S=niebo, B=odbite slonce (bez bezposredniego), L=lampy
import bpy,bmesh,sys,math,json,numpy as np,time,os
A_='D:/gra/groomer_prace/A/blender/'; os.makedirs(A_+'lm',exist_ok=True); A=sys.argv[sys.argv.index('--')+1:]; sc=bpy.context.scene; O=bpy.data.objects
pr=bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type='OPTIX'; pr.get_devices(); [setattr(d,'use',d.type!='CPU') for d in pr.devices]; sc.cycles.device='GPU'
LM=dict(podloga=1024,sciany=2048,meble=2048,stol=1024)
# siatka sond (Blender): x -2.15..13.85, y -2.55..5.45 , z .08..3.08
SX,SY,SZ=np.arange(33)*.5-2.15,np.arange(17)*.5-2.55,np.array([.06,.45,.85,1.25,1.7,2.3,3.0])
def wyb(o): bpy.ops.object.select_all(action='DESELECT'); o.hide_set(False); o.select_set(True); bpy.context.view_layer.objects.active=o
def odszum(p,n):
    s2=bpy.data.scenes.new('ods'); s2.render.engine='CYCLES'; s2.cycles.samples=1; s2.render.resolution_x=s2.render.resolution_y=n; s2.render.resolution_percentage=100; s2.view_settings.view_transform='Raw'
    c=bpy.data.cameras.new('x'); co=bpy.data.objects.new('x',c); s2.collection.objects.link(co); s2.camera=co
    t=bpy.data.node_groups.new('k','CompositorNodeTree'); s2.compositing_node_group=t; t.interface.new_socket('Image',in_out='OUTPUT',socket_type='NodeSocketColor'); i=t.nodes.new('CompositorNodeImage'); i.image=bpy.data.images.load(p); d=t.nodes.new('CompositorNodeDenoise'); g=t.nodes.new('NodeGroupOutput'); t.links.new(i.outputs[0],d.inputs[0]); t.links.new(d.outputs[0],g.inputs[0])
    s2.render.image_settings.file_format='OPEN_EXR'; s2.render.image_settings.color_mode='RGB'; s2.render.image_settings.color_depth='16'; s2.render.filepath=p.replace('.exr','_ods.exr'); bpy.ops.render.render(write_still=True,scene=s2.name)
if 'uv' in A:
    for g in LM:
        o=O[g]; wyb(o); me=o.data; me.uv_layers.new(name='LM'); me.uv_layers.active=me.uv_layers['LM']; bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
        if g=='podloga': bpy.ops.uv.reset()
        else: bpy.ops.uv.smart_project(angle_limit=math.radians(50),island_margin=.0016,area_weight=0,correct_aspect=True,scale_to_bounds=False)
        bpy.ops.object.mode_set(mode='OBJECT')
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=2,radius=.008); V=np.array([v.co for v in bm.verts]); F=[[v.index for v in f.verts] for f in bm.faces]; P=np.array([(x,y,z) for z in SZ for y in SY for x in SX]); vv=(P[:,None]+V[None]).reshape(-1,3); ff=(np.array(F)[None]+(np.arange(len(P))*len(V))[:,None,None]).reshape(-1,3)
    me=bpy.data.meshes.new('sondy'); me.from_pydata(vv.tolist(),[],ff.tolist()); [setattr(p,'use_smooth',True) for p in me.polygons]; me.color_attributes.new('SW','FLOAT_COLOR','POINT'); mt=bpy.data.materials.new('son'); mt.use_nodes=True; me.materials.append(mt); o=bpy.data.objects.new('sondy',me); sc.collection.objects.link(o)
    for q in('visible_camera','visible_diffuse','visible_glossy','visible_transmission','visible_volume_scatter','visible_shadow'): setattr(o,q,False)
    np.save(A_+'lm/kulka.npy',V/np.linalg.norm(V,axis=1,keepdims=True)); bpy.ops.wm.save_as_mainfile(filepath=A_+'salon_lm.blend'); sys.exit()
T=A[0]
for m in bpy.data.materials:
    if m.node_tree and 'Principled BSDF' in m.node_tree.nodes: m.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=0
for o in O:
    if o.type=='MESH' and (o.name.startswith('u_') or o.name=='krzesla' or o.hide_render): o.hide_render=True
O['drzewo'].visible_diffuse=False; O['ulica'].visible_shadow=False
if T!='S': sc.world.node_tree.nodes['Background'].inputs[1].default_value=0; O['portal'].hide_render=True
if T!='B': O['slonce'].hide_render=True
if T!='L': bpy.data.materials['lampa'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=0
b=sc.render.bake; b.use_pass_direct=T!='B'; b.use_pass_indirect=True; b.use_pass_color=False; b.margin=10; b.margin_type='EXTEND'; sc.cycles.use_denoising=False; sc.cycles.max_bounces=8; sc.cycles.diffuse_bounces=8; sc.cycles.sample_clamp_indirect=20
SA=int(os.environ.get('PROBKI','260'))
for g in A[1:]:
    t=time.time(); o=O[g]; wyb(o); o.hide_render=False
    if g in LM:
        n=LM[g]; im=bpy.data.images.new('lm_'+g,n,n,float_buffer=True,alpha=False); o.data.uv_layers.active=o.data.uv_layers['LM']
        for s in o.material_slots: nt=s.material.node_tree; q=nt.nodes.new('ShaderNodeTexImage'); q.image=im; nt.nodes.active=q
        sc.cycles.samples=SA; b.target='IMAGE_TEXTURES'; bpy.ops.object.bake(type='DIFFUSE'); p=A_+'lm/%s_%s.exr'%(T,g); im.filepath_raw=p; im.file_format='OPEN_EXR'; im.save(); odszum(p,n)
    else:
        sc.cycles.samples=SA*2; b.target='VERTEX_COLORS'; o.data.color_attributes.active_color=o.data.color_attributes['SW']; bpy.ops.object.bake(type='DIFFUSE'); a=np.empty(len(o.data.vertices)*4,np.float32); o.data.color_attributes['SW'].data.foreach_get('color',a); np.save(A_+'lm/%s_sondy.npy'%T,a.reshape(-1,4)[:,:3])
    print('WYPIEK',T,g,round(time.time()-t,1),flush=True)
