# podglad.py ids tryb plik : szybkie glowy (bez ubran) w Workbench; tryb: spokoj | usmiech ; blender -b -P podglad.py -- groomer,k1 spokoj,usmiech x.png
import sys; sys.path.insert(0,'D:/gra/groomer_prace/C/blender'); AR=sys.argv[sys.argv.index('--')+1:]
import bpy,numpy as np,math,importlib; from ludzie_baza import *; from obsada_groomer import OBSADA
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; ids=AR[0].split(','); tr=AR[1].split(','); W=int(AR[3]) if len(AR)>3 else 420
def siatka(n,v,f,k,x,y):
    m=bpy.data.meshes.new(n); m.from_pydata([tuple(q) for q in v+np.array([x,0,y])],[],[list(q) for q in f]); [setattr(p,'use_smooth',True) for p in m.polygons]; o=bpy.data.objects.new(n,m); sc.collection.objects.link(o); o.color=k; return o
KAT=[0,38]
for i,ID in enumerate(ids):
    C=Cialo(OBSADA[ID]); ok=np.zeros(C.NV,bool); ok[:13380]=1; F=[f for f in C.F if all(q<13380 for q in f)]; ez=C.st('l-eye'); oc=C.ubierz('eyes/low-poly')
    for j,t in enumerate(tr):
        V=C.VB+(C.MOR['usmiech']+C.MOR['poliki']*.5 if t=='usmiech' else C.MOR['usmiech']*.2 if t=='lekko' else 0); 
        if t=='usmiech': V=V+C.MOR['usta']*.10
        P=bb(V); z0=C.st('l-eye')[2]
        for a,kt in enumerate(KAT):
            r=math.radians(kt); M_=np.array([[math.cos(r),-math.sin(r),0],[math.sin(r),math.cos(r),0],[0,0,1]]); s_=.5/.5; q=np.where(np.abs(P[:,2]-z0+.01)<.155)[0]; il=set(q.tolist()); idx={k:n for n,k in enumerate(q)}; x=(i*len(KAT)+a)*.24; y=-j*.30
            o=siatka('g',(P[q]-[0,0,z0])@M_.T,[[idx[e] for e in f] for f in F if all(e in il for e in f)],(.80,.62,.54,1),x,y); md=o.modifiers.new('s','SUBSURF'); md.levels=md.render_levels=1
            siatka('o',(oc['v']-[0,0,z0])@M_.T,oc['f'],(.95,.95,.95,1),x,y)
nx,ny=len(ids)*len(KAT),len(tr); cam=bpy.data.objects.new('c',bpy.data.cameras.new('c')); sc.collection.objects.link(cam); sc.camera=cam; cam.data.type='ORTHO'; w,h=nx*.24,ny*.30; cam.location=((nx-1)*.12,-3,-(ny-1)*.15-.035); cam.rotation_euler=(math.pi/2,0,0); cam.data.ortho_scale=max(w,h); sc.render.engine='BLENDER_WORKBENCH'; S=sc.display.shading; S.light='STUDIO'; S.color_type='OBJECT'; S.show_cavity=True; S.cavity_type='BOTH'; S.show_specular_highlight=True; sc.render.resolution_x=int(nx*W*.8); sc.render.resolution_y=int(ny*W); sc.view_settings.view_transform='Standard'; sc.render.filepath='D:/gra/groomer_prace/C/pod/'+AR[2]; bpy.ops.render.render(write_still=True); print('GOTOWE')
