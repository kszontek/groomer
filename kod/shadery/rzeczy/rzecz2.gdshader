shader_type spatial;
render_mode cull_disabled, diffuse_burley, specular_schlick_ggx;
#include "res://shadery/rdzen/sonda.gdshaderinc"
uniform vec3 kol = vec3(1.0);
uniform sampler2D tk : source_color, hint_default_white, filter_linear_mipmap_anisotropic, repeat_enable;
uniform float ro = 0.5; uniform float me = 0.0; uniform float ziarno = 1.0; uniform float spec = 0.5; uniform float puch = 0.0;
varying vec3 vP; varying vec3 vL; varying float vA;
float h3(vec3 p){ p = fract(p*vec3(0.1031,0.1030,0.0973)); p += dot(p,p.yxz+33.33); return fract((p.x+p.y)*p.z); }
float sz(vec3 p){ vec3 i=floor(p),f=fract(p); f=f*f*(3.0-2.0*f); return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z); }
void vertex(){ vP=(MODEL_MATRIX*vec4(VERTEX,1.0)).xyz; vL=VERTEX; vA=COLOR.r; }
void fragment(){
	vec3 N=normalize(NORMAL), NS=normalize((INV_VIEW_MATRIX*vec4(N,0.0)).xyz);
	float d=length(VERTEX), bl=smoothstep(2.5,0.6,d)*ziarno;
	float n1=sz(vL*46.0), n2=sz(vL*vec3(900.0,260.0,900.0));
	float r=ro+((n1-0.5)*0.16+(n2-0.5)*0.12*bl)*(0.35+ro);
	vec3 a=kol*texture(tk,UV).rgb*(1.0-0.06*bl*n2);
	ALBEDO=a; ROUGHNESS=clamp(r,0.11,1.0); METALLIC=me; SPECULAR=spec;
	float ao=mix(0.15,1.0,vA); AO=ao; AO_LIGHT_AFFECT=0.35;
	IRRADIANCE=vec4(sonda(vP,NS),1.0);
	float f=pow(1.0-clamp(dot(N,VIEW),0.0,1.0),2.5);
	if(puch>0.0) ALBEDO=mix(a,min(a*1.6+0.02,vec3(1.0)),f*puch);
	{ float bs=1.0/(1.0+1.8*max(0.0,dot(ALBEDO,vec3(0.3,0.6,0.1))-0.34)*(1.0-METALLIC)); ALBEDO*=bs; IRRADIANCE.rgb/=bs; } // jasne tworzywo w sloncu nie wypala sie
}
