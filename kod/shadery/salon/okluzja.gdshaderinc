// Analityczna okluzja od ruchomych kapsul (Okluzja.cs): 60x51 komorek po 0.25 m, 4 pietra, do 24 kapsul w komorce
uniform sampler2D okl:filter_nearest,repeat_disable; uniform highp sampler2D okl_s:filter_nearest,repeat_disable; uniform float okl_moc=2.0;
float okluzja(vec3 p,vec3 n,int tryb,out float styk){ styk=0.0; // styk: 1 przy samej powierzchni kapsuly, 0 od ok. 6 cm
	ivec2 c=ivec2(floor((p.xz-vec2(-6.3,-5.65))/0.25)); if(okl_moc<=0.0||c.x<0||c.y<0||c.x>59||c.y>50) return 1.0;
	int w=p.y<0.42?0:(p.y<0.80?1:(p.y<1.25?2:3)); ivec2 o=ivec2(c.x*6,c.y+w*51); float s=1.0; p+=n*0.002;
	for(int i=0;i<6;i++){ vec4 q=texelFetch(okl_s,o+ivec2(i,0),0);
		for(int j=0;j<4;j++){ if(q[j]<-0.5) return okl_moc<=0.0?1.0:0.16+0.84*pow(s,okl_moc); int k=int(q[j]+0.5); vec4 b=texelFetch(okl,ivec2(k,1),0); if(tryb==1&&b.w<0.0) continue; vec4 a=texelFetch(okl,ivec2(k,0),0); if(a.w<0.0){ if(tryb==2) continue; a.w=-a.w; } // promien<0: mebel (sam siebie nie zaslania)
			vec3 u=b.xyz-a.xyz,d=a.xyz-p; float uu=dot(u,u),t=uu>1e-8?clamp(-dot(d,u)/uu,0.0,1.0):0.0; d+=u*t; float l2=dot(d,d),z=abs(b.w); if(l2>=z*z) continue;
			float l=max(sqrt(l2),1e-4),h=max(l/a.w,1.0),nl=dot(n,d)/l,L=sqrt(uu);
			float e=L/(L+2.0*l)*(1.0-abs(dot(u,d))/max(L*l,1e-5)); // dluga kapsula zaslania wiecej niz kula
			float hn=nl*h,oc=hn>1.0?nl/(h*h):pow(clamp(0.5*(hn+1.0)/(h*h),0.0,1.0),1.5); // kula ucieta horyzontem
			float f=1.0-l2/(z*z); styk=max(styk,(1.0-smoothstep(0.0,1.0,(l-a.w)/min(0.065,a.w*1.5)))*(b.w<0.0?0.45:1.0)); s*=1.0-clamp(oc*pow(h,e),0.0,1.0)*f*f*0.93; } }
	return okl_moc<=0.0?1.0:0.16+0.84*pow(s,okl_moc);
}
