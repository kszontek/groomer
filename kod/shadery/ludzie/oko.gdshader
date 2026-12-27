shader_type spatial;
render_mode diffuse_lambert, specular_schlick_ggx;
#include "wspolne.gdshaderinc"
uniform sampler2D tk : source_color, filter_linear_mipmap_anisotropic; uniform vec3 srodek = vec3(0.0); uniform float powieka = 0.0; uniform vec3 ir_w : source_color = vec3(0.47, 0.28, 0.14); uniform vec3 ir_z : source_color = vec3(0.29, 0.165, 0.095); uniform float zrenica = 0.33;
varying vec3 vw;
float los1(float x){ return fract(sin(x * 91.17) * 43758.5453); }
float szum1(float x, float okr){ float i = floor(x), f = fract(x); f = f * f * (3.0 - 2.0 * f); return mix(los1(mod(i, okr)), los1(mod(i + 1.0, okr)), f); }
float los2(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
float szum2(vec2 p){ vec2 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f); return mix(mix(los2(i), los2(i + vec2(1.0, 0.0)), f.x), mix(los2(i + vec2(0.0, 1.0)), los2(i + vec2(1.0)), f.x), f.y); }
void vertex(){ vw = inverse(mat3(MODEL_MATRIX)) * (CAMERA_POSITION_WORLD - (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz); pr = CUSTOM0.xyz; nr = okt(CUSTOM0.w); sw = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz; }
void fragment(){
	float dz = pr.z - srodek.z, dy = abs(pr.y) - srodek.y; vec3 al = texture(tk, UV).rgb;
	float g = smoothstep(-0.0036, 0.0040, dz + powieka * 0.007 - 14.0 * dy * dy), d = smoothstep(-0.0028, -0.0068, dz), b = smoothstep(0.0050, 0.0115, abs(dy)); float ao = (1.0 - 0.74 * g) * (1.0 - 0.34 * d) * (1.0 - 0.46 * b);
	// teczowka liczona z kata od osi oka (ostra z bliska): zrenica, wlokna, jasniejszy pierscien, ciemny rabek; paralaksa pod rogowka
	vec3 e = vec3(pr.x - srodek.x, pr.y - sign(pr.y) * srodek.y, dz); e /= length(e); vec2 q = e.yz - normalize(vw).yz * 0.055 * smoothstep(0.42, 0.1, length(e.yz)); float R = length(q) / 0.375, fi = atan(q.y, q.x) / TAU + 0.5;
	float w1 = szum1(fi * 90.0 + R * 1.5, 90.0), w2 = szum1(fi * 210.0 - R * 2.0, 210.0), w3 = szum1(fi * 26.0 + 3.0, 26.0); float wl = 0.45 * w1 + 0.35 * w2 + 0.20 * w3; float kol_ = zrenica + 0.24 + 0.09 * w3 + 0.05 * w1;
	vec3 ir = mix(ir_w, ir_z, smoothstep(kol_ - 0.10, kol_ + 0.07, R)) * (0.55 + 0.95 * wl); ir = mix(vec3(dot(ir, vec3(0.3, 0.55, 0.15))), ir, 0.78) * 0.46; ir *= 1.0 - 0.78 * smoothstep(0.72, 1.0, R); ir *= 1.0 - 0.45 * smoothstep(zrenica + 0.10, zrenica, R); ir *= 0.80 + 0.50 * smoothstep(0.5, -0.8, q.y / 0.375); ir = mix(ir, vec3(0.004), 1.0 - smoothstep(zrenica - 0.025, zrenica + 0.025, R));
	float bi = smoothstep(0.89, 1.10, length(e.yz) / 0.375); float jas = dot(al, vec3(0.3, 0.59, 0.11)); vec3 bl = mix(vec3(0.44, 0.395, 0.365), vec3(0.40, 0.245, 0.215), smoothstep(0.004, 0.0125, abs(dy))) * mix(1.0, clamp(jas / 0.52, 0.6, 1.1), smoothstep(1.25, 1.5, length(e.yz) / 0.375)); float rr = length(e.yz) / 0.375; vec2 sv = vec2(e.z * 21.0, abs(e.y) * 4.5) + sign(pr.y) * 7.0; sv.x += 2.2 * szum2(e.yz * 11.0); float zy = 1.0 - abs(2.0 * szum2(sv) - 1.0), zy2 = 1.0 - abs(2.0 * szum2(sv * vec2(2.3, 1.7) + 3.1) - 1.0);
	bl *= mix(vec3(1.0), vec3(1.0, 0.95, 0.86), szum2(e.yz * 6.0 + 5.0) * 0.8); bl = mix(bl, vec3(0.36, 0.13, 0.10), (smoothstep(0.90, 0.995, zy) * 0.62 + smoothstep(0.93, 1.0, zy2) * 0.36) * smoothstep(1.12, 1.75, rr)); bl *= 0.86 + 0.14 * smoothstep(1.0, 1.35, rr); al = mix(ir, bl, bi);
	vec3 wn = normalize((INV_VIEW_MATRIX * vec4(normalize(NORMAL), 0.0)).xyz);
	ALBEDO = al; ROUGHNESS = 0.06; SPECULAR = 0.36 * (1.0 - 0.85 * g); IRRADIANCE = vec4(sonda(sw, wn) * ao, 1.0); AO = 1.0;
	// odblask okna: miekki prostokat z gory z boku (rogowka), jasnosc z otoczenia
	vec3 Rf = reflect(-VIEW, normalize(NORMAL)); vec2 o = Rf.xy - vec2(-0.26, 0.36); float okno = smoothstep(0.125, 0.105, abs(o.x)) * smoothstep(0.155, 0.130, abs(o.y)) * smoothstep(0.005, 0.016, abs(o.x + 0.005)) * (0.35 + 0.65 * smoothstep(0.004, 0.014, abs(o.y - 0.03))); vec2 o2 = Rf.xy - vec2(0.38, 0.30); float lampa = smoothstep(0.20, 0.0, length(o2 * vec2(0.8, 1.6)));
	vec3 os = sonda(sw, vec3(0.0, 0.6, 0.8)); EMISSION = os * (okno * 2.7 + lampa * 0.30) * (1.0 - 0.80 * smoothstep(0.35, 1.0, g));
	SSS_STRENGTH = 0.0;
}
