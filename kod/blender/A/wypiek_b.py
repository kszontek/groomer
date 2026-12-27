# Ile swiatla w sondach pochodzi od malowanych scian i od podlogi: wypiek zwykly minus wypiek z czarna sciana / podloga
# blender -b salon_lm.blend|pok_<id>.blend -P wypiek_b.py -- salon|<id> S|B|L -> lm/barwa_<T>_<id>.npy [2, sondy*wierzch, 3]
import sys; _i=sys.argv.index('--')+1; ID,TT=sys.argv[_i],sys.argv[_i+1]; sys.argv[_i:]=[TT,'sondy'] if ID=='salon' else [ID,TT,'sondy']
_s=open('D:/gra/groomer_prace/A/blender/'+('wypiek_a.py' if ID=='salon' else 'wypiek_p.py'),encoding='utf8').read(); exec(_s[:_s.index('for g in A[1:]:')])
o=O['sondy']; wyb(o); o.hide_render=False; sc.cycles.samples=int(os.environ.get('PROBKI','900')); sc.cycles.seed=3; b.target='VERTEX_COLORS'; o.data.color_attributes.active_color=o.data.color_attributes['SW']
def piecz():
    bpy.ops.object.bake(type='DIFFUSE'); a=np.empty(len(o.data.vertices)*4,np.float32); o.data.color_attributes['SW'].data.foreach_get('color',a); return a.reshape(-1,4)[:,:3].copy()
def czarny(f):
    z=[]
    for m in bpy.data.materials:
        if m.node_tree and f(m.name) and 'Principled BSDF' in m.node_tree.nodes:
            k=m.node_tree.nodes['Principled BSDF'].inputs['Base Color']; z.append((m,k,k.links[0].from_socket if k.links else None,tuple(k.default_value))); [m.node_tree.links.remove(l) for l in list(k.links)]; k.default_value=(0,0,0,1)
    print('czarne',[q[0].name for q in z]); return z
def cofnij(z):
    for m,k,s,v in z:
        k.default_value=v
        if s: m.node_tree.links.new(s,k)
t=time.time(); a=piecz(); R=[]
for f in((lambda n:n=='tynk') if ID=='salon' else (lambda n:n.startswith('scia_')),(lambda n:n=='gres') if ID=='salon' else (lambda n:n.startswith('podl_'))): z=czarny(f); R.append(a-piecz()); cofnij(z)
np.save(A_+'lm/barwa_%s_%s.npy'%(TT,ID),np.stack(R)); print('BARWA',ID,TT,round(time.time()-t,1),'s calosc',a.mean(0).round(3),'sciany',R[0].mean(0).round(3),'podloga',R[1].mean(0).round(3),flush=True)
