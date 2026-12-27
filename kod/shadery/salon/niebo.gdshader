shader_type sky;
uniform vec3 jasn=vec3(1.0); uniform vec3 slonce=vec3(0.8,0.46,0.42); uniform vec3 ks=vec3(1.0); uniform float nis=0.5;
uniform float dwor=0.0; // widok z ulicy: glebszy blekit i chmury
float los(vec2 p){ uvec2 q=uvec2(ivec2(p)+4096); uint h=q.x*374761393u+q.y*668265263u; h=(h^(h>>13u))*1274126177u; return float((h^(h>>16u))&65535u)/65535.0; }
float szum(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.0-2.0*f); return mix(mix(los(i),los(i+vec2(1,0)),f.x),mix(los(i+vec2(0,1)),los(i+vec2(1,1)),f.x),f.y); }
float chm(vec2 p){ float s=0.0,a=0.5; for(int i=0;i<6;i++){ s+=a*szum(p); p=mat2(vec2(1.62,1.18),vec2(-1.18,1.62))*p+7.3; a*=0.5; } return s; }
void sky(){ float h=clamp(EYEDIR.y,0.0,1.0); vec3 a=mix(vec3(3.2,3.0,2.75),vec3(1.0,1.45,2.2),pow(h,0.55)); a=mix(a,a*vec3(1.25,0.82,0.55),nis*(1.0-h)*0.8); if(dwor>0.0&&!AT_CUBEMAP_PASS){ vec3 z=mix(vec3(2.35,2.60,2.85),vec3(0.30,0.72,1.62),pow(h,0.48)); vec2 q=EYEDIR.xz/(h+0.16)*vec2(1.0,0.75); float c=chm(q*1.15+vec2(3.1,8.4)); float g=smoothstep(0.47,0.72,c)*smoothstep(0.02,0.20,h); float w=clamp(0.5+2.2*(c-chm(q*1.15+vec2(3.1,8.4)+normalize(slonce.xz+1e-4)*0.16)),0.0,1.0); z=mix(z,mix(vec3(2.0,2.12,2.3),vec3(3.7,3.6,3.4),w),g*0.9); z=mix(z,z*vec3(1.35,0.86,0.62),nis*(1.0-h)*0.8); a=mix(a,z,dwor); }
	float s=max(dot(EYEDIR,normalize(slonce)),0.0); COLOR=a*jasn+ks*(pow(s,8.0)*1.2+pow(s,90.0)*5.0); }
