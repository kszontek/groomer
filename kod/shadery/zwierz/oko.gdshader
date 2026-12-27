shader_type spatial;
#include "res://shadery/rdzen/sonda.gdshaderinc"
#include "res://shadery/zwierz/kosc.gdshaderinc"
uniform vec3 kolor=vec3(.1,.045,.015); uniform float kot=0.; uniform float zrenica=.31; // 0..1 promienia
varying vec3 vP; varying vec3 vN; varying vec2 vU;
void vertex(){ vU=UV; skora(VERTEX,NORMAL,CUSTOM0,CUSTOM1); vP=(MODEL_MATRIX*vec4(VERTEX,1.)).xyz; vN=normalize(mat3(MODEL_MATRIX)*NORMAL+vec3(0.,1e-6,0.)); }
void fragment(){
	vec2 q=(vU-.5)*2.; vec3 Nw=normalize(vN+vec3(0.,1e-5,0.)),Vw=normalize(CAMERA_POSITION_WORLD-vP); 
	// teczowka lezy glebiej niz rogowka: paralaksa
	float r=length(q),ir=smoothstep(.74,.66,r); vec3 Vv=normalize(VIEW),Nv=normalize((VIEW_MATRIX*vec4(Nw,0.)).xyz); vec2 pq=q; if(kot>.5) pq.x*=2.6; float pu=smoothstep(zrenica+.05,zrenica-.03,length(pq)),an=atan(q.y,q.x);
	float w=.5+.5*sin(an*41.+sin(an*13.)*3.+r*7.),w2=.5+.5*sin(an*17.+sin(an*5.)*2.); vec3 te=kolor*(.45+.55*w*w+.35*w2+.9*smoothstep(.62,.25,r)); te*=1.-.85*smoothstep(.52,.70,r);
	te+=kolor*1.4*pow(max(0.,dot(normalize(vec2(q.x,q.y)+1e-4),normalize(vec2(-.4,-.8)))),2.)*smoothstep(.2,.55,r)*ir; // swiatlo skupione przez rogowke po przeciwnej stronie
	vec3 bi=vec3(.40,.31,.26)*mix(1.,.06,smoothstep(.88,.74,r)); ALBEDO=mix(bi,te,ir)*(1.-pu)+vec3(.0012)*pu; ROUGHNESS=.05; SPECULAR=mix(.10,.45,smoothstep(-.25,.35,dot(reflect(-Vw,Nw),vec3(0.,1.,0.)))); // dolna polowa oka nie odbija jasnego blatu
	 NORMAL=Nv;
	vec3 gora=normalize((MODEL_MATRIX*vec4(0,1,0,0)).xyz); float cien=smoothstep(.80,.05,dot(Nw,gora)); IRRADIANCE=vec4(sonda(vP,Nw)*mix(.30,1.,cien),1.);
	// wilgotny polysk: jasne okno odbite w rogowce i drugi, slaby blask od dolu
	vec3 R=reflect(-Vw,Nw),sw=sonda(vP,vec3(0.,1.,0.)); vec3 o1=normalize(gora*.62+normalize(cross(gora,Vw)+vec3(1e-5))*.50+Vw*.75); vec3 bx=normalize(cross(o1,gora)+vec3(1e-5)),by=cross(bx,o1); vec2 ok=vec2(dot(R,bx),dot(R,by)); float okno=smoothstep(.15,.05,abs(ok.x))*smoothstep(.19,.07,abs(ok.y))*step(0.,dot(R,o1))*(1.-.75*smoothstep(.018,.0,abs(ok.x+.03)));
	EMISSION=sw*(okno*.60*cien+.012*smoothstep(.2,1.,-R.y)+.10*smoothstep(-.1,.9,R.y)*cien*pow(clamp(1.-dot(Nw,Vw),0.,1.),2.));
}
