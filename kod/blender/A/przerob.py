# salon.py -> salon_a.py : rozdziela rzeczy ruchome (R) od statycznych
import re
s=open('salon.py',encoding='utf8').read()
def z(a,b,n=1):
    global s
    assert s.count(a)>=1,('BRAK',a[:90]); s=s.replace(a,b) if n==0 else s.replace(a,b,n)
z("B='D:/gra/groomer/blender/'; random","B='D:/gra/groomer/blender/'; A_='D:/gra/groomer_prace/A/blender/'; random")
z("for o in list(bpy.data.objects): bpy.data.objects.remove(o)\n","exec(open(A_+'ruchome.py',encoding='utf8').read())\nfor o in list(bpy.data.objects): bpy.data.objects.remove(o)\n")
z("    if mt: me.materials.append(bmat(mt))\n","    if CUR: g='@'+CUR.id\n    if mt: me.materials.append(bmat(mt))\n")
z("bpy.context.collection.objects.link(o); GR.setdefault(g,[]).append(o); return o","bpy.context.collection.objects.link(o); GR.setdefault(g,[]).append(o); o['k']=CUR.k if CUR else 0; o['cz']=CUR.cz if CUR else ''; return o")
z("def bmat(n):\n","m('n_kawa',None,(.045,.02,.008),r=.12); m('n_ekranik',None,(.10,.20,.16),r=.2); m('n_skaj',None,(.035,.034,.036),r=.55)\ndef bmat(n):\n")
# butelki, reczniki, poduchy, szczotki -> same tworza rzecz
z("def butla(typ,","def butla(typ,kol,et,loc,h=.2,r=.034,rot=0.,kor='pl_biel'):\n    x,y,z=loc; ro=rot-.75; st=rng.bit_generator.state; ro+=rng.normal()*.12; rng.bit_generator.state=st; f=Vector((math.sin(ro),-math.cos(ro),0)); hc=h*(.42 if typ!='bank' else .72)\n    zz={'pompka':h*.93+.030,'spray':h*.93+.050,'klik':h*.93+.022,'bank':h}[typ]; xx={'pompka':.045,'spray':.047,'klik':0,'bank':0}[typ]\n    with R(nr('butla'),'butla_'+typ,uklad(Vector((x,y,z+hc)),f,f.cross(Vector((0,0,1)))),max(.12,1000*3.1*r*r*h*.62),narz={'pompka':5,'spray':6,'klik':5,'bank':5}[typ],nazwa='butla_'+typ,czubek=(xx,zz-hc,0),kier=(1,0,0) if typ in('pompka','spray') else (0,1,0),chwyt='piesc',kolor=kol,et=et): butla_(typ,kol,et,loc,h,r,rot,kor)\ndef butla_(typ,")
z("    for i in range(n):\n        bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); \n","    for i in range(n):\n      with R(nr('recznik'),'recznik',uklad((x0,y0,z+gr*.5),T.to_3x3()@Vector((1,0,0)),(0,0,1)),.28,narz=10,nazwa='recznik',czubek=(w/2,0,0),chwyt='oburacz',rece=((0,d*.42,0),(0,-d*.42,0)),pud=(w*.49,d*.49,gr*.44)):\n        bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); \n")
z("    zbm('pod',bm,'rec_'+kol,'drobne',gl=True)","    c=((x0+x1)/2,(y0+y1)/2,z+h*.5)\n    with R(nr('poducha'),'poducha',uklad(c,(-1,0,0),(0,0,1)),1.1,nazwa='poducha',chwyt='oburacz',rece=((0,-(y1-y0)*.46,0),(0,(y1-y0)*.46,0)),pud=((x1-x0)*.48,(y1-y0)*.48,h*.42)):\n        N2=[[bm.verts.new((v.co.x,v.co.y,z)) for v in r] for r in(V[0],V[N])]\n        bv=[V[i][0] for i in range(N+1)]+[V[N][j] for j in range(1,N+1)]+[V[i][N] for i in range(N-1,-1,-1)]+[V[0][j] for j in range(N-1,0,-1)]\n        for q in N2[0]+N2[1]: bm.verts.remove(q)\n        bm.faces.new(bv[::-1]); zbm('pod',bm,'rec_'+kol,'drobne',gl=True)")
i=s.index("def szczotka(p,"); j=s.index("def zluk("); s=s[:i]+"""def szczotka(p,rot=0,d=.19,kol='drewno_u',stoi=False): szczotka_wl(p,rot,d,kol)
def szczotka_u(p,rot=0,tilt=0): narzedzie(nr('pudlowka'),1,Matrix.Translation((p[0],p[1],p[2]+.016))@Matrix.Rotation(rot+math.pi,4,'Z'))
"""+s[j:]
z("pud((X0,-1.2,0),(X0+.045,-.2,2.12),'drzwi'","miotla_i_szufelka()\npud((X0,-1.2,0),(X0+.045,-.2,2.12),'drzwi'")
# lustro osobno
z("pud((1.0,Y0+.01,.95),(3.4,Y0+.035,2.15),'lustro','meble',.003);","plasz((1.0,Y0+.035,.95),(3.4,Y0+.035,.95),(3.4,Y0+.035,2.15),(1.0,Y0+.035,2.15),'lustro','dyn_lustro');")
# zlew: sluchawka osobno, waz robi czesc D
i=s.index("hx=bx+.27\n"); j=s.index("rx=ZX1-.15;"); s=s[:i]+"hx=bx+.27\nsluchawka(hx,yb)\n"+s[j:]
# kratownica rzeczy na regale lewym
z("tocz(zaokr([(.018,0),(.055,0),(.055,.22),(.018,.22)],.004),'papier',(.12,5.20,.90));","with R('papier_rolka','rolka',uklad((.12,5.20,1.01),(0,-1,0),(-1,0,0)),.3,nazwa='papier',chwyt='piesc'): tocz(zaokr([(.018,0),(.055,0),(.055,.22),(.018,.22),(.018,0)],.004),'papier',(.12,5.20,.90))\n")
z("def koszyk(x0,y0,x1,y1,z,h,mt,uch=False,gr=.005,G='meble'):\n","def koszyk(x0,y0,x1,y1,z,h,mt,uch=False,gr=.005,G='meble'):\n    kk=lambda a,b:[tuple(((a[i],b[i])[(q>>i)&1]-c[i]) for i in range(3)) for q in range(8)]\n    c=((x0+x1)/2,(y0+y1)/2,z+h*.8); e=.007\n    with R(nr('koszyk'),'koszyk',uklad(c,(1,0,0),(0,0,1)),.35+(x1-x0)*(y1-y0)*3,nazwa='koszyk',chwyt='oburacz',rece=(((x0-x1)/2,0,h*.2),((x1-x0)/2,0,h*.2)),bryly=[kk((x0,y0,z),(x1,y1,z+e)),kk((x0,y0,z),(x0+e,y1,z+h)),kk((x1-e,y0,z),(x1,y1,z+h)),kk((x0,y0,z),(x1,y0+e,z+h)),kk((x0,y1-e,z),(x1,y1,z+h))]): koszyk_(x0,y0,x1,y1,z,h,mt,uch,gr,G)\ndef koszyk_(x0,y0,x1,y1,z,h,mt,uch=False,gr=.005,G='meble'):\n")
i=s.index("for i in range(6): x,y=rng.uniform(-.05,.15)"); j=s.index("recznik(.36,5.05,.14"); s=s[:i]+"for i in range(6): szczotka_mala((-.055+.042*i,4.93+.09*(i%2)*1.6+.02,.53),.12*(1 if i<3 else -1),['czarny','drewno_u','szary'][i%3])\n"+s[j:]
# kosz na smieci
i=s.index("tocz(zaokr([(.0,.0),(.165,.0),(.165,.03)"); j=s.index("regal(3.12,4.58"); s=s[:i]+"kosz_smieci()\n"+s[j:]
# suszarki, sciana
i=s.index("def suszarka(p,rot"); j=s.index("# stolik 2"); s=s[:i]+"suszarka_stojak()\nsloiki()\n"+s[j:]
z("pud((x0+w*.80,YS-.17,z),(x0+w*.97,YS-.09,z+.05),'drewno_u','drobne',.01,3); pud((x0+w*.805,YS-.165,z+.05),(x0+w*.965,YS-.095,z+.09),'wlosie','drobne',.003)","szczotka_wl((x0+w*.885,YS-.125,z),0,w*.17,'drewno_u',odw=True)")
i=s.index("def maszynka(p,mt="); j=s.index("a,b,zz=listwa(456"); s=s[:i]+s[j:]
i=s.index("for i,k in enumerate(('czarny','pl_fiolet'"); j=s.index("a,b,zz=listwa(612"); s=s[:i]+"maszynki_na_listwie(a,b,zz)\n"+s[j:]
i=s.index("u=suszarka((hx[0]+.04"); j=s.index("def szmata("); s=s[:i]+"suszarka_na_scianie(hx,zz)\n"+s[j:]
z("    zbm('sz',bm,'rec_'+kol,'drobne',gl=True)","    with R(nr('scierka'),'scierka',uklad((x,YW-.055,z-.10),(0,0,-1),(0,-1,0)),.22,narz=10,nazwa='scierka',chwyt='piesc',pud=(h*.48,w*.42,.022),pudc=(h*.5-.1,0,0),wisi=1): zbm('sz',bm,'rec_'+kol,'drobne',gl=True)")
i=s.index("for i in range(8):\n    x=a+(b-a)*(.10+.115*i)"); j=s.index("x,z=sc(395,157)"); s=s[:i]+"drobne_na_listwie(a,b,zz)\n"+s[j:]
z("pud((x-.10,YW-.05,z-.01),(x+.10,YW-.02,z+.04),'szary','drobne',.012,3); ","")
i=s.index("rura([(x+.03,YW-.04,z-.01)"); j=s.index("# sciagaczka"); s=s[:i]+"wieszak_lewy(x,z)\n"+s[j:]
i=s.index("x=5.92; rura("); j=s.index("# wozek przy"); s=s[:i]+"sciagaczka(5.92)\n"+s[j:]
i=s.index("for xx in(5.05,5.40):"); j=s.index("for i in range(5): butla('klik',['biel','grafit','czerwien'"); s=s[:i]+"wozek()\n"+s[j:]
z("(5.11+.06*i,5.22+.1*(i%2),.63)","(5.11+.06*i,5.22+.1*(i%2),.627)")
# roslina
z("px_,py_=8.02,4.98; tocz(","px_,py_=8.02,4.98; DON=R('donica','donica',uklad((px_,py_,.30),(-1,0,0),(0,0,1)),13.,nazwa='donica',chwyt='oburacz',rece=((0,-.19,.06),(0,.19,.06)),bryly=[[(r*math.cos(a),r*math.sin(a),zz-.30) for zz,r in((0,.13),(.40,.19)) for a in np.arange(12)*math.pi/6]]); DON.__enter__(); tocz(")
z("# ============ KLATKI ============","DON.__exit__()\n# ============ KLATKI ============")
# klatki: przod robia drzwiczki
z("        for y in(y0,y1): ln((x,y,.01),(x,y,h))\n        ln((x,y0,h),(x,y1,h))","        for y in(y0,y1): ln((x,y,.01),(x,y,h))\n        ln((x,y0,h),(x,y1,h))")
z("        if not otw or i<ny*.28: ln((x0,y,.01),(x0,y,h))\n","")
z("; ln((x0,y0,z),(x0,y1 if not otw else y0+(y1-y0)*.28,z),.0028)","\n    for z in(.01,h): ln((x0,y0,z),(x0,y1,z),.0028)")
i=s.index("    if otw:  "); j=s.index("    poducha(x0+.03,y0+.03"); s=s[:i]+s[j:]
i=s.index("rura([(tx0+.012,(ty0+ty1)/2+q[0],q[1])"); s=s[:i]+"DRZWICZKI()\n"+s[i:]
# lada: klawiatura, mysz, kubek, terminal, papiery, stolek
i=s.index("pud((4.50,-1.17,lz),(4.64"); j=s.index("# ============ KRATKI"); s=s[:i]+"na_ladzie(lz)\nkrzesla()\n"+s[j:]
z("pud((4.80,-1.22,lz+.10),(4.828,-.68,lz+.43),'czarny','drobne',.006,3); pud((4.828,-1.12,lz+.16),(4.85,-.78,lz+.36),'czarny','drobne',.01,3)","pud((4.80,-1.22,lz+.10),(4.828,-.68,lz+.43),'czarny','drobne',.006,3); pud((4.828,-1.12,lz+.16),(4.85,-.78,lz+.36),'czarny','drobne',.01,3)")
s=s.replace("\n butla('pompka','blekit',5","\nbutla('pompka','blekit',5")
z("            t=nt.nodes.new('ShaderNodeTexImage'); t.image=","            if d['tex']=='obrazy': p=A_+'tex/obrazy_kolor.png'\n            t=nt.nodes.new('ShaderNodeTexImage'); t.image=")
# reszta: zapis rzeczy, potem scalanie tylko statycznych
i=s.index("# ============ SCALANIE"); s=s[:i]+"eksport_ruchome()\nif 'ruchome' in sys.argv: sys.exit()\nulepszenia()\nGR['meble']+=GR.pop('drobne'); GR.pop('roslina',None); json.dump(kolizje(),open(A_+'kolizje.json','w'))\n"+s[i:]
z("GR['ulica'].visible_shadow=False","")
s=s.replace("json.dump(M,open(B+'materialy.json','w')); bpy.ops.wm.save_as_mainfile(filepath=B+'salon.blend')","json.dump(M,open(A_+'materialy.json','w')); bpy.ops.wm.save_as_mainfile(filepath=A_+'salon.blend')").replace("B+'pod_salon.png'","A_+'pod_salon.png'")
open('salon_a.py','w',encoding='utf8').write(s); print('ok',len(s))
