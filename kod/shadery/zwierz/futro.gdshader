shader_type spatial; render_mode cull_disabled, skip_vertex_transform;
#include "res://shadery/rdzen/sonda.gdshaderinc"
#include "res://shadery/zwierz/wlos.gdshaderinc"
uniform float slon=.90; uniform vec3 barwa=vec3(1.); uniform float polysk=1.; uniform float korz=0.; uniform float jas=1.; uniform float nasyc=1.10; uniform float szar=1.; uniform float aom=1.72; uniform float aod=.0; uniform float aop=2.1; uniform float plaszcz=0.; // plaszcz: gladki polysk krotkiej, przylegajacej siersci
varying vec3 vK; varying vec3 vA; varying vec3 vT; varying flat vec4 vD; varying float vt; // vD: ao pasma, mokre, piana, -
void vertex(){ vec3 WP=vec3(0.,-9e4,0.);
	int i=INSTANCE_ID*64+int(VERTEX.x+.5),t=int(VERTEX.y+.5); float z=VERTEX.z,s=float(t)/float(pkt-1); vec4 c1=cecha(i,1),c2=cecha(i,2);
	vec3 oko=CAMERA_POSITION_WORLD; mat3 M=mat3(MODEL_MATRIX); vec3 P0=(MODEL_MATRIX*vec4(punkt(i,0),1.)).xyz,N=normalize(M*(c1.xyz*2.-1.)+vec3(0.,1e-5,0.)); float dl=distance(oko,P0);
	float px=dl*2./(abs(PROJECTION_MATRIX[1][1])*VIEWPORT_SIZE.y); vec3 V=normalize(oko-P0);
	vec4 ce=PROJECTION_MATRIX*(VIEW_MATRIX*vec4(P0,1.)); float zas=cecha(i,3).y*.1*1.3*max(abs(PROJECTION_MATRIX[0][0]),abs(PROJECTION_MATRIX[1][1])); bool poza=any(greaterThan(abs(ce.xy),vec2(max(ce.w,0.)+zas))); // cale pasmo poza kadrem
	if(poza||c2.w<.5||dot(N,V)<-.15||gr*lod*1.2<px*.62*c2.z) {}
	else{ vec3 P=(MODEL_MATRIX*vec4(punkt(i,t),1.)).xyz; V=normalize(oko-P);
		vec4 c0=cecha(i,0),c3=cecha(i,3); vec3 T=normalize(M*(punkt(i,min(t+1,pkt-1))-punkt(i,max(t-1,0)))+N*1e-6); float wet=c2.x,vE=c1.w*1.3;
		float w=gr*lod*mix(1.,.24,pow(s,1.5))*(.75+.5*c2.y)*mix(1.,.72,wet)*(1.+2.2*c0.a)*(1.+1.1*clamp(1.-c3.z,0.,1.)*smoothstep(.45,.12,c3.y)),w2=max(w,px*.62); WP=P+normalize(cross(T,V)+vec3(1e-6))*z*w2;
		vec3 k=pow(c0.rgb,vec3(2.2)); k=mix(vec3(dot(k,vec3(.3,.5,.2))),k,1.12)*nasyc*barwa; float kr=smoothstep(.25,1.1,vE)*(1.-korz);
		vec3 kG=mix(mix(k*k*.80+k*.26,k*.80,.45),k*.92,korz); kG=max(mix(vec3(dot(kG,vec3(.3,.5,.2))),kG,szar),vec3(0.)); k=max(mix(vec3(dot(k,vec3(.3,.5,.2))),k,szar),vec3(0.)); k=mix(kG,k*1.10,clamp(smoothstep(0.,.65,s)*(1.-.45*kr*(1.-s)),0.,1.)); k=mix(k,mix(vec3(dot(k,vec3(.3,.55,.15))),k,.80)*.46*vec3(.97,1.,1.03),wet*.85);
		vec3 Nf=normalize(N+(V-T*dot(T,V))*.45+vec3(0.,1e-5,0.)); vec4 a4=cecha(i,4); float u4=clamp((s-.12)/.30,0.,2.93); float ao=u4<1.?mix(a4.x,a4.y,u4):u4<2.?mix(a4.y,a4.z,u4-1.):mix(a4.z,a4.w,u4-2.); ao=clamp(pow(ao,aop)*aom+aod,0.03,1.);
		vA=sonda(P,normalize(mix(Nf,V,.14)+vec3(0.,1e-5,0.)))*(ao+k*(1.-ao)*.40)*jas;
		if(plaszcz>0.) vA+=sonda(P,reflect(-V,N))*plaszcz*.018*pow(1.-clamp(dot(N,V),0.,1.),2.)/max(k,vec3(.05));
		float f=smoothstep(0.,.55,c0.a*(.55+.6*s)); vK=mix(k,vec3(.90,.93,.95),f); vD=vec4(ao,wet,f,0.); vt=s; vT=(VIEW_MATRIX*vec4(T,0.)).xyz; NORMAL=(VIEW_MATRIX*vec4(Nf,0.)).xyz; }
	VERTEX=(VIEW_MATRIX*vec4(WP,1.)).xyz;
}
void fragment(){ ALBEDO=clamp(vK,0.,1.); ROUGHNESS=clamp(mix(.62,.50,vD.y),.3,1.); SPECULAR=clamp(.12+.05*vD.y,0.,1.); IRRADIANCE=vec4(max(vA,vec3(0.)),1.); NORMAL=normalize((FRONT_FACING?NORMAL:-NORMAL)+vec3(0.,0.,1e-5)); }
void light(){
	vec3 T=normalize(vT+vec3(0.,1e-5,0.)),L=LIGHT,V=VIEW; float TL=dot(T,L),TV=dot(T,V),sTL=sqrt(max(0.,1.-TL*TL)),wet=vD.y,nl=dot(NORMAL,L);
	vec3 Sw=LIGHT_COLOR*ATTENUATION*mix(clamp(vD.x,0.,1.),1.,.18);
	float df=mix(sTL,clamp(nl*.55+.45,0.,1.),.62); DIFFUSE_LIGHT+=Sw/PI*slon*df*(LIGHT_IS_DIRECTIONAL?1.:.9);
	float sTV=sqrt(max(0.,1.-TV*TV)),cs=sTV*sTL-TV*TL,sn=sTV*TL+TV*sTL,a1=cs*.99755+sn*.06994,a2=cs*.99500-sn*.09983,g=smoothstep(-.35,.5,nl)*(1.-vD.z);
	SPECULAR_LIGHT+=Sw*g*polysk*(pow(max(a1,0.),mix(46.,150.,wet))*(.030+.15*wet)+pow(max(a2,0.),12.)*ALBEDO*.17);
	if(plaszcz>0.){ vec3 H=normalize(L+V+vec3(0.,1e-5,0.)); float nh=max(dot(normalize(NORMAL),H),0.),fr=.35+.65*pow(clamp(1.-dot(H,V),0.,1.),3.); SPECULAR_LIGHT+=Sw*plaszcz*(1.-vD.z)*smoothstep(0.,.25,nl)*(pow(nh,60.)*.30+pow(nh,14.)*.05)*fr; }
	float back=pow(clamp(dot(-V,L)*.5+.5,0.,1.),3.); SPECULAR_LIGHT+=Sw*sqrt(max(ALBEDO,vec3(0.)))*ALBEDO*back*.55*smoothstep(.1,1.,vt);
}
