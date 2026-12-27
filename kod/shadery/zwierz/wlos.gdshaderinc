// Odczyt ulozonych pasm (futro.glsl). VERTEX: x = pasmo w bloku 0..63, y = punkt (moze byc ulamkowy krok), z = strona -1/0/1
uniform sampler2D tP : filter_nearest, repeat_disable; uniform sampler2D tA : filter_nearest, repeat_disable;
uniform vec3 bmin; uniform vec3 broz; uniform int pkt=7; uniform int szer1=512; uniform int szer2=1024; uniform float gr=0.0005; uniform float lod=1.0;
vec3 punkt(int i,int t){ return texelFetch(tP,ivec2((i%szer1)*pkt+t,i/szer1),0).xyz*broz+bmin; }
vec4 cecha(int i,int k){ return texelFetch(tA,ivec2((i%szer2)*5+k,i/szer2),0); }
