// Strugi prysznica: kazda dysza to pasek liczony balistycznie z historii polozen sluchawki (woda "ciagnie sie" za ruchem i rwie na krople)
shader_type spatial;
render_mode cull_disabled, skip_vertex_transform, depth_draw_never, shadows_disabled, specular_schlick_ggx;
#include "res://shadery/rdzen/sonda.gdshaderinc"
uniform sampler2D ekran : hint_screen_texture, repeat_disable, filter_linear_mipmap;
uniform vec4 poz[40]; uniform vec4 kier[40]; uniform vec4 bok[40]; uniform float v0=3.2; uniform float t0=0.0; uniform float t1=0.0; uniform float gr=0.00085; uniform float czas=0.0;
varying float vT; varying float vX; varying float vL; varying vec3 vB; varying vec3 vP; varying vec3 vK; varying float vA; varying flat float vR;
vec3 pt(float t,vec4 d){ float x=clamp(t*60.0,0.0,38.99); int i=int(x); float f=x-float(i); vec3 p=mix(poz[i].xyz,poz[i+1].xyz,f),k=normalize(mix(kier[i].xyz,kier[i+1].xyz,f)),b=mix(bok[i].xyz,bok[i+1].xyz,f); vec3 c=cross(k,b); vec3 o=b*d.x+c*d.y; vec3 u=normalize(k+o*1.5); return p+o+u*v0*(0.95+0.1*d.w)*t-vec3(0,4.9,0)*t*t; }
void vertex(){
	vec4 d=INSTANCE_CUSTOM; float te=min(d.z,t1); float t=mix(min(t0,te),te,UV.y); vec3 P=pt(t,d),Q=pt(t+0.004,d); vec3 T=normalize(Q-P); vec3 V=normalize(INV_VIEW_MATRIX[3].xyz-P); vec3 b=normalize(cross(T,V)); float e=(czas-t)*(190.0+60.0*d.w)+d.w*50.0; float kr=smoothstep(0.03,0.22,t);
	float px=length(INV_VIEW_MATRIX[3].xyz-P)*2.0/(abs(PROJECTION_MATRIX[1][1])*VIEWPORT_SIZE.y); float w=gr*(1.0+0.5*kr*sin(e*0.5)); float w2=max(w,px*0.55); vA=te<=t0?0.0:clamp(w/w2,0.0,1.0); P+=b*(UV.x-0.5)*2.0*w2; vX=UV.x*2.0-1.0; vT=t; vL=e; vB=b; vK=V; vP=P; vR=d.w; VERTEX=(VIEW_MATRIX*vec4(P,1.0)).xyz; NORMAL=vec3(0,0,1); if(te<=t0+0.0005) VERTEX=vec3(0,0,10);
}
void fragment(){
	float kr=smoothstep(0.05,0.30,vT); float s=0.5+0.5*sin(vL)*0.6+0.4*(0.5+0.5*sin(vL*0.37+vR*20.0))-0.2; float c=mix(1.0,smoothstep(0.18,0.55,s),kr); float z=sqrt(max(0.03,1.0-vX*vX)); mat3 Vm=mat3(VIEW_MATRIX); vec3 N=normalize(vB*vX+vK*z+vec3(0,0.25*cos(vL)*kr,0)); vec3 Nv=normalize(Vm*N);
	vec3 tlo=textureLod(ekran,clamp(SCREEN_UV-Nv.xy*vec2(0.03,-0.03),0.002,0.998),0.0).rgb; vec3 L=sonda(vP,vec3(0,1,0)); float bl=smoothstep(0.55,0.05,abs(vX+0.25)); ALBEDO=vec3(0.0); ROUGHNESS=0.13; SPECULAR=0.5; NORMAL=Nv; IRRADIANCE=vec4(0.0,0.0,0.0,1.0); EMISSION=tlo*0.88+L*(0.05+0.32*bl*(0.6+0.4*sin(vL*0.7))); ALPHA=vA*c*smoothstep(1.0,0.7,abs(vX))*0.95;
}
