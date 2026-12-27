exec(open('D:/gra/groomer_prace/C/blender/latki.py',encoding='utf-8').read().split('# ---- baza')[0])
R='D:/gra/groomer_prace/C/'
def pl(p,*par):
    s=open(R+p,encoding='utf-8').read()
    for a,b in par: assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
    open(R+p,'w',encoding='utf-8').write(s)
pl('shadery/ludzie/wlosy_wsp.gdshaderinc',("	float w = szer *","	float dl = length(b - a) / float(min(k + 1, kp - 1) - max(k - 1, 0)) * float(kp - 1); vm = t * dl;\n	float w = szer *"),("smoothstep(0.0, 0.13, t));","smoothstep(0.0, 0.010, vm));"),("varying float vk;","varying float vk; varying float vm;"),("smoothstep(0.0, nasada, t)","smoothstep(0.0, nasada, vm)"),("uniform float nasada = 0.15;","uniform float nasada = 0.014;"),("smoothstep(0.0, 0.10, t)","smoothstep(0.0, 0.010, vm)"))
pl('src/Ludzie/CzDane.cs',('w.Typ=="linia"?.20f:.25f','w.Typ=="linia"?.016f:w.Typ=="broda"?.003f:.010f'),('new Color(.72f,.50f,.47f)','new Color(.66f,.49f,.45f)'))
pl('shadery/ludzie/skora.gdshader',("smoothstep(0.12, 0.65, ao);","smoothstep(0.12, 0.65, ao) * (1.0 - 0.85 * sk);"),("float ao = clamp(vao, 0.0, 1.0);","float ao = mix(clamp(vao, 0.0, 1.0), 1.0, 0.22);"))
pl('shadery/ludzie/oko.gdshader',("b * 0.55 + d * 0.25)","b * 0.35 + d * 0.15)"))
zm('tekstury_ludzi.py',("b=np.clip(g*.40+a*.60,0,1)*1.22","b=np.clip(g*.35+a*.65,0,1)*(1.5 if 'brown' in p else .80); rr_=np.hypot(x,y)[...,None]"),
("*okol*(.80-.35*st)","*okol*(.92-.35*st)"),("np.array([1.10,.93,.90])","(np.array([1.10,.93,.90]) if D['plec'] else np.array([1.10,.80,.79])*.97)"),("(usta*(.22 if not ciem else .1))","(usta*((.22 if D['plec'] else .60) if not ciem else .1))"),
("    # piegi i pieprzyki\n","    if not D['plec']:                                    # naturalny cien nasady rzes\n        e_=np.sqrt(((ax-.305)/.120)**2+((y-7.283)/np.where(y>7.283,.046,.040))**2); li=pr*np.exp(-((e_-1.06)/.11)**2)*np.where(y>7.283,1,.35)*(1-.5*st); a=a*(1-li[...,None]*np.array([.30,.33,.33]))\n    # piegi i pieprzyki\n"))
zm('ludzie_wlosy.py',(".18*np.sin(tt*6+fz[:,None])",".05*np.sin(tt*6+fz[:,None])"))
s=open(D+'obsada_groomer.py',encoding='utf-8').read(); s=s.replace("oczy='brownlight',brwi='eyebrow004',blisko","oczy='brown',brwi='eyebrow004',blisko"); open(D+'obsada_groomer.py','w',encoding='utf-8').write(s)
