# blender -b salon_lm.blend -P ciecie.py -> salon_ciety.blend : wycina w scianach laty na przyszle przejscia (osobne grupy lata_*, ta sama lightmapa), drzwi zaplecza jako dyn_mag
import bpy,bmesh,mathutils
A_='D:/gra/groomer_prace/A/blender/'; V=mathutils.Vector
OT=dict(magazynek=((-2.60,-1.20,-.05),(-2.22,-.20,2.12)),lazienka=((-2.60,4.15,-.05),(-2.22,5.15,2.12)),poczekalnia=((7.10,-3.0,-.05),(8.25,-2.60,2.30)))
def oddziel(src,cel,wybor):
    s=bpy.data.objects[src]; c=s.copy(); c.data=s.data.copy(); c.name=c.data.name=cel; bpy.context.scene.collection.objects.link(c)
    for o,zost in((s,0),(c,1)):
        bm=bmesh.new(); bm.from_mesh(o.data); bm.faces.ensure_lookup_table(); f=[f for f in bm.faces if bool(wybor(o,f))!=bool(zost)]; bmesh.ops.delete(bm,geom=f,context='FACES'); n=len(bm.faces); bm.to_mesh(o.data); bm.free(); print(o.name,n)
for n,(a,b) in OT.items():
    for g in('sciany','meble'):
        o=bpy.data.objects[g]; bm=bmesh.new(); bm.from_mesh(o.data)
        mat=[s.name for s in o.material_slots]; pom=lambda f:n=='magazynek' and g=='meble'
        if g=='sciany':
            for ax in range(3):
                for w in(a[ax],b[ax]):
                    if w in(a[0],b[0]) and ax==0 and n!='poczekalnia' or ax==1 and n=='poczekalnia' or ax==2 and w<0: continue
                    fs=[f for f in bm.faces if all(max(v.co[i] for v in f.verts)>a[i]-1e-5 and min(v.co[i] for v in f.verts)<b[i]+1e-5 for i in range(3))]
                    es={e for f in fs for e in f.edges}; vs={v for f in fs for v in f.verts}; p=[0,0,0]; p[ax]=w; q=[0,0,0]; q[ax]=1
                    bmesh.ops.bisect_plane(bm,geom=list(vs)+list(es)+fs,dist=1e-6,plane_co=p,plane_no=q)
            bm.to_mesh(o.data)
        bm.free()
    w=lambda o,f,a=a,b=b:all(a[i]-1e-4<=f.calc_center_median()[i]<=b[i]+1e-4 for i in range(3))
    oddziel('sciany','lata_'+n,w)
    if n=='magazynek': oddziel('meble','dyn_mag',lambda o,f:w(o,f) and o.material_slots[f.material_index].name in('drzwi','chrom') and f.calc_center_median().x<-2.15)
    else:
        k=[f for f in bpy.data.objects['meble'].data.polygons if all(a[i]<f.center[i]<b[i] for i in range(3))]; print(n,'meble w otworze',len(k),{bpy.data.objects['meble'].material_slots[f.material_index].name for f in k})
bpy.ops.wm.save_as_mainfile(filepath=A_+'salon_ciety.blend')
