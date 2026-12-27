// Wspolne dla siatek ludzi: pozycja spoczynkowa w CUSTOM0 (xyz + normalna oktaedryczna w w), COLOR: r=AO, g=skalp, b=bujanie
#include "res://shadery/rdzen/sonda.gdshaderinc"
uniform vec3 buj = vec3(0.0);      // przesuniecie tkaniny w swiecie (m) na konce o COLOR.b=1
uniform float slonce_ao = 0.0;
varying vec3 pr; varying vec3 nr; varying vec3 sw;
vec3 okt(float f){ float a = floor(f / 4096.0); float b = f - a * 4096.0; vec2 e = vec2(a, b) / 4095.0 * 2.0 - 1.0; vec3 v = vec3(e, 1.0 - abs(e.x) - abs(e.y)); if (v.z < 0.0) v.xy = (1.0 - abs(v.yx)) * vec2(v.x >= 0.0 ? 1.0 : -1.0, v.y >= 0.0 ? 1.0 : -1.0); return normalize(v); }
vec3 rozp(vec2 t){ vec2 q = t * 2.0 - 1.0; return vec3(q, sqrt(max(0.0, 1.0 - dot(q, q)))); }
// zaburzenie normalnej w ukladzie pochodnych (bez stycznych): q = wspolrzedne tekstury
vec3 zab(vec3 N, vec3 P, vec2 q, vec2 d){ vec3 dx = dFdx(P), dy = dFdy(P); vec2 ux = dFdx(q), uy = dFdy(q); vec3 a = cross(dy, N), b = cross(N, dx); vec3 T = a * ux.x + b * uy.x, B = a * ux.y + b * uy.y; float m = inversesqrt(max(max(dot(T,T), dot(B,B)), 1e-20)); float s = sign(dot(dx, cross(dy, N))); return (T * d.x + B * d.y) * m * (s == 0.0 ? 1.0 : s); }
vec3 trojp(sampler2D t, float s, float k, vec3 N, vec3 P, vec3 p, vec3 n){ vec3 w = pow(abs(n), vec3(4.0)); w /= w.x + w.y + w.z; vec3 o = vec3(0.0); vec2 q;
	q = p.yz * s; o += zab(N, P, q, rozp(texture(t, q).rg).xy) * w.x; q = p.xz * s; o += zab(N, P, q, rozp(texture(t, q).rg).xy) * w.y; q = p.xy * s; o += zab(N, P, q, rozp(texture(t, q).rg).xy) * w.z; return normalize(N + o * k); }
