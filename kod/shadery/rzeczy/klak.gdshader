// Klak siersci: pasma zwrocone do kamery, ciete wg grubosci w pikselach (bez przezroczystosci)
shader_type spatial;
render_mode cull_disabled, skip_vertex_transform, diffuse_lambert_wrap, specular_schlick_ggx;
#include "res://shadery/rdzen/sonda.gdshaderinc"
uniform float grub=0.00055;
varying vec3 vP; varying vec3 vT; varying vec3 vN; varying vec3 vK; varying float vA;
void vertex(){
	mat3 B=mat3(MODEL_MATRIX); float pl=INSTANCE_CUSTOM.x; vec3 q=VERTEX,t=NORMAL; float f=mix(1.0,0.55,pl); q.y*=f; t.y*=f;
	vec3 P=(MODEL_MATRIX*vec4(q,1.0)).xyz; vec3 T=normalize(B*t); bool cien=PROJECTION_MATRIX[3][3]>0.5; vec3 kam=INV_VIEW_MATRIX[3].xyz; vec3 V=cien?INV_VIEW_MATRIX[2].xyz:normalize(kam-P);
	float px=cien?0.0:length(kam-P)*2.0/(abs(PROJECTION_MATRIX[1][1])*VIEWPORT_SIZE.y); float w=grub*(1.0-0.75*UV.y*UV.y)*(0.7+0.6*UV2.x); if(cien) w=0.0016;
	float w2=max(w,px*0.8); float zost=clamp(grub/max(grub,px*0.8)*1.35,0.42,1.0); if(cien) zost=0.5; if(UV2.y>zost) w2=0.0;
	P+=normalize(cross(T,V)+vec3(1e-5))*(UV.x-0.5)*w2; vP=P; vT=T; vN=normalize(B*vec3(q.x*0.55,0.55,q.z*0.55)); vA=smoothstep(-0.10,0.26,VERTEX.y);
	vK=COLOR.rgb*1.45*(0.72+0.62*UV2.x*UV2.x+0.20*UV.y); // 1.45: barwa ma byc taka jak siersc na zwierzaku (gra podaje Kolor*.62)
	 VERTEX=(VIEW_MATRIX*vec4(P,1.0)).xyz; NORMAL=normalize(mat3(VIEW_MATRIX)*vN);
}
void fragment(){
	vec3 V=normalize(INV_VIEW_MATRIX[3].xyz-vP),T=normalize(vT); vec3 N=normalize(mix(normalize(vN),vec3(0,1,0),0.4)+(V-T*dot(T,V))*0.5); float ao=mix(0.70,1.12,vA);
	NORMAL=normalize(mat3(VIEW_MATRIX)*N); ALBEDO=clamp(mix(vK*vK*0.45+vK*0.62,vK,vA),0.0,0.92); ROUGHNESS=0.55; SPECULAR=0.18; AO=ao; AO_LIGHT_AFFECT=0.5; IRRADIANCE=vec4(sonda(vP,N)*ao,1.0);
}
