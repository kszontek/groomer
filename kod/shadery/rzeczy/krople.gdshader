// Piana, krople, zel, banki: kwadraty do kamery. Macierz instancji: x=predkosc, y=(promien,alfa,obrot), z=(typ,los,-)
shader_type spatial;
render_mode cull_disabled, skip_vertex_transform, depth_draw_never, shadows_disabled, specular_schlick_ggx;
#include "res://shadery/rdzen/sonda.gdshaderinc"
uniform sampler2D ekran : hint_screen_texture, repeat_disable, filter_linear_mipmap;
varying vec2 v; varying vec3 vP; varying flat vec4 vD; varying vec3 vX; varying vec3 vY; varying float vS;
float h1(vec2 p){ return fract(sin(dot(p,vec2(127.1,311.7)))*43758.55); }
float sz(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.0-2.0*f); return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+1.0),f.x),f.y); }
vec2 kom(vec2 p){ vec2 i=floor(p),f=fract(p); float a=9.0,b=9.0; for(int y=-1;y<=1;y++) for(int x=-1;x<=1;x++){ vec2 g=vec2(float(x),float(y)); float d=length(g+vec2(h1(i+g),h1(i+g+17.0))-f); if(d<a){ b=a; a=d; } else b=min(b,d); } return vec2(a,b); }
void vertex(){
	vec3 vel=MODEL_MATRIX[0].xyz; vec3 a=MODEL_MATRIX[1].xyz,d=MODEL_MATRIX[2].xyz,P=MODEL_MATRIX[3].xyz; vD=vec4(d.x,a.y,d.y,a.x); vec3 X=INV_VIEW_MATRIX[0].xyz,Y=INV_VIEW_MATRIX[1].xyz,V=normalize(INV_VIEW_MATRIX[3].xyz-P); vec2 q=VERTEX.xy*2.0; v=q; vS=1.0;
	float r=a.x;
	if((d.x>0.5&&d.x<1.5)||d.x>5.5){ vec3 w=vel-V*dot(vel,V); float l=length(w); Y=l>0.05?w/l:Y; X=normalize(cross(Y,V)); vS=1.0+min(l*0.9,4.0); q.y*=vS; q.x*=1.0/sqrt(sqrt(vS)); float px=length(INV_VIEW_MATRIX[3].xyz-P)*2.0/(abs(PROJECTION_MATRIX[1][1])*VIEWPORT_SIZE.y); float r2=max(r,px*0.7); vD.y*=r/r2; r=r2; }
	else { float c=cos(a.z),s=sin(a.z); mat2 R=mat2(vec2(c,s),vec2(-s,c)); vec2 k=X.xy; vec3 X2=X*c+Y*s; Y=Y*c-X*s; X=X2; }
	P+=(X*q.x+Y*q.y)*r; vP=P; vX=X; vY=Y; VERTEX=(VIEW_MATRIX*vec4(P,1.0)).xyz; NORMAL=vec3(0,0,1);
}
void fragment(){
	float r=length(v); if(r>1.0) discard; float t=vD.x,al=vD.y; vec3 V=normalize(INV_VIEW_MATRIX[3].xyz-vP); mat3 Vm=mat3(VIEW_MATRIX); float z=sqrt(max(0.02,1.0-r*r)); vec3 N=normalize(vX*v.x+vY*v.y+V*z);
	if(t<0.5){ // piana: babelki w klebku
		float n=sz(v*2.4+vD.z*37.0)*0.6+sz(v*5.5+vD.z*91.0)*0.4; float a=smoothstep(0.98,0.70,r+(n-0.5)*0.55); if(a<0.02) discard; vec2 k=kom(v*4.2+vD.z*50.0); float br=smoothstep(0.0,0.16,k.y-k.x); vec2 k2=kom(v*9.0+vD.z*20.0); float br2=smoothstep(0.0,0.2,k2.y-k2.x);
		N=normalize(N+(vX*(sz(v*7.0+3.0)-0.5)+vY*(sz(v*7.0+9.0)-0.5))*0.5+vec3(0,0.35,0)); ALBEDO=vec3(0.93,0.95,0.965)*(0.80+0.12*br+0.08*br2); ROUGHNESS=0.35; SPECULAR=0.4; NORMAL=normalize(Vm*N); IRRADIANCE=vec4(sonda(vP,N)*(0.85+0.25*n),1.0); ALPHA=a*al*0.94; }
	else if(t<1.5){ // kropla wody
		vec3 Nv=normalize(Vm*N); ALBEDO=vec3(0.0); ROUGHNESS=0.13; SPECULAR=0.5; NORMAL=Nv; vec3 tlo=textureLod(ekran,clamp(SCREEN_UV-Nv.xy*0.035*vec2(1.0,-1.0),0.002,0.998),0.0).rgb; float f=pow(1.0-Nv.z*0.98,2.5); EMISSION=tlo*(1.0-0.25*f)+sonda(vP,vec3(0,1,0))*(0.10+0.35*f+0.45*smoothstep(0.30,0.05,length(v-vec2(-0.3,0.4)))); IRRADIANCE=vec4(0.0,0.0,0.0,1.0); ALPHA=al*smoothstep(1.0,0.80,r); }
	else if(t<5.5){ // banka mydlana
		vec3 Nv=normalize(Vm*N); float f=pow(r,3.0); vec3 ir=0.5+0.5*cos(6.283*(vec3(0.0,0.33,0.67)+r*1.5+v.y*0.5+vD.z+0.25*sz(v*2.0+TIME*0.4))); ALBEDO=vec3(0.0); ROUGHNESS=0.13; SPECULAR=0.6; NORMAL=Nv; vec3 L=sonda(vP,N); EMISSION=ir*f*L*0.9+L*0.10; IRRADIANCE=vec4(0.0,0.0,0.0,1.0); ALPHA=al*smoothstep(1.0,0.96,r)*(0.10+0.55*f+0.7*smoothstep(0.13,0.03,length(v-vec2(-0.40,0.46)))+0.4*smoothstep(0.09,0.02,length(v-vec2(0.45,-0.42)))); }
	else { vec3 Nv=normalize(Vm*N); ALBEDO=vec3(0.86,0.90,0.84); ROUGHNESS=0.12; SPECULAR=0.6; NORMAL=Nv; IRRADIANCE=vec4(sonda(vP,N)*1.05,1.0); ALPHA=al*smoothstep(1.0,0.85,r)*0.93; }
}
