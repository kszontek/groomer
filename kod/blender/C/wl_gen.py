# wl_gen.py -- id [r=widoki] [s=probki] [bez_z=1]: fryzura -> dane/ludzie/wlosy_<id>.{json,bin}, wl/<id>.blend, render Cycles pod/cy_<id>_<widok>.png
import sys,json; sys.path.insert(0,'D:/gra/groomer_prace/C/blender')
from wl_rdzen import *
import wl_obsada
ar=sys.argv[sys.argv.index('--')+1:]; ID=ar[0]; A=dict(x.split('=') for x in ar[1:]); OUT='D:/gra/groomer_prace/C/dane/ludzie/'; czysto(); g=Glowa(ID); F=wl_obsada.FRYZ[ID]; rng=np.random.default_rng(sum(map(ord,ID))+5); Z=F['f'](g,rng); print('ZESTAWY',[(z['typ'],)+z['p'].shape[:2] for z in Z])
def bez_odstrzelonych(Z):                                # pasma, ktorych srodek lub koniec wisi z dala od reszty wlosow
    from mathutils.kdtree import KDTree
    P=np.concatenate([z['p'][:,[z['p'].shape[1]//2,-1]].reshape(-1,3) for z in Z if z['typ'] in('','linia','broda','pasma')]); kd=KDTree(len(P)); [kd.insert(Vector(p),i) for i,p in enumerate(P)]; kd.balance(); ile=0
    for z in Z:
        n,K=z['p'].shape[:2]; ok=np.ones(n,bool)
        if z['typ'] in('gumka','meszek'): continue
        for i in range(n):
            for k in(K//2,-1):
                if kd.find_n(Vector(z['p'][i,k]),9)[-1][2]>(.013 if z['typ']!='luzne' else .020): ok[i]=False
        ile+=(~ok).sum()
        for a,v in list(z.items()):
            if isinstance(v,np.ndarray) and len(v)==n: z[a]=v[ok]
    print('ODSTRZELONE',ile); return Z
Z=bez_odstrzelonych(Z)
def bez_wachlarzy(Z,prog=.72):                          # konce, ktore stercza w poprzek sasiednich wlosow (wachlarz na zalamaniu kepki)
    from mathutils.kdtree import KDTree
    W=[z for z in Z if z['typ']=='']; P=np.concatenate([z['p'][::3,3:-2:2].reshape(-1,3) for z in W]); T=np.concatenate([nrm(z['p'][::3,4:-1:2]-z['p'][::3,3:-2:2]).reshape(-1,3) for z in W]); kd=KDTree(len(P)); [kd.insert(Vector(p),i) for i,p in enumerate(P)]; kd.balance(); ile=0
    for z in Z:
        if z['typ'] not in('','linia','luzne'): continue
        p=z['p']; n,K=p.shape[:2]; ok=np.ones(n,bool); dl_=dlug(p)[:,-1]
        for i in np.where(dl_>.10)[0]:
            for k in(K-4,K-2):
                t=p[i,k+1]-p[i,k-1]; t=t/max(np.linalg.norm(t),1e-9); m=T[[q[1] for q in kd.find_n(Vector(p[i,k]),14)]].mean(0)
                if t@m<prog*max(np.linalg.norm(m),.75): ok[i]=False; break
        ile+=(~ok).sum(); [z.__setitem__(a,v[ok]) for a,v in list(z.items()) if isinstance(v,np.ndarray) and len(v)==n]
    print('WACHLARZE',ile); return Z
if ID in('k1',): Z=bez_wachlarzy(Z)
CH=Chmura(Z)
for z in Z: z['ao']=CH.ao(z['p'],g)
ob=lambda v:np.stack([-v[...,1],v[...,0],v[...,2]],-1); L=lambda c:np.where(np.array(c)/255<=.04045,np.array(c)/255/12.92,((np.array(c)/255+.055)/1.055)**2.4)
# ---- skora pod wlosami: przyciemnienie wg liczby nasad i zacienienie
KR=np.concatenate([z['p'][:,0] for z in Z]); WG=np.concatenate([np.full(len(z['p']),z['gr']*(.55 if z['typ']=='broda' else .30 if z['typ']=='meszek' else 1.))*np.clip(dlug(z['p'])[:,-1]/.008,.25,1) for z in Z])
def pod_wlosami(v):
    kr=.0035; lo=v.min(0)-.02; n=((v.max(0)+.02-lo)/kr).astype(int)+2; D=np.zeros(n); i=np.clip(((KR-lo)/kr).astype(int),0,n-1); np.add.at(D,(i[:,0],i[:,1],i[:,2]),WG)
    for a in range(3): D=np.roll(D,1,a)*.25+np.roll(D,-1,a)*.25+D*.5
    for a in range(3): D=np.roll(D,1,a)*.25+np.roll(D,-1,a)*.25+D*.5
    q=(v-lo)/kr-.5; i=np.clip(np.floor(q).astype(int),0,np.array(n)-2); f=np.clip(q-i,0,1); o=0
    for a in(0,1):
        for b in(0,1):
            for c in(0,1): o=o+D[i[:,0]+a,i[:,1]+b,i[:,2]+c]*(f[:,0] if a else 1-f[:,0])*(f[:,1] if b else 1-f[:,1])*(f[:,2] if c else 1-f[:,2])
    return np.clip(1-np.exp(-o/kr**2*.0150),0,1)
if not A.get('bez_z'):
    J=json.load(open(OUT+'postac_%s.json'%ID)); PB=open(OUT+'postac_%s.bin'%ID,'rb').read(); BIN=bytearray()
    def dop(a): a=np.ascontiguousarray(a); BIN.extend(b'\0'*(-len(BIN)%4)); o=len(BIN); BIN.extend(a.tobytes()); return [o,a.size,a.dtype.name]
    W=dict(wlosy=[],k={},wl_c=ob(g.C).tolist(),kol=list(F['kol']),kon=list(F['kon']),siwa=list(F.get('siwa',(190,186,180))))
    for z in Z:
        p=ob(z['p']); n,K=p.shape[:2]; lo,hi=p.reshape(-1,3).min(0),p.reshape(-1,3).max(0); q=np.zeros((n,K,4),np.uint16); q[...,:3]=((p-lo)/(hi-lo)*65535).round(); q[...,3]=np.floor(np.clip(z['wt'],0,1)*255)*256+np.floor(np.clip(z['ao'],0,1)*255); a=z['a'].copy(); a[:,0]=z['siwe'] if 'siwe' in z else 0; W['wlosy'].append(dict(n=int(n),k=int(K),lo=lo.tolist(),hi=hi.tolist(),p=dop(q),a=dop((np.clip(a,0,1)*255).astype(np.uint8)),gr=z['gr'],typ=z['typ']))
    for e in J['siatki']:
        if e['n'] not in('glowa','cialo'): continue
        o,n,_=e['p']; p=np.frombuffer(PB,np.float32,n,o).reshape(-1,3); v=np.stack([p[:,1],-p[:,0],p[:,2]],1); o,n,_=e['k']; k=np.frombuffer(PB,np.uint8,n,o).reshape(-1,4).copy(); bw=e.get('nr'); N=np.frombuffer(PB,np.int8,bw[1],bw[0]).reshape(-1,3)/127.; N=np.stack([N[:,1],-N[:,0],N[:,2]],1); sk=pod_wlosami(v); ao=CH.ao(v+N*.003,None,sila=.7); k[:,1]=np.maximum(sk*255,k[:,1]*0); k[:,0]=(k[:,0]*(.25+.75*ao)).astype(np.uint8); W['k'][e['n']]=dop(k)
    W['bin']=len(BIN); open(OUT+'wlosy_%s.bin'%ID,'wb').write(BIN); json.dump(W,open(OUT+'wlosy_%s.json'%ID,'w')); print('ZAPIS_W',ID,round(len(BIN)/1e6,1),'MB')
# ---- Cycles
def mat(n,**p):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    for k,v in p.items(): b.inputs[k.replace('_',' ')].default_value=v
    return m,b
def obraz(m,b,plik,mn=(1,1,1),gniazdo='Base Color'):
    t=m.node_tree; i=t.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(plik); i.image.alpha_mode='CHANNEL_PACKED'; x=t.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1; x.inputs[7].default_value=(*mn,1); t.links.new(i.outputs[0],x.inputs[6]); t.links.new(x.outputs[2],b.inputs[gniazdo]); return i,x
if A.get('r'):
    sc=bpy.context.scene; sc.render.engine='CYCLES'; pr=bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type='OPTIX'; pr.get_devices(); [setattr(d,'use',d.type=='OPTIX') for d in pr.devices]; sc.cycles.device='GPU'; sc.cycles.samples=int(A.get('s',160)); sc.cycles.use_denoising=False; sc.cycles.max_bounces=10; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=float(A.get('eks',0))
    T=OUT+'tex/'; ciemna=ID in('k3','a3')
    for n,mt,v,f,uv in g.W['siatki']:
        me=bpy.data.meshes.new(n); me.from_pydata([tuple(x) for x in v],[],f); me.update(); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); o=bpy.data.objects.new(n,me); sc.collection.objects.link(o)
        if uv: u=me.uv_layers.new(); u.data.foreach_set('uv',np.array([c for q in uv for c in q],np.float32).ravel())
        if mt=='skora':
            m,b=mat(n,Roughness=.46,Subsurface_Weight=.22 if not ciemna else .1,Subsurface_Radius=(.012,.004,.002),Subsurface_Scale=.6); i,x=obraz(m,b,T+'skora_%s.webp'%ID,(.93,.87,.83) if not ciemna else (1.05,1.03,1)); t=m.node_tree; nt=t.nodes.new('ShaderNodeTexImage'); nt.image=bpy.data.images.load(T+'skora_%s_n.webp'%ID); nt.image.colorspace_settings.name='Non-Color'; nm=t.nodes.new('ShaderNodeNormalMap'); nm.inputs[0].default_value=.8; t.links.new(nt.outputs[0],nm.inputs[1]); t.links.new(nm.outputs[0],b.inputs['Normal'])
            sk=pod_wlosami(np.asarray(v,float)); a=me.attributes.new('sk','FLOAT','POINT'); a.data.foreach_set('value',sk.astype(np.float32)); at=t.nodes.new('ShaderNodeAttribute'); at.attribute_name='sk'; y=t.nodes.new('ShaderNodeMix'); y.data_type='RGBA'; h=L(F['kol'])*.8; y.inputs[7].default_value=(*h,1); mm=t.nodes.new('ShaderNodeMath'); mm.operation='MULTIPLY'; mm.inputs[1].default_value=.9; t.links.new(at.outputs[2],mm.inputs[0]); t.links.new(mm.outputs[0],y.inputs[0]); t.links.new(x.outputs[2],y.inputs[6]); t.links.new(y.outputs[2],b.inputs['Base Color'])
        elif mt=='oko': m,b=mat(n,Roughness=.08); import glob; p=OUT+'tex/oko_%s.webp'%g.D['oczy']; pl=[p] if os.path.exists(p) else glob.glob(OUT+'tex/*%s*.webp'%g.D['oczy']); obraz(m,b,pl[0]) if pl else None
        elif mt in('rzesa','brew'):
            bpy.data.objects.remove(o); n2=len(v)//2; P2=np.asarray(v)[::2]; d=np.linalg.norm(np.diff(P2,axis=0),axis=1); K=6 if mt=='rzesa' else 5
            if K: g.W.setdefault('wl',[]).append((mt,P2.reshape(-1,K,3)))
            continue
        else:
            kol={'zeby':(.75,.70,.62),'lza':(.6,.42,.38),'okulary':(.02,.02,.02),'fartuch':(.05,.08,.14),'tasma':(.04,.05,.08),'buty':(.05,.04,.035)}.get(mt); tx=g.D.get('tex',{}).get('gora' if 'gora' in n else 'dol'); kol=kol or (tuple(L(tx[1])) if tx and len(tx)>1 and isinstance(tx[1],tuple) else (.32,.33,.35)); m,b=mat(n,Base_Color=(*kol,1),Roughness=.2 if mt in('lza','okulary') else .85)
        me.materials.append(m)
    def wlmat(n,ro=.30):
        m=bpy.data.materials.new(n); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); h=t.nodes.new('ShaderNodeBsdfHairPrincipled'); h.parametrization='COLOR'; h.inputs['Roughness'].default_value=ro; h.inputs['Radial Roughness'].default_value=.45; h.inputs['Coat'].default_value=0.; a=t.nodes.new('ShaderNodeAttribute'); a.attribute_name='kolor'; t.links.new(a.outputs[0],h.inputs['Color']); q=t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(h.outputs[0],q.inputs[0]); return m
    M=wlmat('wlos'); c0,c1,c2=L(F['kol']),L(F['kon']),L(F.get('siwa',(190,186,180)))
    def doda(p,a,gr,siwe=None,typ=''):
        n,K=p.shape[:2]; t=np.linspace(0,1,K); R=gr*.5*(.55+.8*a[:,3:4])*(1-.72*t[None]**(2.2 if typ!='broda' else 1.6)); w=np.clip(-.05+.55*a[:,1]+.45*(a[:,2]-.3),0,1)[:,None]; k=(c0*(1-w)+c1*w)*(.30+.32*a[:,2:3]); 
        if siwe is not None: k=np.where(np.asarray(siwe)[:,None],c2,k)
        o=krzywe('w_'+(typ or 'glowne'),p,R,dict(kolor=np.concatenate([k,np.ones((n,1))],1))); o.data.materials.append(M); return o
    for z in Z: doda(z['p'],z['a'],z['gr'],z.get('siwe'),z['typ'])
    for mt,p in g.W.get('wl',[]): doda(p,np.tile([1,0,.0 if mt=='rzesa' else .25,.6],(len(p),1)),.00011 if mt=='rzesa' else .00010,None,'broda')
    print('BRWI/RZESY',[(a,b.shape) for a,b in g.W.get('wl',[])])
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.62,.60,.56,1); w.node_tree.nodes['Background'].inputs[1].default_value=.9
    O=np.array([0,g.oko[1],g.oko[2]-.02])
    def sw(poz,cel,moc,roz,kol=(1,1,1)):
        l=bpy.data.lights.new('l','AREA'); l.energy=moc; l.size=roz; l.color=kol; o=bpy.data.objects.new('l',l); sc.collection.objects.link(o); o.location=O+np.array(poz); o.rotation_euler=(Vector(cel)-Vector(poz)).to_track_quat('-Z','Y').to_euler()
    sw((-.9,-1.5,1.1),(0,0,0),60,.9,(1,.96,.90)); sw((1.5,-.9,.3),(0,0,0),22,1.2,(.92,.96,1)); sw((.8,1.4,1.0),(0,0,0),26,.6,(1,.96,.9))
    me=bpy.data.meshes.new('t'); me.from_pydata([(-4,1.6,-2),(4,1.6,-2),(4,1.6,4),(-4,1.6,4)],[],[(0,1,2,3)]); o=bpy.data.objects.new('t',me); sc.collection.objects.link(o); m,b=mat('t',Base_Color=(.34,.28,.22,1),Roughness=.9); me.materials.append(m)
    cam=bpy.data.cameras.new('k'); cam.sensor_fit='VERTICAL'; co=bpy.data.objects.new('k',cam); sc.collection.objects.link(co); sc.camera=co; sc.render.resolution_x=int(A.get('w',720)); sc.render.resolution_y=int(A.get('h',800)); os.makedirs(B+'wl',exist_ok=True)
    if A.get('blend'): bpy.ops.wm.save_as_mainfile(filepath=B+'wl/%s.blend'%ID,compress=True)
    WID=dict(przod=(0,-1,.03,.36),tq=(-.72,-.78,.05,.36),profil=(-1,-.02,.02,.36),tyl=(.35,1,.12,.40),broda=(-.45,-1,-.02,.17),bbok=(-1,-.35,0,.17),czolo=(-.25,-1,.35,.17),pol=(-.6,-.9,.02,.70))
    for r in A['r'].split(','):
        x,y,z,roz=WID[r]; d=nrm(np.array([x,y,z])); cel=np.array([0,g.C[1]+.0,g.oko[2]+(-.03 if r in('przod','tq','profil','tyl') else -.055 if r in('broda','bbok') else .06 if r=='czolo' else -.17)]); od=1.6; cam.lens=50; cam.sensor_height=roz/od*50*1.0; co.location=cel+d*od; co.rotation_euler=(-Vector(d)).to_track_quat('-Z','Y').to_euler(); sc.render.filepath=B+'pod/cy_%s_%s.png'%(ID,r); bpy.ops.render.render(write_still=True)
print('KONIEC',ID)
