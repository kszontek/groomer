shader_type spatial;
render_mode blend_mix,depth_draw_opaque,cull_back,diffuse_burley,specular_schlick_ggx;
// Rzeczy ruchome salonu: slonce na zywo + swiatlo posrednie z sond + odbicia (ReflectionProbe/SSR)
#include "res://shadery/rdzen/sonda.gdshaderinc"
#include "res://shadery/salon/wsp.gdshaderinc"
uniform float mokre=0.0; uniform float przezr=0.8;
varying vec3 ws; varying vec3 wn;
void vertex(){ ws=(MODEL_MATRIX*vec4(VERTEX,1.0)).xyz; wn=normalize(mat3(MODEL_MATRIX)*NORMAL); }
void fragment(){
	vec3 N=normalize(NORMAL); if(!FRONT_FACING) N=normalize(NORMAL); vec3 al=kolor; float r=szorst,ao=1.0;
	if(jest_k) al*=texture(tk,UV).rgb;
	if(jest_a){ vec3 q=texture(ta,UV).rgb; ao=q.r; r*=q.g; }
	vec3 n2=jest_n?norm_mapy(VERTEX,N,UV,sila_n):N; NORMAL=n2; vec3 nw=normalize((INV_VIEW_MATRIX*vec4(n2,0.0)).xyz);
	al*=1.0-0.35*mokre*(1.0-metal); r=mix(r,min(r,0.12),mokre*0.85);
	ALBEDO=min(al,vec3(1.0)); ROUGHNESS=clamp(r,0.04,1.0); METALLIC=metal; SPECULAR=0.5;
	vec3 l=sonda(ws,nw); IRRADIANCE=vec4(l,1.0); AO=ao; AO_LIGHT_AFFECT=0.0; float f=pow(1.0-clamp(dot(n2,VIEW),0.0,1.0),4.0); ALPHA=mix(1.0-przezr,0.92,f);
}
