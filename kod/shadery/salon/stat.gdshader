shader_type spatial;
render_mode cull_back,diffuse_lambert,specular_schlick_ggx;
// Czesc statyczna: trzy lightmapy (niebo, odbite slonce, lampy) z wagami pory dnia + slonce na zywo
#include "res://shadery/salon/wsp.gdshaderinc"
#include "res://shadery/salon/okluzja.gdshaderinc"
uniform sampler2D lmS:filter_linear_mipmap,repeat_disable,hint_default_white; uniform sampler2D lmB:filter_linear_mipmap,repeat_disable,hint_default_black; uniform sampler2D lmL:filter_linear_mipmap,repeat_disable,hint_default_black;
uniform vec3 wS=vec3(1.0); uniform vec3 wB=vec3(1.0); uniform vec3 wL=vec3(1.0);
uniform float skala=1.0; /*skala tekstury po zmianie podlogi*/ uniform float fuga=0.0; uniform int mokra=0; uniform sampler2D mapa_m:filter_linear,repeat_disable,hint_default_black; // 1 podloga, 2 blat
uniform float kol_od=0.7; uniform float kol=0.3; uniform float okl_ost=1.7; // mocniejsze tlumienie odbicia zapasowego przy kontakcie (metal, mokre) - bez jasnej obwodki SSR
// zmiana odbitego koloru po malowaniu (rownanie jak w sonda.gdshaderinc)
uniform float barwa=0.0; uniform sampler3D barwa0:filter_linear,repeat_disable; uniform sampler3D barwa1:filter_linear,repeat_disable; uniform sampler3D barwa2:filter_linear,repeat_disable; uniform sampler3D barwa3:filter_linear,repeat_disable; global uniform vec3 sonda_min; global uniform vec3 sonda_roz;
uniform float biel_sl=1.6; // jasne tworzywa w pelnym sloncu: slabsze swiatlo bezposrednie (posrednie bez zmian), zeby nie wypalaly sie do bieli
varying vec3 ws;
void vertex(){ ws=(MODEL_MATRIX*vec4(VERTEX,1.0)).xyz; }
void fragment(){
	vec2 uv=UV*skala; vec3 N=normalize(NORMAL); vec3 al=kolor; float r=szorst,ao=1.0,k=sila_n;
	if(jest_k) al*=texture(tk,uv).rgb;
	if(jest_a){ vec3 q=texture(ta,uv).rgb; ao=q.r; r*=q.g; }
	if(fuga>0.0){ float l=dot(al,vec3(0.3,0.6,0.1)); al*=1.0+fuga*(1.0-smoothstep(0.03,0.26,l)); }
	float w=0.0; if(mokra>0){ vec2 m=texture(mapa_m,vec2((ws.x+6.3)/14.8,(ws.z+5.7)/12.7)).rg; w=smoothstep(0.12,0.55,(mokra==1?m.r:m.g)+(1.0-ao)*0.15); }
	NORMAL=jest_n?norm_mapy(VERTEX,N,uv,k*(1.0-0.75*w)):N;
	al*=1.0-0.50*w*(1.0-metal); r=mix(r,0.05,w);
	ALBEDO=min(al,vec3(1.0)); ROUGHNESS=clamp(r,0.04,1.0); METALLIC=metal; SPECULAR=0.5+0.4*w;
	vec3 sw=texture(lmS,UV2).rgb*wS+texture(lmB,UV2).rgb*wB+texture(lmL,UV2).rgb*wL;
	if(barwa>0.0){ vec3 nw=normalize((INV_VIEW_MATRIX*vec4(N,0.0)).xyz); vec3 u=clamp((ws+nw*0.10-sonda_min)/sonda_roz,0.0,1.0); vec3 z=textureLod(barwa0,u,0.0).rgb+textureLod(barwa1,u,0.0).rgb*nw.x+textureLod(barwa2,u,0.0).rgb*nw.y+textureLod(barwa3,u,0.0).rgb*nw.z; sw=max(sw*0.12,sw+z); }
	sw/=1.0+max(0.0,dot(sw,vec3(0.3,0.6,0.1))-kol_od)*kol; IRRADIANCE=vec4(sw,1.0); float bs=1.0/(1.0+biel_sl*max(0.0,dot(ALBEDO,vec3(0.3,0.6,0.1))-0.34)*(1.0-metal)); ALBEDO*=bs; IRRADIANCE.rgb/=bs; // lagodne kolano: przy oknie zostaja szczegoly
	// silnik przyciemnia odbicia tylko wg jasnosci swiatla otoczenia, wiec odbicie zapasowe metalu i wody gasimy przez F0 (trafienia SSR zostaja)
	float st,ok=okluzja(ws,normalize((INV_VIEW_MATRIX*vec4(N,0.0)).xyz),0,st),mw=smoothstep(0.0,0.6,max(metal,w)),oo=0.15+0.85*pow(ok,okl_ost)*(1.0-0.93*st); float mm=smoothstep(0.0,0.6,metal); ALBEDO*=mix(1.0,oo,mm); SPECULAR*=mix(1.0,sqrt(oo),mw); AO=ao*mix(ok,1.0,mm); AO_LIGHT_AFFECT=0.0;
}
