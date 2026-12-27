shader_type spatial;
// Przezroczysta butelka z plynem: zalamanie obrazu za nia, zabarwienie zalezne od grubosci, poziom plynu (poziom = wysokosc w swiecie)
render_mode cull_back, specular_schlick_ggx, depth_draw_always;
#include "res://shadery/rdzen/sonda.gdshaderinc"
uniform vec3 kol = vec3(0.1,0.5,0.86); uniform float ro=0.08; instance uniform float poziom : instance_index(0) = 9.0;
uniform sampler2D ekran : hint_screen_texture, repeat_disable, filter_linear_mipmap;
varying vec3 vP; varying float vA;
void vertex(){ vP=(MODEL_MATRIX*vec4(VERTEX,1.0)).xyz; vA=COLOR.r; }
void fragment(){
	vec3 N=normalize(NORMAL), NS=normalize((INV_VIEW_MATRIX*vec4(N,0.0)).xyz); float nv=clamp(dot(N,VIEW),0.0,1.0);
	float pl=smoothstep(0.0012,-0.0012,vP.y-poziom); float br=exp(-pow((vP.y-poziom)*420.0,2.0));
	vec2 u=SCREEN_UV-N.xy*vec2(0.035,-0.035)*(1.0-nv*0.5)*(0.25+pl)/max(0.35,-VERTEX.z);
	vec3 t=textureLod(ekran,u,0.6+pl*1.2).rgb; float g=mix(1.6,0.9,nv);
	vec3 ab=pow(max(kol,vec3(0.02)),vec3(g*0.8)); vec3 c=mix(t*vec3(0.86,0.90,0.92),t*ab*0.9+ab*sonda(vP,NS)*0.30,pl); c=mix(c,c*0.55+0.08,br*0.6);
	ALBEDO=vec3(0.0); ROUGHNESS=max(ro,0.11); SPECULAR=0.5; EMISSION=c*mix(0.35,1.0,vA);
	IRRADIANCE=vec4(0.0,0.0,0.0,1.0);
}
