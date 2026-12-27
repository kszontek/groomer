shader_type spatial;
render_mode cull_disabled,diffuse_burley,specular_schlick_ggx;
#include "res://shadery/salon/wsp.gdshaderinc"
uniform vec3 jasn=vec3(1.0); uniform float niebo=2.2; uniform vec3 mgla=vec3(3.0,2.8,2.5); uniform float gest=0.022; uniform float alb=0.72; uniform bool wytnij=false; uniform float swieci=0.0; uniform float szyby=0.0; uniform float okna=0.0; uniform vec3 witr=vec3(0.0); uniform float dwor=0.0; /*widok z ulicy: odbicia w szybach domow*/
#include "res://shadery/salon/latarnie.gdshaderinc"
varying vec3 ws; varying vec3 wn;
void vertex(){ ws=(MODEL_MATRIX*vec4(VERTEX,1.0)).xyz; wn=mat3(MODEL_MATRIX)*NORMAL; }
void fragment(){
	vec4 t=vec4(1.0); if(jest_k) t=texture(tk,UV); if(wytnij&&t.a<0.5) discard;
	vec3 al=t.rgb*kolor*COLOR.rgb; vec3 N=normalize(NORMAL); if(jest_n) N=norm_mapy(VERTEX,N,UV,sila_n); NORMAL=N;
	float r=szorst; float ok=0.0; vec3 osz=vec3(0.0); if(szyby>0.0){ float l=dot(t.rgb,vec3(0.3,0.6,0.1)); r=mix(0.45,r,smoothstep(0.03,0.10,l)); float l2=dot(textureLod(tk,UV,3.5).rgb,vec3(0.3,0.6,0.1)); vec2 kw=floor(vec2(ws.z*0.36,ws.y*0.31)); vec3 tb=textureLod(tk,UV,2.5).rgb; float mx=max(tb.r,max(tb.g,tb.b)); float cg=1.0-smoothstep(0.42,0.60,(mx-min(tb.r,min(tb.g,tb.b)))/(mx+0.004)); float gs=cg*(1.0-smoothstep(0.045,0.085,l2))*(1.0-smoothstep(0.05,0.14,l)); vec3 Vs=normalize(ws-CAMERA_POSITION_WORLD); float ry=Vs.y+0.05*sin(ws.z*2.1+floor(ws.z*0.7)*3.0)*0.6; vec3 pw=mix(vec3(0.42,0.35,0.28)*(0.7+0.3*sin(ws.z*1.3+Vs.z*9.0)),vec3(1.5,1.7,1.95),smoothstep(0.10,0.24,ry)); pw=mix(vec3(0.62,0.58,0.52),pw,smoothstep(-0.10,-0.02,ry)); osz=pw*jasn*gs*dwor*(0.10+0.6*pow(1.0-abs(Vs.x),4.0)); float los=fract(sin(dot(kw,vec2(78.2,37.7)))*4375.5); ok=cg*(1.0-smoothstep(0.045,0.085,l2))*(1.0-smoothstep(0.05,0.14,l))*okna*(ws.y<3.2?0.35+0.65*los:step(0.6,los)*0.5)*(0.22+7.0*l)*(0.7+0.3*smoothstep(0.3,2.6,ws.y)); }
	float f=1.0-exp(-max(0.0,length(ws-CAMERA_POSITION_WORLD)-3.0)*gest); float amb=niebo*(0.62+0.38*normalize(wn).y)*(0.75+0.25*smoothstep(0.0,3.0,ws.y));
	ALBEDO=al*(1.0-f)*alb; ROUGHNESS=r; SPECULAR=0.15*(1.0-f); METALLIC=0.0; IRRADIANCE=vec4(jasn*amb,1.0); EMISSION=mgla*jasn*f*(0.85+0.15*smoothstep(0.0,5.0,ws.y))+al*swieci+osz+(latarnie>0.0&&swieci<=0.0?al*swiatlo_lat(ws,normalize(wn))*(1.0-f):vec3(0.0))+vec3(1.0,0.66,0.34)*ok+(ws.y<0.1?al*witr*step(8.7,ws.x)*exp(-max(0.0,ws.x-8.9)*0.62)*(smoothstep(-6.2,-4.4,ws.z)*(1.0-smoothstep(0.6,3.2,ws.z))*1.0+0.30):vec3(0.0));
}
