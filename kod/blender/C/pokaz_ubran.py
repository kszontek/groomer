import sys; sys.path.insert(0,'D:/gra/groomer_prace/C/blender')
from ludzie_baza import *
from obsada_groomer import OBSADA
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
C=Cialo(OBSADA['k1']); K=['female_casualsuit01','female_casualsuit02','female_sportsuit01','female_elegantsuit01','male_casualsuit01','male_casualsuit02','male_casualsuit03','male_casualsuit04','male_casualsuit05','male_casualsuit06','male_worksuit01']; sc=bpy.context.scene
for i,k in enumerate(K):
    m=C.ubierz('clothes/'+k); s=skladowe(m); print(k,len(m['v']),[(len(q),round(float(np.mean([m['v'][m['f'][j][0]][2] for j in q])),2)) for q in s][:6]); me=bpy.data.meshes.new(k); me.from_pydata([tuple(x) for x in m['v']],[],m['f']); u=me.uv_layers.new(); u.data.foreach_set('uv',[c for f in m['uv'] for q in f for c in q]); [setattr(p,'use_smooth',True) for p in me.polygons]
    o=bpy.data.objects.new(k,me); o.location=(i*1.05,0,0); o.rotation_euler=(0,0,.5); sc.collection.objects.link(o); mt=bpy.data.materials.new(k); mt.use_nodes=True; t=mt.node_tree.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(glob.glob(A+'clothes/'+k+'/*diffuse.png')[0]); mt.node_tree.links.new(t.outputs[0],mt.node_tree.nodes['Principled BSDF'].inputs[0]); me.materials.append(mt)
w=bpy.data.worlds.new('w'); w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.8,.8,.8,1); sc.world=w; c=bpy.data.cameras.new('c'); c.type='ORTHO'; c.ortho_scale=11.6; co=bpy.data.objects.new('c',c); co.location=(5.25,-6,.8); co.rotation_euler=(1.5708,0,0); sc.collection.objects.link(co); sc.camera=co; l=bpy.data.lights.new('l','SUN'); l.energy=2; lo=bpy.data.objects.new('l',l); lo.rotation_euler=(.8,.3,0); sc.collection.objects.link(lo)
sc.render.engine='CYCLES'; sc.cycles.samples=16; sc.render.resolution_x=1900; sc.render.resolution_y=320; sc.render.filepath='D:/gra/groomer_prace/C/pod/t.png'; bpy.ops.render.render(write_still=True)
