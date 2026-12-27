// Mokry slad lapy: przyciemnia i wygladza podloge, wysycha
shader_type spatial;
render_mode depth_draw_never, shadows_disabled, blend_mix;
#include "res://shadery/rdzen/sonda.gdshaderinc"
varying float vA; varying vec3 vP;
void vertex(){ vA=INSTANCE_CUSTOM.x; vP=(MODEL_MATRIX*vec4(VERTEX,1.0)).xyz; }
float el(vec2 p,vec2 c,vec2 r,float o){ p-=c; float s=sin(o),k=cos(o); p=vec2(k*p.x-s*p.y,s*p.x+k*p.y)/r; return length(p); }
void fragment(){ vec2 p=UV*2.0-1.0; p=p.yx*vec2(1.0,-1.0); float d=el(p,vec2(0.0,-0.30),vec2(0.40,0.32),0.0)-0.10*smoothstep(0.0,0.4,abs(p.x))*step(p.y,-0.4); d=min(d,el(p,vec2(-0.58,0.10),vec2(0.16,0.24),0.35)); d=min(d,el(p,vec2(-0.22,0.46),vec2(0.17,0.26),0.10)); d=min(d,el(p,vec2(0.22,0.46),vec2(0.17,0.26),-0.10)); d=min(d,el(p,vec2(0.58,0.10),vec2(0.16,0.24),-0.35)); float brzeg=mix(0.55,0.95,vA); float a=smoothstep(brzeg+0.12,brzeg-0.10,d)*vA; ALBEDO=vec3(0.02,0.018,0.015); ROUGHNESS=0.12; SPECULAR=0.5; IRRADIANCE=vec4(sonda(vP,vec3(0,1,0)),1.0); ALPHA=a*0.42; }
