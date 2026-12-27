shader_type spatial;
render_mode cull_disabled, diffuse_burley, specular_schlick_ggx;
#include "wspolne.gdshaderinc"
uniform sampler2D tk : source_color, filter_linear_mipmap_anisotropic, repeat_enable, hint_default_white;
uniform sampler2D tn : hint_normal, filter_linear_mipmap_anisotropic, repeat_enable;
uniform sampler2D splot : hint_normal, filter_linear_mipmap_anisotropic, repeat_enable;
uniform sampler2D faldy : hint_normal, filter_linear_mipmap_anisotropic, repeat_enable;
uniform vec3 kol : source_color = vec3(1.0); uniform float rough = 0.85; uniform float nk = 0.0; uniform float spl_s = 14.0; uniform float spl_k = 0.0; uniform float fal_s = 2.4; uniform float fal_k = 0.0; uniform float meszek = 0.2; uniform float pol = 1.0; uniform float lateks = 0.0; uniform vec4 pacha0 = vec4(0.0); uniform vec4 pacha1 = vec4(0.0);
varying float vao; varying float bs; varying float f0;
// nogi pod fartuchem: biodro, kolano, kostka (w = promien nogawki) dla prawej i lewej; material jest wypychany na zewnatrz
uniform vec4 nogi[6]; uniform float zderz_nog = 0.0;
vec3 z_noga(vec3 p, vec3 n, float dr, vec4 a, vec4 b){ vec3 d = b.xyz - a.xyz; float t = clamp(dot(p - a.xyz, d) / dot(d, d), 0.0, 1.0); float r = mix(a.w, b.w, t) + 0.022 + dr; vec3 w = p - a.xyz - d * t; float e = dot(w, w) - r * r; if (e >= 0.0) return p; vec3 k = normalize(normalize(w + n * 0.002) + n * 3.0); float c = dot(w, k), s = min(sqrt(max(c * c - e, 0.0)) - c, 0.25); return p + k * s * smoothstep(0.0, 0.020, s); }
void vertex(){ pr = CUSTOM0.xyz; nr = okt(CUSTOM0.w); vao = COLOR.r; float b = COLOR.b; if (zderz_nog > 0.0) { vec3 n = normalize(vec3(pr.xy + vec2(0.03, 0.0), 0.0)), p0 = VERTEX; float dr = (dot(nr, n) < 0.0 ? -0.0025 : 0.0) + zderz_nog - 1.0; for (int i = 0; i < 6; i += 3) { VERTEX = z_noga(VERTEX, n, dr, nogi[i], nogi[i + 1]); VERTEX = z_noga(VERTEX, n, dr, nogi[i + 1], nogi[i + 2]); } VERTEX = mix(p0, VERTEX, smoothstep(0.02, 0.35, b)); } VERTEX += (inverse(mat3(MODEL_MATRIX)) * buj) * b * b; sw = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz; }
float hs(vec3 p){ p = fract(p * vec3(0.1031, 0.1030, 0.0973)); p += dot(p, p.yxz + 33.33); return fract((p.x + p.y) * p.z); }
float trz(vec3 p){ vec3 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f); vec2 e = vec2(0.0, 1.0); return mix(mix(mix(hs(i), hs(i + e.yxx), f.x), mix(hs(i + e.xyx), hs(i + e.yyx), f.x), f.y), mix(mix(hs(i + e.xxy), hs(i + e.yxy), f.x), mix(hs(i + e.xyy), hs(i + e.yyy), f.x), f.y), f.z); }
void fragment(){
	vec3 N = normalize(NORMAL); float ao = clamp(vao, 0.0, 1.0); { vec3 a = (pr - pacha0.xyz) / vec3(0.13, 0.12, 0.17), b = (pr - pacha1.xyz) / vec3(0.13, 0.12, 0.17); float w = max(pacha0.w * exp(-dot(a, a)), pacha1.w * exp(-dot(b, b))); ao = mix(ao, max(ao, 0.78), clamp(w * 1.6, 0.0, 1.0)); } if (!FRONT_FACING) ao *= 0.55;
	vec3 al = texture(tk, UV).rgb * kol;
	if (nk > 0.0) N = normalize(N + zab(N, VERTEX, UV, rozp(texture(tn, UV).rg).xy) * nk);
	if (fal_k > 0.0) N = trojp(faldy, fal_s, fal_k, N, VERTEX, pr, nr);
	vec3 Ng = N;
	if (spl_k > 0.0) N = trojp(splot, spl_s, spl_k, N, VERTEX, pr, nr);
	float nv = max(dot(N, VIEW), 0.0); al += al * pow(1.0 - nv, 3.0) * meszek;
	vec3 wn = normalize((INV_VIEW_MATRIX * vec4(N, 0.0)).xyz); vec3 irr = sonda(sw, wn) * ao;
	if (lateks > 0.0) al = mix(al, al * vec3(1.0, 0.86, 0.76), 0.55 * lateks * nv * nv); if (lateks > 0.0) irr += sonda(sw, -wn) * vec3(1.0, 0.8, 0.6) * 0.14 * lateks;
	ALBEDO = al; NORMAL = N; ROUGHNESS = rough; SPECULAR = 0.5 * pol * smoothstep(0.1, 0.7, ao); IRRADIANCE = vec4(irr, 1.0); BACKLIGHT = al * 0.35 * lateks; bs = 1.0 / (1.0 + mix(2.9, 6.0, lateks) * max(0.0, dot(al, vec3(0.3, 0.6, 0.1)) - mix(0.24, 0.34, lateks))); // bs: ile slonca dostaje jasna tkanina i rekawiczka
	if (lateks > 0.0) { float pud = trz(pr * 34.0) * 0.6 + trz(pr * 110.0) * 0.4; ROUGHNESS = mix(rough * 0.62, rough * 1.30, smoothstep(0.35, 0.75, pud)); SPECULAR = 0.62 * smoothstep(0.1, 0.6, ao); vec3 R = (INV_VIEW_MATRIX * vec4(reflect(-VIEW, N), 0.0)).xyz; EMISSION = sonda(sw, normalize(R)) * (0.05 + 0.60 * pow(1.0 - nv, 5.0)) * ao * ao * 1.5 * lateks; vec3 Lg = normalize(vec3(0.25, 1.0, 0.1)); float rl = max(dot(normalize(R), Lg), 0.0); EMISSION += sonda(sw, Lg) * (0.16 * pow(rl, 22.0) + 0.10 * pow(rl, 90.0)) * mix(1.25, 0.35, smoothstep(0.35, 0.75, pud)) * ao * ao * lateks; }
	f0 = 0.16 * SPECULAR * SPECULAR;
}
// swiatlo jak wbudowane (Burley + Schlick-GGX), tylko slonce (jedyne kierunkowe) mnozone przez bs: lampy w salonie bez zmian
void light(){
	vec3 N = NORMAL, H = normalize(VIEW + LIGHT); float nd = dot(N, LIGHT), nl = clamp(nd, 0.0, 1.0), nv = max(abs(dot(N, VIEW)), 1e-4), nh = clamp(dot(N, H), 0.0, 1.0), lh = clamp(dot(LIGHT, H), 0.0, 1.0); vec3 LC = LIGHT_COLOR * (LIGHT_IS_DIRECTIONAL ? bs : 1.0);
	float fd = 2.0 * lh * lh * ROUGHNESS - 0.5, l5 = pow(1.0 - nl, 5.0), v5 = pow(1.0 - nv, 5.0), d = (1.0 + fd * v5) * (1.0 + fd * l5) * nl / PI; DIFFUSE_LIGHT += LC * d * ATTENUATION + LC * (vec3(1.0 / PI) - d) * BACKLIGHT * ATTENUATION;
	float a = ROUGHNESS * ROUGHNESS, a2 = a * a, q = nh * nh * (a2 - 1.0) + 1.0, D = a2 / (PI * q * q), V = 0.5 / max(mix(2.0 * nl * nv, nl + nv, a), 1e-3), F = f0 + (clamp(50.0 * f0, 0.0, 1.0) - f0) * pow(1.0 - lh, 5.0); SPECULAR_LIGHT += LC * D * V * F * nl * ATTENUATION * SPECULAR_AMOUNT;
}
