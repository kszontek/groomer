// Skora: rozpraszanie zalezne od koloru, mikrorelief w dwoch skalach (pory, bruzdki, "skorka pomaranczy"), polysk zalezny od miejsca, przeswit uszu i nosa
shader_type spatial;
render_mode cull_disabled, diffuse_lambert, specular_schlick_ggx, sss_mode_skin;
#include "wspolne.gdshaderinc"
uniform sampler2D tk : source_color, filter_linear_mipmap_anisotropic, repeat_enable;
uniform sampler2D tn : hint_normal, filter_linear_mipmap_anisotropic, repeat_enable;
uniform sampler2D det : filter_linear_mipmap_anisotropic, repeat_enable;
uniform vec3 kol : source_color = vec3(1.0); uniform vec3 wlos = vec3(0.05); uniform float rough = 0.48; uniform float pol = 1.0; uniform float nk = 0.0; uniform float sss = 0.35;
uniform float ds = 29.0; uniform float relief = 0.55; uniform float relief2 = 0.55; uniform float polysk = 1.0; uniform float oko_y = 0.031; uniform vec3 oczy = vec3(0.0, 0.03, 1.55); uniform float skala = 1.0; uniform float slonce = 0.64; uniform vec3 krew = vec3(0.55, 0.10, 0.045);
varying float vao; varying float vsk;
void vertex(){ pr = CUSTOM0.xyz; nr = okt(CUSTOM0.w); sw = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz; vao = COLOR.r; vsk = COLOR.g; }
// sonda rozlozona na wspolczynniki: jedna probka daje swiatlo rozproszone dla kilku normalnych i kierunek glownego swiatla wnetrza
void wsp(vec3 p, vec3 n, out vec3 c0, out vec3 cx, out vec3 cy, out vec3 cz){ if (sonda_moc < 0.001) { c0 = vec3(0.46, 0.42, 0.37); cx = vec3(0.05); cy = vec3(0.16); cz = vec3(0.04); return; } vec3 u = clamp((p + n * 0.08 - sonda_min) / sonda_roz, 0.0, 1.0); c0 = textureLod(sonda0, u, 0.0).rgb * sonda_moc; cx = textureLod(sondaX, u, 0.0).rgb * sonda_moc; cy = textureLod(sondaY, u, 0.0).rgb * sonda_moc; cz = textureLod(sondaZ, u, 0.0).rgb * sonda_moc; }
float plat(vec3 N, vec3 V, vec3 L, float r){ vec3 H = normalize(L + V); float nl = clamp(dot(N, L), 0.0, 1.0), nh = max(dot(N, H), 0.0), nv = max(dot(N, V), 0.05), vh = max(dot(V, H), 0.0), a = r * r, a2 = a * a, d = nh * nh * (a2 - 1.0) + 1.0; return a2 / (PI * d * d) * 0.5 / max(mix(2.0 * nl * nv, nl + nv, a), 1e-3) * (0.030 + 0.970 * pow(1.0 - vh, 5.0)) * nl; }
vec4 det3(float s, vec3 N, vec3 P, vec3 w, inout vec3 dn){ vec4 o = vec4(0.0), t; vec2 q; q = pr.yz * s; t = texture(det, q); o += t * w.x; dn += zab(N, P, q, t.rg * 2.0 - 1.0) * w.x; q = pr.xz * s + 0.37; t = texture(det, q); o += t * w.y; dn += zab(N, P, q, t.rg * 2.0 - 1.0) * w.y; if (w.z > 0.05) { q = pr.xy * s + 0.71; t = texture(det, q); o += t * w.z; dn += zab(N, P, q, t.rg * 2.0 - 1.0) * w.z; } return o / max(w.x + w.y + (w.z > 0.05 ? w.z : 0.0), 0.01); }
void fragment(){
	vec3 N0 = normalize(NORMAL), N = N0; float ao = mix(clamp(vao, 0.0, 1.0), 1.0, 0.22); float sk = clamp(vsk, 0.0, 1.0);
	vec4 t = texture(tk, UV); vec3 al = t.rgb * kol; float gl = 1.0 - sk;
	if (nk > 0.0) { vec3 q = rozp(texture(tn, UV).rg); N = normalize(N + zab(N, VERTEX, UV, q.xy) * nk); }
	vec3 w = pow(abs(nr), vec3(4.0)); w /= w.x + w.y + w.z; vec3 d1 = vec3(0.0), d2 = vec3(0.0); vec4 a = det3(ds, N, VERTEX, w, d1), b = det3(ds * 0.27, N, VERTEX, w, d2);
	N = normalize(N + (d1 * relief + d2 * relief2) * gl); float cav = mix(1.0, a.b * (0.55 + 0.45 * b.b), gl); float mo = (b.a - 0.5) * 2.0 * gl;
	al *= mix(vec3(1.0), vec3(0.80, 0.66, 0.60), (1.0 - cav) * 0.75); al *= 1.0 + mo * vec3(0.035, 0.085, 0.095); al = mix(al, wlos, sk * 0.90);
	if (!FRONT_FACING) { al *= vec3(0.25, 0.06, 0.05); ao *= 0.4; }
	mat3 iv = mat3(INV_VIEW_MATRIX); vec3 w0 = normalize(iv * normalize(mix(N0, N, 0.45))), w1 = normalize(iv * normalize(N0 + (N - N0) * 1.7));
	vec3 aoc = pow(vec3(ao), vec3(0.86, 1.03, 1.10)) * mix(vec3(1.0), vec3(1.0, 0.92, 0.88), 1.0 - cav); vec3 c0, cx, cy, cz; wsp(sw, w0, c0, cx, cy, cz); vec3 i0 = max(c0 + cx * w0.x + cy * w0.y + cz * w0.z, vec3(0.0)), i1 = max(c0 + cx * w1.x + cy * w1.y + cz * w1.z, vec3(0.0));
	// cienkie miejsca: malzowina ucha, platki i czubek nosa przepuszczaja swiatlo z tylu
	vec3 k = (pr - oczy) / skala; float ucho = smoothstep(0.066, 0.074, abs(pr.y) / skala) * smoothstep(-0.075, -0.05, k.z) * smoothstep(0.06, 0.035, k.z); float nos = smoothstep(0.022, 0.010, abs(pr.y) / skala) * smoothstep(-0.052, -0.040, k.z) * smoothstep(-0.012, -0.028, k.z) * smoothstep(0.006, 0.022, k.x);
	// mokry brzeg powiek (linia lzowa)
	vec2 kp = vec2(abs(pr.y) - oko_y, pr.z - oczy.z - 0.0004 * skala) / skala; kp.y += 9.0 * kp.x * kp.x; float mokro = smoothstep(1.42, 1.10, length(kp / vec2(0.0150, 0.0056))) * step(0.0, k.x + 0.02) * gl;
	float cien = max(ucho, nos * 0.35) * gl;
	ALBEDO = al; NORMAL = N; ROUGHNESS = clamp(mix(rough * (0.5 + t.a) + mo * 0.05 + (1.0 - cav) * 0.12, 0.75, sk) + (1.0 - ao) * 0.12, 0.05, 1.0); SPECULAR = clamp(0.5 * pol * smoothstep(0.12, 0.65, ao) * (0.35 + 0.65 * cav) * (1.0 - 0.85 * sk), 0.0, 1.0); METALLIC = 0.0;
	IRRADIANCE = vec4(vec3(i0.r, mix(i0.g, i1.g, 0.75), i1.b) * aoc, 1.0); SSS_STRENGTH = sss * (1.0 - sk);
	// polysk rozproszonego swiatla: jasniejsza strona wnetrza (okna, lampy) odbita w sebum, lamana porami
	vec3 V = normalize(iv * VIEW); const vec3 LU = vec3(0.3, 0.55, 0.15); vec3 g_ = vec3(dot(cx, LU), dot(cy, LU), dot(cz, LU)); float gm = length(g_) + 1e-4; vec3 LG = normalize(g_ / gm + vec3(0.0, 0.25, 0.0)); vec3 cg = max((cx * g_.x + cy * g_.y + cz * g_.z) / gm, vec3(0.0));
	vec3 w2 = normalize(iv * normalize(N0 + (N - N0) * (1.05 - 0.9 * mokro))); ROUGHNESS = mix(ROUGHNESS, 0.16, mokro); float r1 = mix(max(ROUGHNESS, 0.24) + 0.05, 0.17, mokro); vec3 sp = cg * 6.28 * (0.7 * plat(w2, V, LG, r1 * 1.12) + 0.3 * plat(w2, V, LG, r1 * 0.72)) + c0 * 1.1 * plat(w2, V, normalize(vec3(0.0, 1.0, 0.0) + V * 0.25), r1);
	sp *= polysk * pol * cav * smoothstep(0.20, 0.75, ao) * (1.0 - sk);
	EMISSION = sp + max(c0 - cx * w0.x - cy * w0.y - cz * w0.z, vec3(0.0)) * krew * cien * 0.16; BACKLIGHT = vec3(cien, 0.0, 0.0);
}
void light(){
	vec3 N = NORMAL; float nd = dot(N, LIGHT); vec3 W = vec3(0.30, 0.13, 0.08);
	// slonce (jedyne swiatlo kierunkowe): jasna skora odbija go mniej, zeby nie wychodzila poza biel; lampy bez zmian
	vec3 LC = LIGHT_COLOR; if (LIGHT_IS_DIRECTIONAL) { float la = dot(ALBEDO, vec3(0.3, 0.6, 0.1)); LC *= slonce / (1.0 + 2.6 * max(la - 0.03, 0.0)) * mix(vec3(0.62, 0.78, 0.88), vec3(1.0), smoothstep(0.06, 0.26, la)); W *= 0.6; } vec3 df = clamp((vec3(nd) + W) / (1.0 + W), 0.0, 1.0); df = pow(df, vec3(1.25));
	vec3 sc = pow(vec3(max(ATTENUATION, 1e-4)), vec3(0.78, 1.0, 1.08)); DIFFUSE_LIGHT += df * sc * LC / PI;
	vec3 H = normalize(LIGHT + VIEW); float nh = max(dot(N, H), 0.0), nl = max(nd, 0.0), nv = max(dot(N, VIEW), 0.02), vh = max(dot(VIEW, H), 0.0); float F = 0.028 + 0.972 * pow(1.0 - vh, 5.0); float s = 0.0;
	for (int i = 0; i < 2; i++) { float r = i == 0 ? ROUGHNESS : ROUGHNESS * 0.62; float a = r * r, a2 = a * a, d = nh * nh * (a2 - 1.0) + 1.0; float V = 0.5 / max(mix(2.0 * nl * nv, nl + nv, a), 1e-3); s += (i == 0 ? 0.72 : 0.28) * a2 / (PI * d * d) * V * F; }
	SPECULAR_LIGHT += s * nl * ATTENUATION * LC * SPECULAR_AMOUNT;
	float tr = pow(clamp(dot(VIEW, -LIGHT) * 0.5 + 0.5, 0.0, 1.0), 4.0); DIFFUSE_LIGHT += (vec3(1.0, 0.25, 0.12) * tr * 0.10 + vec3(1.0, 0.20, 0.08) * BACKLIGHT.r * (0.25 + 0.75 * clamp(-nd, 0.0, 1.0)) * 0.55) * ATTENUATION * LC / PI;
}
