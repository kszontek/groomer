shader_type spatial;
render_mode cull_back,diffuse_lambert,specular_schlick_ggx;
// Rzeczy ruchome salonu: slonce na zywo + swiatlo posrednie z sond + odbicia (ReflectionProbe/SSR)
#include "res://shadery/rdzen/sonda.gdshaderinc"
#include "res://shadery/salon/wsp.gdshaderinc"
#include "res://shadery/salon/okluzja.gdshaderinc"
uniform bool mebel=false; // mebel: widzi tez cien rzeczy; COLOR.r = AO wypalone w wierzcholkach
uniform float mokre=0.0; // 0..1 cala rzecz mokra (ciemniejsza, blyszczaca)
uniform float biel_sl=1.6; // jasne tworzywa w pelnym sloncu: slabsze swiatlo bezposrednie (posrednie bez zmian), zeby nie wypalaly sie do bieli
varying vec3 ws; varying vec3 wn;
void vertex(){ ws=(MODEL_MATRIX*vec4(VERTEX,1.0)).xyz; wn=normalize(mat3(MODEL_MATRIX)*NORMAL); }
void fragment(){
	vec3 N=normalize(NORMAL); if(!FRONT_FACING) N=normalize(NORMAL); vec3 al=kolor; float r=szorst,ao=1.0;
	if(jest_k) al*=texture(tk,UV).rgb;
	if(jest_a){ vec3 q=texture(ta,UV).rgb; ao=q.r; r*=q.g; }
	vec3 n2=jest_n?norm_mapy(VERTEX,N,UV,sila_n):N; NORMAL=n2; vec3 nw=normalize((INV_VIEW_MATRIX*vec4(n2,0.0)).xyz);
	al*=1.0-0.35*mokre*(1.0-metal); r=mix(r,min(r,0.12),mokre*0.85);
	ALBEDO=min(al,vec3(1.0)); ROUGHNESS=clamp(r,0.04,1.0); METALLIC=metal; SPECULAR=0.5;
	vec3 l=sonda(ws,nw); IRRADIANCE=vec4(l,1.0); float bs=1.0/(1.0+biel_sl*max(0.0,dot(ALBEDO,vec3(0.3,0.6,0.1))-0.34)*(1.0-metal)); ALBEDO*=bs; IRRADIANCE.rgb/=bs; float st; AO=ao*okluzja(ws,normalize(wn),mebel?2:1,st)*COLOR.r; AO_LIGHT_AFFECT=0.0;
}
