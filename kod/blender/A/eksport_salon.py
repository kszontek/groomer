# blender -b salon.blend -P eksport_salon.py  -> web/dane/salon.bin/json + lm/*.npy
import bpy,json,numpy as np
B='D:/gra/groomer/blender/'; W='D:/gra/groomer/web/dane/'; M=json.load(open(B+'materialy.json')); BIN=bytearray(); SP=dict(mat=M,siatki=[]); LM=('podloga','sciany','meble','stol')
def pomin(g,c):                                          # trojkaty zastapione przez rekwizyty.js: druga strona ulicy (zdjecie) i fronty klatek (ruchome drzwiczki)
    if g=='ulica': return c[:,0]>20.21
    if g!='druty': return np.zeros(len(c),bool)
    x,y,z=c.T; r=(x<7.478)&(y>3.0)&(y<3.8)
    for x0,y0,y1,h in((7.48,3.02,3.78,.60),(7.40,.72,1.50,.62),(7.34,-.42,.56,.62)): r|=(np.abs(x-x0)<.0045)&(y>y0+.006)&(y<y1-.006)&(z>.016)&(z<h-.005)
    return r
def dop(a): a=np.ascontiguousarray(a); o=len(BIN); BIN.extend(a.tobytes()); BIN.extend(b'\0'*(-len(BIN)%4)); return [o,a.size,a.dtype.name]
for g in LM+('drobne','druty','roslina','ulica','dyn_drzwi','dyn_kartka','dyn_ekran'):
    o=bpy.data.objects[g]; me=o.data; me.calc_loop_triangles(); nl=len(me.loops); T=np.empty(len(me.loop_triangles)*3,int); me.loop_triangles.foreach_get('loops',T); mi=np.empty(len(me.loop_triangles),int); me.loop_triangles.foreach_get('material_index',mi)
    vi=np.empty(nl,int); me.loops.foreach_get('vertex_index',vi); co=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',co); co=co.reshape(-1,3)[vi]; no=np.empty(nl*3,np.float32); me.corner_normals.foreach_get('vector',no); no=no.reshape(-1,3)
    def uv(n): a=np.empty(nl*2,np.float32); me.uv_layers[n].data.foreach_get('uv',a); return a.reshape(-1,2)
    u=uv('UV'); l=uv('LM') if g in LM else None; sw=None if g in LM else np.load(B+'lm/%s.npy'%g)[vi]
    for k,s in enumerate(o.material_slots):
        t=T.reshape(-1,3)[mi==k]
        t=t[~pomin(g,co[t].mean(1))] if (g,s.name)!=('ulica','lisc') else t[:0]
        if not len(t): continue
        c=t.ravel(); n=s.name; d=M[n]; uu=u[c]*(1 if d.get('uv') else d['s']) if d['tex'] else np.zeros((len(c),2),np.float32)
        K=[np.round(co[c],5),np.round(no[c]*127),np.round(uu,4)]+([np.round(l[c],5)] if g in LM else [np.round(sw[c],3)]); K=np.concatenate(K,1).astype(np.float32); _,i,inv=np.unique(K,axis=0,return_index=True,return_inverse=True); q=c[i]
        e=dict(g=g,m=n,p=dop(co[q]),nr=dop(np.round(no[q]*32767).astype(np.int16)),i=dop(inv.ravel().astype(np.uint32)))
        if d['tex']: e['uv']=dop(uu[i].astype(np.float32))
        if g in LM: e['lm']=dop(np.round(np.clip(l[q],0,1)*65535).astype(np.uint16))
        else: e['sw']=dop((np.sqrt(np.clip(sw[q],0,16)/16)*65535).astype(np.uint16))
        SP['siatki'].append(e)
    if g in LM:
        im=bpy.data.images.load(B+'lm/%s_ods.exr'%g); n=im.size[0]; a=np.empty(n*n*4,np.float32); im.pixels.foreach_get(a); np.save(B+'lm/%s_lm.npy'%g,a.reshape(n,n,4)[::-1,:,:3])
im=bpy.data.images.load(B+'lm/pano.exr'); w,h=im.size; a=np.empty(w*h*4,np.float32); im.pixels.foreach_get(a); np.save(B+'lm/pano.npy',a.reshape(h,w,4)[::-1,:,:3])
open(W+'salon.bin','wb').write(BIN); json.dump(SP,open(W+'salon.json','w')); print('SALON',len(BIN)/1e6,len(SP['siatki']))
