shader_type spatial;
render_mode cull_disabled, diffuse_burley, world_vertex_coords;
#include "res://shadery/rdzen/sonda.gdshaderinc"
uniform sampler2D pkt : filter_nearest, repeat_disable; uniform int ile=20; uniform float r=0.004; uniform vec3 kol=vec3(0.02); uniform float ro=0.5; uniform float me=0.0; uniform float spr=0.0; uniform float zwoje=0.0; uniform float zeb=0.0; uniform float plaska=0.0;
varying vec3 vP; varying vec3 vN; varying float vS;
vec3 P(int i){ return texelFetch(pkt,ivec2(clamp(i,0,ile),0),0).xyz; }
vec3 krz(float x,out vec3 t){ int i=min(int(x),ile-1); float f=x-float(i); vec3 a=P(i-1),b=P(i),c=P(i+1),d=P(i+2); if(i==0) a=2.0*b-c; if(i==ile-1) d=2.0*c-b; vec3 q1=c-a,q2=2.0*a-5.0*b+4.0*c-d,q3=3.0*b-a-3.0*c+d; t=normalize(q1+2.0*q2*f+3.0*q3*f*f+vec3(1e-6)); return 0.5*(2.0*b+q1*f+q2*f*f+q3*f*f*f); }
void rama(vec3 t,out vec3 u,out vec3 w){ vec3 z=abs(t.y)<0.93?vec3(0,1,0):vec3(1,0,0); u=normalize(z-t*dot(z,t)); w=cross(t,u); }
void vertex(){
	float x=UV.x*float(ile),a=UV.y*TAU; vec3 t,u,w; vec3 c=krz(x,t); rama(t,u,w);
	if(spr>0.0){ float k=smoothstep(0.0,0.05,UV.x)*smoothstep(1.0,0.95,UV.x); float h=UV.x*zwoje*TAU; vec3 os=cos(h)*u+sin(h)*w; float R=spr*k; float dl=length(P(1)-P(0))*float(ile); vec3 t2=normalize(t*dl+(-sin(h)*u+cos(h)*w)*R*zwoje*TAU); c+=os*R; t=t2; u=normalize(os-t*dot(os,t)); w=cross(t,u); }
	float rr=r; vS=UV.x*zeb; if(zeb>0.0) rr*=0.90+0.10*cos(vS*TAU);
	vec3 n=cos(a)*u+sin(a)*w; vec3 q=n*rr; if(plaska>0.0){ q=(cos(a)*u*0.22+sin(a)*w)*rr; n=normalize(cos(a)*u*4.0+sin(a)*w); }
	VERTEX=c+q; NORMAL=n; vP=VERTEX; vN=n; vS=UV.x*zeb;
}
void fragment(){
	vec3 N=normalize(NORMAL); float ao=1.0; if(zeb>0.0) ao=0.35+0.65*smoothstep(-0.9,0.4,cos(vS*TAU));
	ALBEDO=kol; ROUGHNESS=ro; METALLIC=me; AO=ao; AO_LIGHT_AFFECT=0.5; IRRADIANCE=vec4(sonda(vP,normalize(vN)),1.0);
}
