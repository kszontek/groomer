// Skinning: B = 3 wiersze macierzy na kosc; CUSTOM0 = numery kosci /255, CUSTOM1 = wagi
uniform vec4 B[132];
void skora(inout vec3 v,inout vec3 n,vec4 ci,vec4 cw){
	ivec4 i=ivec4(ci*255.+.5)*3; cw/=max(dot(cw,vec4(1.)),.001); vec4 a=B[i.x]*cw.x+B[i.y]*cw.y+B[i.z]*cw.z+B[i.w]*cw.w,b=B[i.x+1]*cw.x+B[i.y+1]*cw.y+B[i.z+1]*cw.z+B[i.w+1]*cw.w,c=B[i.x+2]*cw.x+B[i.y+2]*cw.y+B[i.z+2]*cw.z+B[i.w+2]*cw.w;
	vec4 p=vec4(v,1.); v=vec3(dot(a,p),dot(b,p),dot(c,p)); n=normalize(vec3(dot(a.xyz,n),dot(b.xyz,n),dot(c.xyz,n))+vec3(0.,1e-5,0.));
}
