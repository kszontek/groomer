// Mgielka, iskierki, serca: bez swiatel, dodawane z przemnozona alfa
shader_type spatial;
render_mode cull_disabled, skip_vertex_transform, depth_draw_never, shadows_disabled, unshaded, blend_premul_alpha;
#include "res://shadery/rdzen/sonda.gdshaderinc"
uniform sampler2D glebia : hint_depth_texture, repeat_disable, filter_nearest;
varying vec2 v; varying vec3 vP; varying flat vec4 vD; varying vec3 vL;
float h1(vec2 p){ return fract(sin(dot(p,vec2(127.1,311.7)))*43758.55); }
float sz(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.0-2.0*f); return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+1.0),f.x),f.y); }
void vertex(){ vec3 a=MODEL_MATRIX[1].xyz,d=MODEL_MATRIX[2].xyz,P=MODEL_MATRIX[3].xyz; vD=vec4(d.x,a.y,d.y,a.x); vec3 X=INV_VIEW_MATRIX[0].xyz,Y=INV_VIEW_MATRIX[1].xyz; vec2 q=VERTEX.xy*2.0; v=q; float o=d.x>3.5?sin(TIME*3.0+d.y*9.0)*0.18:a.z; float c=cos(o),s=sin(o); q=vec2(c*q.x-s*q.y,s*q.x+c*q.y); vL=sonda(P,vec3(0,1,0)); P+=(X*q.x+Y*q.y)*a.x; vP=P; VERTEX=(VIEW_MATRIX*vec4(P,1.0)).xyz; NORMAL=vec3(0,0,1); }
void fragment(){
	float r=length(v),t=vD.x,al=vD.y; vec3 c=vec3(0.0); float a=0.0;
	if(t<2.5){ float n=sz(v*1.7+vD.z*50.0+TIME*0.4)*0.65+sz(v*4.0+vD.z*20.0-TIME*0.3)*0.35; a=pow(max(0.0,1.0-r),1.5)*(0.2+n)*0.30; float dz=texture(glebia,SCREEN_UV).r; vec4 q=INV_PROJECTION_MATRIX*vec4(SCREEN_UV*2.0-1.0,dz,1.0); a*=clamp((VERTEX.z-q.z/q.w)/(vD.w*0.6+0.004),0.0,1.0); c=vec3(0.96,0.98,1.0)*vL*0.95; }
	else if(t<3.5){ float q=max(0.0,1.0-r); float s=pow(q,2.0)*(0.012/(abs(v.x*v.y)+0.012))+pow(q,8.0)*2.0; ALBEDO=vec3(1.0,0.90,0.62)*s*1.6*al; ALPHA=0.0; c=vec3(-1.0); }
	else { vec2 p=v*1.18; p.y=p.y*1.05+0.28; p.x=abs(p.x); float d; if(p.y+p.x>1.0) d=length(p-vec2(0.25,0.75))-0.35355; else { vec2 k=p-vec2(0.0,1.0); float m=max(p.x+p.y,0.0)*0.5; vec2 l=p-m; d=sqrt(min(dot(k,k),dot(l,l)))*sign(p.x-p.y); } float w=fwidth(d); a=1.0-smoothstep(-w,w,d); float h=clamp(-d*3.0,0.0,1.0); c=mix(vec3(0.55,0.03,0.08),vec3(0.95,0.12,0.19),h)+vec3(0.6)*smoothstep(0.16,0.02,length(v-vec2(-0.34,0.36))); }
	if(c.x>=0.0){ a*=al; ALBEDO=c*a; ALPHA=a; }
}
