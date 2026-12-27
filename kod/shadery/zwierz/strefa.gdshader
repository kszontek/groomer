shader_type spatial; render_mode unshaded, blend_mix, depth_draw_never, shadows_disabled, fog_disabled;
#include "res://shadery/zwierz/kosc.gdshaderinc"
uniform vec3 sc; uniform vec3 sa=vec3(1,0,0); uniform vec3 sb=vec3(0,1,0); uniform vec3 sr=vec3(.1); uniform float moc=0.;
varying vec3 vR;
void vertex(){ vR=VERTEX; skora(VERTEX,NORMAL,CUSTOM0,CUSTOM1); vec3 o=(inverse(MODELVIEW_MATRIX)*vec4(0,0,0,1)).xyz-VERTEX; VERTEX+=normalize(o)*.03; }
void fragment(){
	vec3 d=vR-sc,e=cross(sa,sb); vec3 q=vec3(dot(d,sa)/sr.x,dot(d,sb)/sr.y,dot(d,e)/sr.z); float f=pow(pow(abs(q.x),4.)+pow(abs(q.y),4.)+pow(abs(q.z),4.),.25); if(f>1.12) discard;
	float w=fwidth(f)+1e-5,li=smoothstep(1.5*w,.5*w,abs(f-1.)),h=dot(d,sa)*210.,hw=fwidth(h),kr=smoothstep(.75,1.,abs(sin(h)))*step(f,1.)*(1.-smoothstep(.8,2.,hw)),V=max(dot(NORMAL,VIEW),0.);
	ALPHA=clamp((li*.95+kr*.20+step(f,1.)*.12)*smoothstep(.02,.25,V)*moc,0.,1.); ALBEDO=vec3(1.7);
}
