shader_type spatial;
render_mode unshaded,cull_back;
// Prawdziwe lustro: obraz z kamery za tafla (liniowy HDR); wycinek okno=(x0,y0,szer,wys) w metrach tafli
uniform sampler2D obraz:filter_linear,repeat_disable,hint_default_black; uniform vec4 okno; uniform float para=0.0; uniform sampler2D slad:filter_linear,repeat_disable,hint_default_black; uniform vec3 mleko=vec3(0.5);
varying vec3 ws;
float h(vec2 p){ return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453); }
float hc(vec2 p){ uvec2 q=uvec2(ivec2(floor(p))+8192); uint k=q.x*374761393u+q.y*668265263u; k=(k^(k>>13u))*1274126177u; return float((k^(k>>16u))&65535u)/65535.0; } // calkowite: sinus dawal rozne wartosci w sasiednich komorkach (widoczne kwadraty)
float n2(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.0-2.0*f); return mix(mix(hc(i),hc(i+vec2(1,0)),f.x),mix(hc(i+vec2(0,1)),hc(i+vec2(1,1)),f.x),f.y); }
void vertex(){ ws=(MODEL_MATRIX*vec4(VERTEX,1.0)).xyz; }
vec3 b(vec2 u){ return texture(obraz,vec2(u.x,1.0-u.y)).rgb; }
void fragment(){
	vec2 p=ws.xy; vec2 u=(p-okno.xy)/okno.zw; float kr=min(min(p.x-1.0,3.4-p.x),min(p.y-0.95,2.15-p.y)); vec2 of=vec2(0.0); if(kr<0.018) of=vec2(0.004); // faza szlifu
	float g=clamp(para*(1.25-0.35*n2(p*2.3)+0.25*(1.0-smoothstep(0.0,0.35,kr)))-0.12,0.0,1.0); g*=1.0-texture(slad,(p-vec2(1.0,0.95))/vec2(2.4,1.2)).r;
	// krople
	vec2 q=p*vec2(46.0,40.0); vec2 i=floor(q); vec2 c=vec2(h(i),h(i+7.3))*0.6+0.2; float rr=0.10+0.22*h(i+3.1); vec2 dd=fract(q)-c; float kp=smoothstep(rr,rr*0.7,length(dd))*step(h(i+1.7),para*0.8-0.18); of+=dd*kp*0.10;
	vec3 k; float R=g*(1.0-kp)*0.055; if(R<0.0006) k=b(u+of); else { k=vec3(0.0); float a=h(p*900.0)*6.283; for(int s=0;s<20;s++){ float r=sqrt((float(s)+0.5)/20.0)*R; a+=2.39996; k+=b(u+vec2(cos(a),sin(a)*2.0)*r); } k/=20.0; }
	float sm=n2(p*vec2(3.0,7.0))*n2(p*17.0); k=mix(k,mleko,g*(1.0-kp)*0.42+0.006+0.012*sm); ALBEDO=k*vec3(0.925,0.945,0.935)*(kr<0.0016?0.55:1.0);
}
