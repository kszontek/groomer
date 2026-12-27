R='D:/gra/groomer_prace/C/'
s=open(R+'shadery/ludzie/wlosy.gdshader',encoding='utf-8').read()
def z(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
c=s[s.index('#include'):]; s=c
z("varying float vp;","varying float vp; varying float vk;")
z("	float px = orto","	float px = orto"); i=s.index("	// dalej od kamery"); j=s.index("	VERTEX = Pv")
s=s[:i]+"""#ifdef ALFA
	w = szer * (0.6 + 0.8 * A.w) * mix(1.0, 0.45, t * t); float w2 = max(w, px * 1.15); vk = clamp(w / w2 * 1.35, 0.0, 1.0); w = w2; if (ile < los) Pv = vec3(0.0, 0.0, 1e4);
#else
	// dalej od kamery mniej, za to grubszych wlosow
	float kr = clamp(szer / max(px * 0.45, 1e-6), 0.22, 1.0) * ile; w /= max(pow(kr, 0.9), 0.05); w = max(w, px * 0.75); if (los > kr) Pv = vec3(0.0, 0.0, 1e4); vk = 1.0;
#endif
"""+s[j:]
z("ALBEDO = k; NORMAL","""// kosmyki o nieco innym odcieniu; polysk rozbity miedzy wlosami
	k *= mix(vec3(0.80, 0.78, 0.76), vec3(1.24, 1.20, 1.14), va.z); T = normalize(T + N * (fract(va.w * 17.31 + va.z * 5.7) - 0.5) * 0.30);
#ifdef ALFA
	float e = smoothstep(0.0, 0.35, 0.5 - abs(vp)); ALPHA = clamp(vk * mix(0.55, 1.0, e) * krycie * smoothstep(0.0, nasada, t) * mix(1.0, smoothstep(1.0, 0.55, t), koniec), 0.0, 1.0);
#endif
	ALBEDO = k; NORMAL""")
z("uniform float polysk = 1.0;","uniform float polysk = 1.0; uniform float nasada = 0.15; uniform float koniec = 0.0; uniform float krycie = 1.0;")
z("SPECULAR = 0.35 * polysk","SPECULAR = 0.20 * polysk"); z("70.0) * 0.040 * PI","44.0) * 0.020 * PI"); z("16.0) * ALBEDO * 0.75","11.0) * ALBEDO * 0.62")
open(R+'shadery/ludzie/wlosy_wsp.gdshaderinc','w',encoding='utf-8').write(s)
open(R+'shadery/ludzie/wlosy.gdshader','w').write('// Wlosy z pasm: MultiMesh (instancja = wlos), punkty w teksturze, wstazka ustawiana do kamery\nshader_type spatial;\nrender_mode cull_disabled, skip_vertex_transform, diffuse_lambert, specular_schlick_ggx;\n#include "wlosy_wsp.gdshaderinc"\n')
open(R+'shadery/ludzie/wlosy_alfa.gdshader','w').write('// Cienkie, rzadkie wlosy (linia czola, meszek, pasma przy twarzy): prawdziwe krycie zamiast progow\nshader_type spatial;\nrender_mode cull_disabled, skip_vertex_transform, blend_mix, depth_draw_never, shadows_disabled, diffuse_lambert, specular_schlick_ggx;\n#define ALFA\n#include "wlosy_wsp.gdshaderinc"\n')
s=open(R+'shadery/ludzie/wlosy_alfa.gdshader').read().replace(', shadows_disabled',''); open(R+'shadery/ludzie/wlosy_alfa.gdshader','w').write(s)
open(R+'shadery/ludzie/wlosek.gdshader','w',encoding='utf-8').write('''// Brwi i rzesy: os wloska z siatki (NORMAL = styczna, COLOR.r = promien/0.2 mm, COLOR.g = los), szerokosc w pikselach z zanikiem krycia
shader_type spatial;
render_mode cull_disabled, blend_mix, depth_draw_never, diffuse_lambert, specular_schlick_ggx, skip_vertex_transform;
#include "res://shadery/rdzen/sonda.gdshaderinc"
uniform vec3 kol = vec3(0.03); uniform float krycie = 1.0; uniform float miekkosc = 1.0;
varying vec2 u; varying float vk; varying float lo; varying vec3 sw;
void vertex(){
	vec3 P = (MODELVIEW_MATRIX * vec4(VERTEX, 1.0)).xyz, T = normalize(mat3(MODELVIEW_MATRIX) * NORMAL); bool orto = PROJECTION_MATRIX[3][3] > 0.5; vec3 V = orto ? vec3(0.0, 0.0, 1.0) : normalize(-P);
	float px = orto ? 0.0 : -P.z * 2.0 / (PROJECTION_MATRIX[1][1] * VIEWPORT_SIZE.y); float w = COLOR.r * 0.0004, w2 = max(w, px * 1.2); vk = clamp(w / w2 * 1.25, 0.0, 1.0); u = UV; lo = COLOR.g;
	sw = (INV_VIEW_MATRIX * vec4(P, 1.0)).xyz; VERTEX = P + normalize(cross(T, V) + 1e-6) * (UV.x - 0.5) * w2 + V * 0.0004; NORMAL = normalize(V + vec3(0.0, 0.25, 0.0));
}
void fragment(){ float e = smoothstep(0.0, 0.4, 0.5 - abs(u.x - 0.5)); vec3 wn = normalize((INV_VIEW_MATRIX * vec4(NORMAL, 0.0)).xyz); ALBEDO = kol * (0.75 + 0.55 * lo); ROUGHNESS = 0.6; SPECULAR = 0.2; ALPHA = vk * mix(0.5, 1.0, e) * krycie * smoothstep(0.0, 0.12, u.y) * mix(1.0, smoothstep(1.0, 0.45, u.y), miekkosc); IRRADIANCE = vec4(sonda(sw, wn), 1.0); }
''')
s=open(R+'shadery/ludzie/oko.gdshader',encoding='utf-8').read()
z("(1.0 - 0.72 * g) * (1.0 - 0.32 * d) * (1.0 - 0.45 * b)","(1.0 - 0.50 * g) * (1.0 - 0.20 * d) * (1.0 - 0.34 * b)"); z("b * 0.8 + d * 0.4) * 0.88","b * 0.55 + d * 0.25)")
z("AO = 1.0;","AO = 1.0;\n	// odblask okna: miekki prostokat z gory z boku (rogowka), jasnosc z otoczenia\n	vec3 Rf = reflect(-VIEW, normalize(NORMAL)); vec2 o = Rf.xy - vec2(-0.30, 0.42); float okno = smoothstep(0.13, 0.09, abs(o.x)) * smoothstep(0.17, 0.12, abs(o.y)) * smoothstep(0.012, 0.03, abs(o.x + 0.01)); EMISSION = sonda(sw, vec3(0.0, 0.6, 0.8)) * okno * 0.85 * (1.0 - 0.7 * g);")
open(R+'shadery/ludzie/oko.gdshader','w',encoding='utf-8').write(s)
s=open(R+'src/Ludzie/CzDane.cs',encoding='utf-8').read(); i=s.index('			case "rzesa": case "brew":'); j=s.index('			case "lza":')
s=s[:i]+'			case "rzesa": m.Shader=Sh("wlosek"); P("kol",new Vector3(.020f,.014f,.011f)+W*.15f); P("krycie",.95f); P("miekkosc",.6f); m.RenderPriority=3; break;\n			case "brew": m.Shader=Sh("wlosek"); P("kol",W*(Ciemna?.9f:1.25f)+Vector3.One*.006f); P("krycie",Mezczyzna?.85f:.72f); m.RenderPriority=2; break;\n'+s[j:]
z("var dn=NormMorf(V,N,dv,ix);","var dn=s.M is \"rzesa\" or \"brew\"?new Vector3[n]:NormMorf(V,N,dv,ix);")
z('var m=new ShaderMaterial{Shader=Sh("wlosy")};','bool al=!cien&&w.Alfa; var m=new ShaderMaterial{Shader=Sh(al?"wlosy_alfa":"wlosy"),RenderPriority=al?1:0}; if(al){ m.SetShaderParameter("nasada",w.Typ=="linia"?.20f:.25f); m.SetShaderParameter("koniec",w.Typ=="linia"?0f:1f); m.SetShaderParameter("krycie",w.Typ=="meszek"?.75f:1f); }')
z("public float DolZ; }","public float DolZ; public bool Alfa=>Typ is \"linia\" or \"meszek\" or \"pasmo\"; }")
open(R+'src/Ludzie/CzDane.cs','w',encoding='utf-8').write(s)
s=open(R+'src/Ludzie/Czlowiek.cs',encoding='utf-8').read()
z("usm+=(Og(Usmiech,-1,1)-usm)*ku(4.5f);","{ float u0=Og(Usmiech,-1,1); u0+=.20f*Og(1-MathF.Abs(u0)*1.3f,0,1)*Gl(-.35f,-.05f,u0); usm+=(u0-usm)*ku(4.5f); }")
open(R+'src/Ludzie/Czlowiek.cs','w',encoding='utf-8').write(s)
