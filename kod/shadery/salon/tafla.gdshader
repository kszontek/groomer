shader_type spatial;
render_mode blend_mix,depth_draw_never,cull_back,specular_schlick_ggx;
// Woda na dnie wanny: kregi od strumienia, splyw do odplywu
uniform float ile=0.0; uniform vec2 pada=vec2(1.81,-5.40); varying vec3 ws;
float fala(vec2 p){ float d=length(p-pada); return ile*(sin(d*95.0-TIME*26.0)*exp(-d*5.0)*0.9+0.35*sin(p.x*37.0+TIME*5.0+2.0*sin(p.y*23.0+TIME*3.0))+0.3*sin(p.y*51.0-TIME*6.0+2.0*sin(p.x*29.0))); }
void vertex(){ ws=(MODEL_MATRIX*vec4(VERTEX,1.0)).xyz; }
void fragment(){ vec2 p=ws.xz; float e=0.004; vec2 g=vec2(fala(p+vec2(e,0))-fala(p-vec2(e,0)),fala(p+vec2(0,e))-fala(p-vec2(0,e)))/(2.0*e)*0.0035; NORMAL=normalize((VIEW_MATRIX*vec4(normalize(vec3(-g.x,1.0,-g.y)),0.0)).xyz);
	float f=0.03+0.97*pow(1.0-clamp(dot(NORMAL,VIEW),0.0,1.0),5.0); float pi=smoothstep(0.16,0.02,length(p-pada))*ile; ALBEDO=mix(vec3(0.55,0.62,0.64),vec3(0.95),pi); ROUGHNESS=0.03; SPECULAR=0.6; IRRADIANCE=vec4(vec3(0.7),1.0); ALPHA=clamp(smoothstep(0.02,0.4,ile)*(0.12+f*0.8+pi*0.45),0.0,1.0); }
