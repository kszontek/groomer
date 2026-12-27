shader_type spatial;
render_mode blend_premul_alpha,depth_draw_never,cull_disabled,specular_schlick_ggx;
// Szyba: odbicie Fresnela (sondy odbic / slonce) + lekkie smugi i kurz
uniform vec3 jasn=vec3(1.0); varying vec3 ws; varying vec3 wn;
float h(vec2 p){ return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453); }
float n2(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.0-2.0*f); return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y); }
void vertex(){ ws=(MODEL_MATRIX*vec4(VERTEX,1.0)).xyz; wn=mat3(MODEL_MATRIX)*NORMAL; }
void fragment(){
	vec2 p=vec2(ws.z,ws.y); float sm=n2(p*vec2(1.3,0.5)+vec2(0.0,n2(p*3.0)))*n2(p*vec2(9.0,1.6)); float br=smoothstep(0.35,0.0,ws.y-0.58)*0.5;
	if(!FRONT_FACING) NORMAL=-NORMAL; float c=clamp(dot(NORMAL,VIEW),0.0,1.0); float f=0.05+0.95*pow(1.0-c,5.0);
	ALBEDO=vec3(0.0); METALLIC=0.0; SPECULAR=0.5; ROUGHNESS=0.03; float ds=(0.012+0.05*sm+0.05*br*n2(p*14.0)); ds*=0.4; ALPHA=clamp(f*0.7+ds*0.8,0.0,0.95); SPECULAR=0.7; IRRADIANCE=vec4(0.0,0.0,0.0,1.0); EMISSION=jasn*vec3(1.1,1.0,0.9)*ds;
}
