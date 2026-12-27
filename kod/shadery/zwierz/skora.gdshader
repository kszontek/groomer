shader_type spatial; render_mode cull_disabled;
#include "res://shadery/rdzen/sonda.gdshaderinc"
#include "res://shadery/zwierz/kosc.gdshaderinc"
uniform vec3 kolor=vec3(1.); uniform float chrop=.7; uniform float sss=0.; uniform float futro=0.; uniform float polysk=.5; uniform bool vk=false; uniform float szum=0.; uniform float mokre=0.; uniform float cien=1.;
varying vec3 vP; varying vec3 vN; varying vec3 vR; varying float vAO;
void vertex(){ vR=VERTEX; skora(VERTEX,NORMAL,CUSTOM0,CUSTOM1); vP=(MODEL_MATRIX*vec4(VERTEX,1.)).xyz; vN=normalize(mat3(MODEL_MATRIX)*NORMAL+vec3(0.,1e-6,0.)); vAO=COLOR.a; }
float h3(vec3 p){ p=fract(p*.3183+.1); p*=17.; return fract(p.x*p.y*p.z*(p.x+p.y+p.z)); }
float ns(vec3 x){ vec3 i=floor(x),f=fract(x); f=f*f*(3.-2.*f); return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z); }
void fragment(){
	vec3 k=kolor; float ck=1.; if(vk){ vec3 c=pow(max(COLOR.rgb,vec3(0.)),vec3(2.2)); k*=c; ck=mix(min(1.,.05+max(c.r,max(c.g,c.b))*6.),1.,step(.01,futro)); }
	vec3 Nw=normalize((FRONT_FACING?vN:-vN)+vec3(0.,1e-5,0.)); if(szum>0.){ vec3 q=vR*szum; float e=.35,a=ns(q); Nw=normalize(Nw-.55*(vec3(ns(q+vec3(e,0,0)),ns(q+vec3(0,e,0)),ns(q+vec3(0,0,e)))-a)); }
	NORMAL=normalize((VIEW_MATRIX*vec4(Nw,0.)).xyz); k=mix(k,k*.42,mokre*futro);
	ALBEDO=max(k,vec3(0.)); ROUGHNESS=chrop; SPECULAR=clamp(polysk*ck,0.,1.); IRRADIANCE=vec4(sonda(vP,Nw)*ck*mix(1.,.8,futro)*clamp(vAO,0.,1.)+sonda(vP,-Nw)*sss*vec3(.35,.10,.05),1.);
}
void light(){
	float nl=dot(NORMAL,LIGHT); vec3 Sw=LIGHT_COLOR*mix(.42,ATTENUATION,cien); // cien<1: jezyk bez kropek od cienia pojedynczych wlosow
	DIFFUSE_LIGHT+=Sw/PI*(mix(max(nl,0.),(.27+.62*clamp(nl*.55+.45,0.,1.))*.62,futro)+sss*vec3(1.,.28,.12)*.22*exp(-pow(max(0.,abs(nl)-.02)*3.2,2.)));
	if(futro<.5&&nl>0.){ vec3 H=normalize(LIGHT+VIEW+vec3(0.,1e-5,0.)); float a=max(ROUGHNESS*ROUGHNESS,.004),a2=a*a,nh=clamp(dot(NORMAL,H),0.,1.),nv=clamp(dot(NORMAL,VIEW),.02,1.),d=nh*nh*(a2-1.)+1.,D=a2/(PI*d*d),G=.5/max(nl*sqrt(nv*nv*(1.-a2)+a2)+nv*sqrt(nl*nl*(1.-a2)+a2),1e-4),F=.04+.96*pow(clamp(1.-dot(H,VIEW),0.,1.),5.); SPECULAR_LIGHT+=Sw/PI*min(D*G*F*nl,6.)*SPECULAR_AMOUNT*polysk*2.; }
}
