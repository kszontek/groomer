# Wypieka oswietlenie salonu: blender -b salon.blend -P wypiek.py -- [uv|pano|<grupa>...]
import bpy,sys,math,json,numpy as np,time
B='D:/gra/groomer/blender/'; W='D:/gra/groomer/web/dane/'; import os; os.makedirs(W,exist_ok=True); os.makedirs(B+'lm',exist_ok=True)
A=sys.argv[sys.argv.index('--')+1:]; sc=bpy.context.scene; O=bpy.data.objects
pr=bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type='OPTIX'; pr.get_devices(); [setattr(d,'use',d.type!='CPU') for d in pr.devices]; sc.cycles.device='GPU'
LM=dict(podloga=2048,sciany=2048,meble=2048,stol=1024); VC=['drobne','druty','roslina','ulica','dyn_drzwi','dyn_kartka','dyn_ekran']
def wyb(o): bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o
def odszum(p,n):
    s2=bpy.data.scenes.new('ods'); s2.render.engine='CYCLES'; s2.cycles.samples=1; s2.render.resolution_x=s2.render.resolution_y=n; s2.render.resolution_percentage=100; s2.view_settings.view_transform='Raw'
    c=bpy.data.cameras.new('x'); co=bpy.data.objects.new('x',c); s2.collection.objects.link(co); s2.camera=co
    t=bpy.data.node_groups.new('k','CompositorNodeTree'); s2.compositing_node_group=t; t.interface.new_socket('Image',in_out='OUTPUT',socket_type='NodeSocketColor'); i=t.nodes.new('CompositorNodeImage'); i.image=bpy.data.images.load(p); d=t.nodes.new('CompositorNodeDenoise'); g=t.nodes.new('NodeGroupOutput'); t.links.new(i.outputs[0],d.inputs[0]); t.links.new(d.outputs[0],g.inputs[0])
    s2.render.image_settings.file_format='OPEN_EXR'; s2.render.image_settings.color_depth='16'; s2.render.filepath=p.replace('.exr','_ods.exr'); bpy.ops.render.render(write_still=True,scene=s2.name)
if 'uv' in A:
    for g in LM:
        o=O[g]; wyb(o); me=o.data
        if 'LM' not in me.uv_layers: me.uv_layers.new(name='LM')
        me.uv_layers.active=me.uv_layers['LM']; bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
        if g=='podloga': bpy.ops.uv.reset()
        else: bpy.ops.uv.smart_project(angle_limit=math.radians(50),island_margin=.0016,area_weight=0,correct_aspect=True,scale_to_bounds=False)
        bpy.ops.object.mode_set(mode='OBJECT')
    for g in VC:
        me=O[g].data; me.color_attributes.new('SW','FLOAT_COLOR','POINT'); me.color_attributes.active_color=me.color_attributes['SW']; me.color_attributes.render_color_index=0
    bpy.ops.wm.save_mainfile(); sys.exit()
if 'pano' in A:
    c=bpy.data.cameras.new('p'); c.type='PANO'; c.panorama_type='EQUIRECTANGULAR'; c.clip_start=.02; o=bpy.data.objects.new('p',c); sc.collection.objects.link(o); o.location=(1.5,1.45,1.45); o.rotation_euler=(math.pi/2,0,0); sc.camera=o; sc.render.resolution_x=2048; sc.render.resolution_y=1024; sc.cycles.samples=384; sc.cycles.use_denoising=True; sc.render.image_settings.file_format='OPEN_EXR'; sc.render.image_settings.color_depth='16'; sc.render.filepath=B+'lm/pano.exr'; bpy.ops.render.render(write_still=True); sys.exit()
for m in bpy.data.materials:
    if m.node_tree and 'Principled BSDF' in m.node_tree.nodes: m.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=0
O['drzewo'].visible_diffuse=False
b=sc.render.bake; b.use_pass_direct=b.use_pass_indirect=True; b.use_pass_color=False; b.margin=10; b.margin_type='EXTEND'; sc.cycles.use_denoising=False; sc.cycles.max_bounces=8
for g in A:
    t=time.time(); o=O[g]; wyb(o)
    if g in LM:
        n=LM[g]; im=bpy.data.images.new('lm_'+g,n,n,float_buffer=True,alpha=False); o.data.uv_layers.active=o.data.uv_layers['LM']
        for s in o.material_slots:
            nt=s.material.node_tree; q=nt.nodes.new('ShaderNodeTexImage'); q.image=im; nt.nodes.active=q
        sc.cycles.samples=280; b.target='IMAGE_TEXTURES'; bpy.ops.object.bake(type='DIFFUSE'); im.filepath_raw=B+'lm/%s.exr'%g; im.file_format='OPEN_EXR'; im.save(); odszum(B+'lm/%s.exr'%g,n)
    else:
        sc.cycles.samples=900; b.target='VERTEX_COLORS'; bpy.ops.object.bake(type='DIFFUSE'); a=np.empty(len(o.data.vertices)*4,np.float32); o.data.color_attributes['SW'].data.foreach_get('color',a); np.save(B+'lm/%s.npy'%g,a.reshape(-1,4)[:,:3])
    print('WYPIEK',g,round(time.time()-t,1))
