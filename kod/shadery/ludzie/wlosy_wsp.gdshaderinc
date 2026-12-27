#include "res://shadery/rdzen/sonda.gdshaderinc"
uniform sampler2D pk : filter_nearest, repeat_disable; uniform vec3 plo; uniform vec3 pro; uniform int kp = 14; uniform float szer = 0.001; uniform vec3 srodek;
uniform mat4 mg; uniform mat4 mt; uniform vec3 buj = vec3(0.0); uniform float ile = 1.0; uniform float ilosc = 1.0; uniform float gest = 1.0; // gest: najwiekszy rysowany udzial wlosow z bliska
 uniform float buj_z = 0.0;
uniform vec3 kol = vec3(0.05); uniform vec3 kon = vec3(0.1); uniform vec3 siwa = vec3(0.5); uniform float polysk = 1.0; uniform float nasada = 0.006; uniform float koniec = 1.0; uniform float krycie = 1.0; uniform float zweza = 2.2;
varying vec4 va; varying vec3 vt; varying vec3 vs; varying vec3 vn; varying float vp; varying float vk; varying float vm; varying float vao; varying flat float vlos;
// w: starszy bajt = udzial tulowia, mlodszy = wypieczone zacienienie w chmurze wlosow
vec4 pun(int k, int id, out float ao){ ivec2 r = textureSize(pk, 0); int i = id * kp + k; vec4 q = texelFetch(pk, ivec2(i % r.x, i / r.x), 0); float w = floor(q.w * 65535.0 + 0.5); float hi = floor(w / 256.0); ao = (w - hi * 256.0) / 255.0; vec3 p = plo + q.xyz * pro; vec3 a = (mg * vec4(p, 1.0)).xyz, b = (mt * vec4(p, 1.0)).xyz; float s = smoothstep(0.02, 0.34, buj_z - p.z); return vec4(mix(a, b, hi / 255.0) + buj * s, 1.0); }
void vertex(){
	int id = INSTANCE_ID, k = int(VERTEX.y + 0.5); vec4 A = INSTANCE_CUSTOM; float t = VERTEX.y / float(kp - 1); float o0, o1, o2;
	vec3 P = pun(k, id, o0).xyz, a = pun(max(k - 1, 0), id, o1).xyz, b = pun(min(k + 1, kp - 1), id, o2).xyz; vec3 T = normalize(b - a + 1e-7);
	vec3 Pv = (VIEW_MATRIX * vec4(P, 1.0)).xyz, Tv = mat3(VIEW_MATRIX) * T; bool orto = PROJECTION_MATRIX[3][3] > 0.5; vec3 V = orto ? vec3(0.0, 0.0, 1.0) : normalize(-Pv); vec3 bok = normalize(cross(Tv, V) + 1e-7);
	vm = t * distance(a, b) / float(min(k + 1, kp - 1) - max(k - 1, 0)) * float(kp - 1); vlos = fract(float(id) * 0.61803399);
	float w = szer * (0.55 + 0.8 * A.w) * (1.0 - 0.72 * pow(t, zweza)); float px = orto ? 0.0 : -Pv.z * 2.0 / (abs(PROJECTION_MATRIX[1][1]) * VIEWPORT_SIZE.y);
	// dalej od kamery mniej wlosow, za to grubszych (to samo pokrycie)
	float pc = orto ? 0.0 : length((VIEW_MATRIX * mg * vec4(srodek, 1.0)).xyz) * 2.0 / (abs(PROJECTION_MATRIX[1][1]) * VIEWPORT_SIZE.y); float kr = clamp(szer * PROG / max(pc, 1e-6), MINI * gest, gest) * ile; w /= pow(max(kr / gest, 0.02), 0.85);
	
#ifdef ALFA
	float w2 = max(w, px * NAJM);
#else
	float w2 = max(w, px * NAJM * (1.0 - 0.42 * smoothstep(0.55, 1.0, t)));       // konce dorysowuje warstwa polprzezroczysta
#endif
	 vk = clamp(w / w2, 0.0, 1.0); w = w2;
	VERTEX = Pv + bok * VERTEX.x * w; if (float(id) > kr * ilosc) VERTEX = vec3(0.0, 0.0, 1e4); vec3 c = (mg * vec4(srodek, 1.0)).xyz; vn = normalize(P - c); vt = T; vs = P; va = vec4(t, A.xyz); vp = VERTEX.x; vao = o0; NORMAL = normalize(mat3(VIEW_MATRIX) * vn);
}
void fragment(){
	vec3 V = normalize((INV_VIEW_MATRIX * vec4(VIEW, 0.0)).xyz), T = normalize(vt), N = normalize(vn); float t = va.x;
	float w = clamp(0.02 + 0.36 * va.z + 0.30 * (va.w - 0.2) + 0.24 * t * t, 0.0, 1.0); vec3 k = mix(kol, kon, w) * (1.15 + 0.40 * va.w); k = mix(vec3(dot(k, vec3(0.30, 0.55, 0.15))), k, 0.86); k = mix(k, siwa * (0.8 + 0.3 * vlos), va.y);
	float ao = clamp(vao, 0.0, 1.0); ao = mix(ao, sqrt(ao), 0.35); float TV = dot(T, V); vec3 Nf = normalize(N * 0.75 + (V - T * TV) * 0.6);
	T = normalize(T + N * (fract(vlos * 17.31 + va.w * 5.7) - 0.5) * 0.22);
#ifdef ALFA
	float e = 1.0 - smoothstep(0.30, 0.5, abs(vp)) * 0.8; ALPHA = clamp(vk * e * krycie * smoothstep(-0.001, nasada, vm) * mix(1.0, 1.0 - smoothstep(0.62, 1.0, t) * 0.85, koniec), 0.0, 1.0);
#endif
	ALBEDO = k; NORMAL = normalize((VIEW_MATRIX * vec4(Nf, 0.0)).xyz); ROUGHNESS = 0.42; SPECULAR = 0.22 * polysk * ao * pow(max(0.0, 1.0 - TV * TV), 1.5); BACKLIGHT = (VIEW_MATRIX * vec4(T, 0.0)).xyz * 0.5 + 0.5; METALLIC = 0.0;
	// swiatlo rozproszone wielokrotnie w jasnych wlosach: mniej czerni w glebi
	vec3 gl = mix(vec3(ao), vec3(1.0), clamp(sqrt(k) * 0.30, 0.0, 0.5) * (1.0 - ao)); vec3 roz = sonda(vs, normalize(mix(Nf, V, 0.12))) * gl * k;
	// polysk od rozproszonego swiatla z gory (lampy, sufit): jasniejszy pas na czubku i na falach
	float hu = asin(clamp(T.y, -1.0, 1.0)) + asin(clamp(TV, -1.0, 1.0)); float up = smoothstep(-0.35, 0.55, Nf.y + 0.25); vec3 ug = sonda(vs, normalize(vec3(0.0, 1.0, 0.0) + V * 0.35)); float q1 = (hu - 0.08) / 0.24, q2 = (hu + 0.18) / 0.42; EMISSION = roz + ug * ao * ao * up * polysk * (exp(-0.5 * q1 * q1) * 0.075 + exp(-0.5 * q2 * q2) * sqrt(k) * 0.085) * (0.6 + 0.8 * vlos);
}
void light(){
	vec3 LC = LIGHT_COLOR * (LIGHT_IS_DIRECTIONAL ? 0.42 : 1.0);       // slonce: ciemne wlosy nie robia sie rude, jasne nie wychodza poza biel; lampy bez zmian
	vec3 T = normalize(BACKLIGHT * 2.0 - 1.0); float TL = dot(T, LIGHT), TV = dot(T, VIEW), sT = sqrt(max(0.0, 1.0 - TL * TL)); float nl = dot(NORMAL, LIGHT); float ao = mix(0.35, 1.0, vao); float s = ATTENUATION;
	float df = mix(sT, clamp(nl * 0.62 + 0.38, 0.0, 1.0), 0.68); DIFFUSE_LIGHT += df * s * ao * LC / PI;
	// dwa platy polysku: odbicie od luski (bialy, przesuniety ku nasadzie) i po przejsciu przez wlos (w kolorze wlosa, ku koncom, szerszy)
	float h = asin(clamp(TV, -1.0, 1.0)) + asin(clamp(TL, -1.0, 1.0)); float g = smoothstep(-0.30, 0.45, nl) * ao; float x1 = (h - 0.10) / 0.17, x2 = (h + 0.16) / 0.34; float fr = 0.6 + 1.6 * pow(1.0 - clamp(dot(normalize(VIEW + LIGHT), VIEW), 0.0, 1.0), 3.0);
	SPECULAR_LIGHT += LC / PI * s * g * polysk * (exp(-0.5 * x1 * x1) * 0.11 * fr + exp(-0.5 * x2 * x2) * sqrt(ALBEDO) * ALBEDO * 1.15);
	float bk = pow(clamp(dot(-VIEW, LIGHT) * 0.5 + 0.5, 0.0, 1.0), 5.0); DIFFUSE_LIGHT += (sqrt(ALBEDO) + 0.05) * bk * 1.1 * s * vao * LC / PI;
}
