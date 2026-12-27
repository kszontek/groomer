# blender -b pok_<id>.blend -P wypiek_p.py -- <id> S|B|L p_<id> sondy
import bpy,bmesh,sys,math,json,numpy as np,time,os
A_='D:/gra/groomer_prace/A/blender/'; os.makedirs(A_+'lm',exist_ok=True); A=sys.argv[sys.argv.index('--')+1:]; sc=bpy.context.scene; O=bpy.data.objects
pr=bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type='OPTIX'; pr.get_devices(); [setattr(d,'use',d.type!='CPU') for d in pr.devices]; sc.cycles.device='GPU'
PID=A.pop(0); LM={'p_'+PID:2048}
# siatka sond (Blender): x -2.15..13.85, y -2.55..5.45 , z .08..3.08
SX,SY,SZ=np.arange(33)*.5-2.15,np.arange(17)*.5-2.55,np.array([.06,.45,.85,1.25,1.7,2.3,3.0])
def wyb(o): bpy.ops.object.select_all(action='DESELECT'); o.hide_set(False); o.select_set(True); bpy.context.view_layer.objects.active=o
def odszum(p,n):
    s2=bpy.data.scenes.new('ods'); s2.render.engine='CYCLES'; s2.cycles.samples=1; s2.render.resolution_x=s2.render.resolution_y=n; s2.render.resolution_percentage=100; s2.view_settings.view_transform='Raw'
    c=bpy.data.cameras.new('x'); co=bpy.data.objects.new('x',c); s2.collection.objects.link(co); s2.camera=co
    t=bpy.data.node_groups.new('k','CompositorNodeTree'); s2.compositing_node_group=t; t.interface.new_socket('Image',in_out='OUTPUT',socket_type='NodeSocketColor'); i=t.nodes.new('CompositorNodeImage'); i.image=bpy.data.images.load(p); d=t.nodes.new('CompositorNodeDenoise'); g=t.nodes.new('NodeGroupOutput'); t.links.new(i.outputs[0],d.inputs[0]); t.links.new(d.outputs[0],g.inputs[0])
    s2.render.image_settings.file_format='OPEN_EXR'; s2.render.image_settings.color_mode='RGB'; s2.render.image_settings.color_depth='16'; s2.render.filepath=p.replace('.exr','_ods.exr'); bpy.ops.render.render(write_still=True,scene=s2.name)
T=A[0]
for m in bpy.data.materials:
    if m.node_tree and 'Principled BSDF' in m.node_tree.nodes: m.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=0
for o in O:
    if o.type=='MESH' and (o.name.startswith('u_') or o.name=='krzesla' or o.hide_render): o.hide_render=True
O['drzewo'].visible_diffuse=False; O['ulica'].visible_shadow=False
if T!='S': sc.world.node_tree.nodes['Background'].inputs[1].default_value=0; O['portal'].hide_render=True
if T!='B': O['slonce'].hide_render=True
if 'lampa_c' in bpy.data.materials: bpy.data.materials['lampa_c'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=600
if T!='L': [setattr(bpy.data.materials[q].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'],'default_value',0) for q in('lampa','lampa_c','neon','led') if q in bpy.data.materials]
b=sc.render.bake; b.use_pass_direct=T!='B'; b.use_pass_indirect=True; b.use_pass_color=False; b.margin=10; b.margin_type='EXTEND'; sc.cycles.use_denoising=False; sc.cycles.max_bounces=8; sc.cycles.diffuse_bounces=8; sc.cycles.sample_clamp_indirect=20
SA=int(os.environ.get('PROBKI','260'))
for g in A[1:]:
    t=time.time(); o=O[g]; wyb(o); o.hide_render=False
    if g in LM:
        n=LM[g]; im=bpy.data.images.new('lm_'+g,n,n,float_buffer=True,alpha=False); o.data.uv_layers.active=o.data.uv_layers['LM']
        for s in o.material_slots: nt=s.material.node_tree; q=nt.nodes.new('ShaderNodeTexImage'); q.image=im; nt.nodes.active=q
        sc.cycles.samples=SA; b.target='IMAGE_TEXTURES'; bpy.ops.object.bake(type='DIFFUSE'); p=A_+'lm/%s_%s.exr'%(T,g); im.filepath_raw=p; im.file_format='OPEN_EXR'; im.save(); odszum(p,n)
    else:
        sc.cycles.samples=SA*2; b.target='VERTEX_COLORS'; o.data.color_attributes.active_color=o.data.color_attributes['SW']; bpy.ops.object.bake(type='DIFFUSE'); a=np.empty(len(o.data.vertices)*4,np.float32); o.data.color_attributes['SW'].data.foreach_get('color',a); np.save(A_+'lm/%s_sondy_%s.npy'%(T,PID),a.reshape(-1,4)[:,:3])
    print('WYPIEK',T,g,round(time.time()-t,1),flush=True)
