# blender -b --factory-startup -P eksport_a.py -> dane/salon/salon.json/.bin (salon_ciety.blend + pok_*.blend jako grupy p_*)
import bpy,json,math,numpy as np,os
A_='D:/gra/groomer_prace/A/blender/'; M=json.load(open(A_+'materialy.json')); M.update({k:v for k,v in json.load(open(A_+'materialy_p.json')).items() if k not in M}); W=A_+'../dane/salon/'; BIN=bytearray(); t=open(A_+'ruchome.py',encoding='utf8').read()
from mathutils import Matrix,Vector
exec(t[t.index('def gd(v)'):t.index('def eksport_ruchome')]); mj=json.load(open(A_+'../../../groomer/web/dane/rekw.json')) if 0 else None
G={}
for pk in(None,'magazynek','lazienka','poczekalnia'):
  f_=A_+('pok_%s.blend'%pk if pk else 'salon_ciety.blend')
  if not os.path.exists(f_): continue
  bpy.ops.wm.open_mainfile(filepath=f_)
  for o in bpy.data.objects:
      if pk and o.name!='p_'+pk: continue
      if o.type!='MESH' or o.name in('ulica','sondy','dyn_ekran') or o.hide_render or o.name[0]=='@': continue
      if o.name not in('podloga','sciany','meble','stol','druty','krzesla','drzewo') and not o.name.startswith(('dyn_','u_','lata_','p_')): continue
      me=o.data; me.calc_loop_triangles(); nl=len(me.loops); T=np.empty(len(me.loop_triangles)*3,int); me.loop_triangles.foreach_get('loops',T); mi=np.empty(len(me.loop_triangles),int); me.loop_triangles.foreach_get('material_index',mi); vi=np.empty(nl,int); me.loops.foreach_get('vertex_index',vi); co=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',co); co=co.reshape(-1,3)[vi]; no=np.empty(nl*3); me.corner_normals.foreach_get('vector',no); no=no.reshape(-1,3)
      def uv(n):
          a=np.zeros(nl*2,np.float32)
          if n in me.uv_layers: me.uv_layers[n].data.foreach_get('uv',a)
          return a.reshape(-1,2)
      u=uv('UV'); l=uv('LM') if 'LM' in me.uv_layers else None; out=[]
      for k,s in enumerate(o.material_slots):
          c=T.reshape(-1,3)[mi==k].ravel(); n=s.name; d=M[n]
          if o.name=='drzewo': r=np.random.default_rng(4).random(len(c)//6)<.40; c=c.reshape(-1,6)[r].ravel()
          if not len(c): continue
          uu=u[c]*(1 if d.get('uv') else d['s']); K=[np.round(co[c],5),np.round(no[c]*127),np.round(uu,4)]+([np.round(l[c],5)] if l is not None else []); K=np.concatenate(K,1).astype(np.float32); _,i,inv=np.unique(K,axis=0,return_index=True,return_inverse=True); q=c[i]; sw=lambda a:np.stack([a[:,0],a[:,2],-a[:,1]],1).astype(np.float32); fl=lambda a:np.stack([a[:,0],1-a[:,1]],1).astype(np.float32)
          e=dict(cz='',m=n,p=dop_(BIN,sw(co[q])),nr=dop_(BIN,sw(no[q])),uv=dop_(BIN,fl(uu[i])),i=dop_(BIN,inv.ravel().astype(np.int32)))
          if l is not None: e['uv2']=dop_(BIN,fl(l[q]))
          out.append(e)
      G[o.name]=out
kol=[[g,dop_(BIN,np.array(p,np.float32))] for g,p in json.load(open(A_+'kolizje.json'))]; PK={i:json.load(open(A_+'pok_%s.json'%i)) for i in('magazynek','lazienka','poczekalnia') if os.path.exists(A_+'pok_%s.json'%i)}; mu={s['m'] for l in G.values() for s in l}
open(W+'salon.bin','wb').write(BIN); json.dump(dict(mat={k:{q:M[k].get(q) for q in('tex','k','r','m','arm','nor','p','emis')} for k in sorted(mu)},grupy=G,kol=kol,pokoje={i:dict(kol=[[gd(a),gd(b)] for a,b in q['kol']],h=q['h']) for i,q in PK.items()}),open(W+'salon.json','w'),separators=(',',':')); print('SALON',{k:sum(s['i'][1]//3 for s in v) for k,v in G.items()},len(kol),len(BIN)/1e6)
