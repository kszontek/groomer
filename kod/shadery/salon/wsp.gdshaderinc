// Wspolne parametry materialu salonu (tekstury opcjonalne; skala UV jest juz w siatce)
uniform vec3 kolor=vec3(0.5); uniform float szorst:hint_range(0,1.2)=0.5; uniform float metal:hint_range(0,1)=0.0; uniform float sila_n=1.0;
uniform bool jest_k=false; uniform bool jest_n=false; uniform bool jest_a=false;
uniform sampler2D tk:source_color,filter_linear_mipmap_anisotropic,repeat_enable,hint_default_white;
uniform sampler2D tn:filter_linear_mipmap_anisotropic,repeat_enable,hint_normal;
uniform sampler2D ta:filter_linear_mipmap_anisotropic,repeat_enable,hint_default_white;
// normalna z mapy bez stycznych w siatce (pochodne ekranowe); uklad widoku
vec3 norm_mapy(vec3 P,vec3 N,vec2 uv,float k){
	vec3 dp1=dFdx(P),dp2=dFdy(P); vec2 d1=dFdx(uv)*vec2(1.0,-1.0),d2=dFdy(uv)*vec2(1.0,-1.0); vec3 a=cross(dp2,N),b=cross(N,dp1); vec3 T=a*d1.x+b*d2.x,B=a*d1.y+b*d2.y;
	float m=inversesqrt(max(dot(T,T),dot(B,B))+1e-20); vec3 n; n.xy=(texture(tn,uv).xy*2.0-1.0)*k; n.z=sqrt(max(0.02,1.0-dot(n.xy,n.xy))); return normalize(T*m*n.x+B*m*n.y+N*n.z);
}
