#[compute]
#version 450
// Uklada pasma siersci (skinning, loki, koltuny, woda, dlonie, wiatr, jezyk) raz na klatke; wszystkie widoki (kamera, lustro, cienie) tylko czytaja wynik.
layout(local_size_x=64) in;
struct Wlos{ vec4 p; uvec4 a; uvec4 b; }; // p.xyz nasada, p.w dlugosc | normalna+los, skala punktow, d.xy, d.z+los | ao w 4 punktach; s; bi; bw
layout(set=0,binding=0,std430) readonly buffer W{ Wlos w[]; };
layout(set=0,binding=1,std430) readonly buffer X_{ uint x[]; };
layout(set=0,binding=2,std430) readonly buffer Ko{ uint kol[]; };
layout(set=0,binding=3,std430) readonly buffer P_{
	vec4 kul[4]; vec4 kap0,kap1; vec4 wiatr; vec4 bmin; vec4 broz; // broz.w = czas
	float DZ,skr,kep,rozd; float fala,rl,korz,dol; ivec4 ile; // ile: pasm, punktow, szer1, szer2
	vec4 dolw; vec4 b[];
} u;
layout(set=0,binding=6,std430) readonly buffer Pk_{ uint pk[]; }; // ksztalt kosmyka z Blendera: punkty wzgledem nasady, 10 bitow na os
layout(set=0,binding=4,rgba16) uniform restrict writeonly image2D oP;
layout(set=0,binding=5,rgba8) uniform restrict writeonly image2D oA;
vec4 un(uint q){ return unpackSnorm4x8(q); }
vec3 pun(uint i,int t){ if(t<=0) return vec3(0.); uint q=pk[i*uint(u.ile.y-1)+uint(t-1)]; return vec3(float(q&1023u),float((q>>10)&1023u),float((q>>20)&1023u))/511.5-1.; }
vec3 krzywa(uint i,float s){ int m=u.ile.y-1; float x=clamp(s,0.,1.)*float(m); int a=min(int(x),m-1); float f=x-float(a); vec3 b=pun(i,a),c=pun(i,a+1),A=a>0?pun(i,a-1):b*2.-c,D=a+2<=m?pun(i,a+2):c*2.-b; return .5*(2.*b+(c-A)*f+(2.*A-5.*b+4.*c-D)*f*f+(3.*b-A-3.*c+D)*f*f*f); }
void main(){
	uint i=gl_GlobalInvocationID.x; if(i>=uint(u.ile.x)) return; Wlos h=w[i]; vec4 X=unpackUnorm4x8(x[i]); int N=u.ile.y;
	ivec2 o1=ivec2(int(i%uint(u.ile.z))*N,int(i/uint(u.ile.z))),o2=ivec2(int(i%uint(u.ile.w))*5,int(i/uint(u.ile.w)));
	uvec4 bi=uvec4(h.b.z&255u,(h.b.z>>8)&255u,(h.b.z>>16)&255u,h.b.z>>24); vec4 bw=unpackUnorm4x8(h.b.w); bw/=max(dot(bw,vec4(1.)),.001);
	mat3x4 M=mat3x4(0.); for(int k=0;k<4;k++) if(bw[k]>0.){ int q=int(bi[k])*3; M+=bw[k]*mat3x4(u.b[q],u.b[q+1],u.b[q+2]); }
	vec4 un_=un(h.a.x); vec3 p=vec4(h.p.xyz,1.)*M,n=normalize(un_.xyz*mat3(M)+vec3(0.,1e-5,0.)); float Ls=uintBitsToFloat(h.a.y);
	vec2 dz=unpackSnorm2x16(h.a.w),dx=unpackSnorm2x16(h.a.z); vec3 d=(vec3(dx,dz.x)*u.DZ)*mat3(M); vec4 q0=unpackUnorm4x8(h.b.x),S=unpackUnorm4x8(h.b.y);
	vec3 r=vec3(un_.w*.5,fract(un_.w*37.7)-.5,dz.y*.5); float L=h.p.w,wet=X.z,mt=X.y;
	vec3 kon=(krzywa(i,X.x)*Ls)*mat3(M),g=normalize(kon-n*dot(kon,n)*.8+vec3(1e-6,0.,0.)); vec3 bk=cross(n,g);
	for(int t=0;t<N;t++){
		float s=float(t)/float(N-1)*X.x; vec3 q=(krzywa(i,s)*Ls)*mat3(M); float tt=X.x>0.?s/X.x:0.;
		if(wet>0.){ q-=d*smoothstep(.05,.7,s)*.62*wet; q=mix(q,kon*tt,.42*wet); q-=n*dot(q,n)*.50*wet; q.y-=L*tt*tt*.10*wet; } // woda skleja kosmyk, prostuje fale i kladzie na skorze
		if(mt>0.){ float a=L*.16*mt*smoothstep(0.,.5,s); q+=a*(bk*sin(S.x*6.3+s*9.+r.z*2.)+n*cos(S.y*6.3+s*11.+r.x*2.)); q-=d*mt*.4*s; }
		vec3 P=p+q;
		for(int k=0;k<4;k++){ float R=u.kul[k].w; if(R<=0.) continue; vec3 v=P-u.kul[k].xyz; float l=length(v); if(l<R) P+=normalize(v+n*.35*R+vec3(0.,1e-6,0.))*(R-l)*smoothstep(0.,.5,s); }
		if(u.kap0.w>0.){ vec3 ab=u.kap1.xyz-u.kap0.xyz,v=P-u.kap0.xyz; float e=clamp(dot(v,ab)/max(dot(ab,ab),1e-9),0.,1.); v-=ab*e; float l=length(v); if(l<u.kap0.w) P+=v/max(l,1e-4)*(u.kap0.w-l); }
		if(u.wiatr.w>0.){ vec3 v=P-u.wiatr.xyz; float l=length(v),k=u.wiatr.w*exp(-l*l*22.)*s; P+=normalize(v-n*dot(v,n)*.8+vec3(0.,1e-6,0.))*k*L*(.55+.45*sin(u.broz.w*31.+S.x*20.+p.x*60.))*.9; }
		P+=sin(u.broz.w*1.3+S.y*6.+p.y*9.)*g*L*.012*s; P.y=max(P.y,u.dolw.x+.0008+.004*abs(r.y)*s); // podloze
		imageStore(oP,o1+ivec2(t,0),vec4(clamp((P-u.bmin.xyz)/u.broz.xyz,vec3(0.),vec3(1.)),1.));
	}
	float vE=clamp(length(d)/u.rl,0.,1.3)/1.3; float jest=X.x<.02||L<.0005?0.:1.; vec4 k=unpackUnorm4x8(kol[i]);
	imageStore(oA,o2,vec4(k.rgb,X.w)); imageStore(oA,o2+ivec2(1,0),vec4(n*.5+.5,vE)); imageStore(oA,o2+ivec2(2,0),vec4(wet,S.z,fract(S.y*7.13+r.z*.71+r.y*.37+r.x*.19),jest)); imageStore(oA,o2+ivec2(3,0),vec4(1.,L*10.,X.x,mt)); imageStore(oA,o2+ivec2(4,0),q0);
}
