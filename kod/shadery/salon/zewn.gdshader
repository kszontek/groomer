shader_type spatial;
render_mode cull_disabled,diffuse_burley,specular_schlick_ggx;
#include "res://shadery/salon/wsp.gdshaderinc"
// Fasada, furgonetka, kontener: swiatlo nieba jak w ulica.gdshader + odbicie nieba i przeciwleglych domow liczone wprost (bez sond). COLOR.r = AO z wypieku
uniform vec3 jasn=vec3(1.0); uniform float niebo=1.7; uniform vec3 mgla=vec3(3.0,2.8,2.5); uniform float gest=0.004; uniform float alb=0.72; uniform int rodz=0; /*0 bryla, 1 witryna, 2 okno pietra*/ uniform float okna=0.0; uniform float lampy=0.0; uniform float swieci=0.0; uniform float lakier=0.0; /*lakier bezbarwny: ostre odbicie*/ uniform float metalik=0.0;
uniform sampler2D tf:source_color,filter_linear_mipmap_anisotropic,repeat_enable,hint_default_white;
const vec2 LP[15]={vec2(5.6,3.72),vec2(4.2,3.72),vec2(1.02,3.72),vec2(-0.62,3.72),vec2(-2.62,3.72),vec2(-4.42,3.72),vec2(-7.17,3.69),vec2(-9.52,3.69),vec2(-11.87,3.69),vec2(12.35,3.69),vec2(14.42,3.69),vec2(16.5,3.69),vec2(10.52,2.31),vec2(8.65,2.79),vec2(99.0,0.0)};
#include "res://shadery/salon/latarnie.gdshaderinc"
varying vec3 ws; varying vec3 wn;
float los(vec2 p){ return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453); }
void vertex(){ ws=(MODEL_MATRIX*vec4(VERTEX,1.0)).xyz; wn=mat3(MODEL_MATRIX)*NORMAL; }
// swiat wokol: ziemia, rzad domow po obu stronach ulicy, niebo; b = rozmycie 0..1
vec3 otoczenie(vec3 p,vec3 R,float b){
	vec3 nb=mix(vec3(1.75,1.72,1.66),vec3(0.80,1.02,1.40),smoothstep(0.0,0.75,R.y)); vec3 zm=vec3(0.52,0.48,0.42);
	float px=R.x>0.0?24.0:8.9; float t=(px-p.x)/(abs(R.x)<1e-3?1e-3:R.x); vec3 h=p+R*max(t,0.0); float dal=clamp(1.0-abs(h.z-p.z)/60.0,0.0,1.0); float sz=0.25+3.5*b+t*0.02;
	vec2 uv=vec2(fract(h.z/24.6)*0.98+0.01,clamp(0.597-h.y*0.0492,0.02,0.60)); vec3 dm=textureLod(tf,uv,clamp(b*7.0,0.0,7.0)).rgb*(0.55+0.45*smoothstep(0.0,3.0,h.y))*(R.x>0.0?1.0:0.8); dm=mix(vec3(0.95,0.93,0.9),dm,dal);
	float dach=9.0*step(0.0,t); vec3 e=mix(dm,nb,smoothstep(dach-sz,dach+sz,h.y)); if(t<0.0) e=nb; return mix(zm,e,smoothstep(-0.02-0.35*b,0.02+0.35*b,R.y+p.y*0.02));
}
// wnetrze za szyba: pudelko o szerokosci w, wysokosci y0..y1, glebokosci g
vec3 wnetrze(vec3 p,vec3 d,float w,float y0,float y1,float g,out float sw){
	float k=floor(p.z/w); float z0=k*w; float tx=-g/min(d.x,-1e-3); float tz=((d.z>0.0?z0+w:z0)-p.z)/(abs(d.z)<1e-4?1e-4:d.z); float ty=((d.y>0.0?y1:y0)-p.y)/(abs(d.y)<1e-4?1e-4:d.y); float t=min(tx,min(tz,ty)); vec3 h=p+d*t; float gl=clamp((p.x-h.x)/g,0.0,1.0); vec3 c=mix(vec3(0.46,0.36,0.26),vec3(0.36,0.40,0.38),step(0.5,los(vec2(k,3.0)))); float s=0.0;
	if(t==ty){ if(d.y>0.0){ c=vec3(0.55,0.52,0.47); vec2 q=vec2(fract((h.z-z0)/w*2.0)-0.5,fract(gl*2.0)-0.5); s=smoothstep(0.16,0.10,length(q)); } else c=vec3(0.20,0.13,0.08); }
	else { float a=t==tx?h.z:h.x; float yy=(h.y-y0)/0.42; float f=fract(yy); float r=los(vec2(floor(a*7.0),floor(yy)+k*7.0)); vec3 rz=0.55*vec3(los(vec2(r,1.0)),los(vec2(r,2.0)),los(vec2(r,3.0)))+0.08; float pel=step(1.0,yy)*step(yy,5.0); c=mix(c,f<0.09?vec3(0.16,0.09,0.05):f<0.2+0.6*r&&fract(a*7.0)>0.12?rz:c*0.55,pel); }
	sw=s; return c*(0.35+0.65*(1.0-gl*0.7));
}
void fragment(){
	vec4 t=vec4(1.0); if(jest_k) t=texture(tk,UV); vec3 al=t.rgb*kolor; vec3 N=normalize(NORMAL); if(!FRONT_FACING) N=-N; if(jest_n) N=norm_mapy(VERTEX,N,UV,sila_n); NORMAL=N; float r=szorst; float ao=COLOR.r;
	float f=1.0-exp(-max(0.0,length(ws-CAMERA_POSITION_WORLD)-3.0)*gest); vec3 V=normalize(ws-CAMERA_POSITION_WORLD); vec3 nw=normalize((INV_VIEW_MATRIX*vec4(N,0.0)).xyz); float c=clamp(dot(nw,-V),0.0,1.0); vec3 R=reflect(V,nw); float b=clamp(r*1.1,0.0,1.0);
	vec3 od=otoczenie(ws,R,b)*jasn*niebo*0.62; vec3 em=vec3(0.0); float amb=niebo*(0.62+0.38*nw.y)*(0.75+0.25*smoothstep(0.0,3.0,ws.y))*ao;
	if(rodz>0){ float s; float zc=ws.z+(rodz==2?(UV.x-0.5)*1.04:0.0); float ka=rodz==2?floor(zc*1.0+0.37):floor(ws.z/3.45); vec3 w=rodz==1?wnetrze(ws,V,3.45,0.0,3.05,4.0,s):wnetrze(ws,V,2.62,3.7,6.7,3.2,s); float pal=rodz==1?1.0:step(0.45,los(vec2(ka,5.0))); vec3 sw_=vec3(1.0,0.74,0.45)*okna*pal;
		vec3 wn_=w*(jasn*0.20+sw_*1.5)+s*(sw_*5.0+jasn*0.25);
		if(rodz==2){ float u=abs(UV.x-0.5); float fa=sin(UV.x*70.0+sin(UV.y*5.0)*0.6); float za=smoothstep(0.24,0.26,u+0.05*(UV.y-0.5)*(los(vec2(ka,8.0))-0.2)+0.004*fa); float ro=step(UV.y,0.22+0.4*los(vec2(ka,9.0)))*step(0.5,los(vec2(ka,11.0))); vec3 tk_=mix(vec3(0.62,0.57,0.48),vec3(0.45,0.50,0.50),step(0.6,los(vec2(ka,2.0))))*(0.8+0.2*fa*(1.0-ro)); wn_=mix(wn_,tk_*(jasn*0.42+sw_*0.9),max(za,ro)); }
		float fr=0.07+0.93*pow(1.0-c,5.0); ALBEDO=vec3(0.0); ROUGHNESS=0.06; SPECULAR=0.5; METALLIC=0.0; IRRADIANCE=vec4(0.0,0.0,0.0,1.0); RADIANCE=vec4(0.0,0.0,0.0,1.0); EMISSION=(wn_*(1.0-fr)*0.85+od*fr)*(1.0-f)+mgla*jasn*f; }
	else { vec3 F0=mix(vec3(0.04),al,metal); vec3 fr=F0+(max(vec3(1.0-r),F0)-F0)*pow(1.0-c,5.0); em=od*fr*mix(1.0,ao,0.8)*(1.0-0.55*r);
		if(lakier>0.0){ vec3 on=otoczenie(ws,R,0.03)*jasn*niebo*0.62; float fl=0.045+0.955*pow(1.0-c,5.0); em=od*al*metalik*1.5*pow(c,0.7)*(0.4+0.6*ao); em=em*(1.0-fl)+on*fl*lakier*mix(1.0,ao,0.6); al*=(1.0-0.75*metalik)*(1.0-fl*0.6); }
		if(lampy>0.0&&ws.x>8.0&&ws.x<10.5){ for(int i=0;i<14;i++){ vec3 l=vec3(9.44,LP[i].y,LP[i].x)-ws; float d2=dot(l,l); if(d2>14.0) continue; float ok=1.0-d2/14.0; l/=sqrt(d2); em+=al*lampy*vec3(1.0,0.70,0.38)*max(dot(nw,l)*0.8+0.2,0.0)*smoothstep(0.0,0.45,l.y)*ok*ok/(0.30+d2)*(0.4+0.6*ao); } }
		if(latarnie>0.0){ em+=al*swiatlo_lat(ws,nw)*(0.4+0.6*ao); if(lakier>0.0) for(int i=0;i<LN;i++){ vec3 l=LAT[i]-ws; float d=length(l); float k=max(dot(R,l/d),0.0); em+=vec3(1.0,0.82,0.6)*latarnie*0.022*lakier*pow(k,2600.0)*(1.0-smoothstep(14.0,26.0,d)); } }
		ALBEDO=al*(1.0-f)*alb*(1.0-metal)*mix(1.0,ao,0.35); ROUGHNESS=max(r,0.13); SPECULAR=0.4*(1.0-f); METALLIC=0.0; IRRADIANCE=vec4(jasn*amb,1.0); RADIANCE=vec4(0.0,0.0,0.0,1.0); EMISSION=em*(1.0-f)+mgla*jasn*f*(0.85+0.15*smoothstep(0.0,5.0,ws.y))+al*swieci; }
}
