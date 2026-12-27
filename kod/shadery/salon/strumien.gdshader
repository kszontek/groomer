shader_type spatial;
render_mode blend_mix,depth_draw_never,cull_disabled,specular_schlick_ggx;
uniform float ile=0.0; uniform float cieplo=0.5;
varying vec3 wn;
void vertex(){ float t=1.0-UV.y; float f=TIME*9.0; float s=1.0-0.35*t; VERTEX.xz*=s*(0.6+0.4*ile)*(1.0+0.14*sin(VERTEX.y*70.0+f*7.0+UV.x*12.6)*t+0.10*sin(VERTEX.y*133.0+f*11.0-UV.x*25.0)*t); }
void fragment(){
	float g=sin(UV.x*50.0+UV.y*18.0+TIME*22.0)*0.5+sin(UV.x*31.0-UV.y*41.0+TIME*31.0)*0.5; NORMAL=normalize(NORMAL+vec3(g*0.22,g*0.14,0.0)); float f=pow(1.0-abs(dot(NORMAL,VIEW)),2.0);
	ALBEDO=vec3(0.85,0.93,0.96); ROUGHNESS=0.05; SPECULAR=0.7; IRRADIANCE=vec4(vec3(0.9),1.0); ALPHA=ile*(0.10+0.55*f+0.18*smoothstep(0.5,1.0,g)); }
