shader_type spatial;
render_mode cull_disabled,diffuse_lambert_wrap,specular_disabled;
uniform vec3 kolor=vec3(1.0); uniform vec3 jasn=vec3(1.0); uniform float niebo=2.2; uniform vec3 mgla=vec3(3.0,2.8,2.5); uniform float gest=0.022;
varying vec3 ws;
void vertex(){ vec3 p=(MODEL_MATRIX*vec4(VERTEX,1.0)).xyz; float w=TIME*1.3+p.x*0.8+p.z*0.6; VERTEX+=vec3(sin(w)+0.4*sin(w*2.7+p.y*3.0),0.3*sin(w*1.9+p.z*4.0),cos(w*0.9+p.y))*0.018*smoothstep(1.5,5.0,p.y); ws=p; }
void fragment(){
	vec2 u=UV*2.0-1.0; float d=max(abs(u.x+u.y),abs(u.x-u.y)); float e=length(u)-0.72; if(e>0.0) discard;
	float f=1.0-exp(-max(0.0,length(ws-CAMERA_POSITION_WORLD)-3.0)*gest); vec3 al=COLOR.rgb*kolor*(0.85+0.3*smoothstep(0.08,0.0,abs(u.x-u.y)));
	ALBEDO=al*(1.0-f); BACKLIGHT=al*vec3(1.1,1.0,0.35)*0.8; ROUGHNESS=0.8; IRRADIANCE=vec4(jasn*niebo*(0.7+0.3*normalize((INV_VIEW_MATRIX*vec4(NORMAL,0.0)).xyz).y),1.0); EMISSION=mgla*jasn*f;
}
