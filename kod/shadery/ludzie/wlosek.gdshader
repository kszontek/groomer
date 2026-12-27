// Brwi i rzesy: os wloska z siatki (NORMAL = styczna, COLOR.r = promien/0.2 mm, COLOR.g = los), szerokosc w pikselach z zanikiem krycia
shader_type spatial;
render_mode cull_disabled, blend_mix, depth_draw_never, diffuse_lambert, specular_schlick_ggx, skip_vertex_transform;
#include "res://shadery/rdzen/sonda.gdshaderinc"
uniform vec3 kol = vec3(0.03); uniform float krycie = 1.0; uniform float miekkosc = 1.0;
varying vec2 u; varying float vk; varying float lo; varying vec3 sw;
void vertex(){
	vec3 P = (MODELVIEW_MATRIX * vec4(VERTEX, 1.0)).xyz, T = normalize(mat3(MODELVIEW_MATRIX) * NORMAL); bool orto = PROJECTION_MATRIX[3][3] > 0.5; vec3 V = orto ? vec3(0.0, 0.0, 1.0) : normalize(-P);
	float px = orto ? 0.0 : -P.z * 2.0 / (abs(PROJECTION_MATRIX[1][1]) * VIEWPORT_SIZE.y); float w = COLOR.r * 0.0004, w2 = max(w, px * 1.2); vk = clamp(w / w2 * 1.25, 0.0, 1.0); u = UV; lo = COLOR.g;
	sw = (INV_VIEW_MATRIX * vec4(P, 1.0)).xyz; VERTEX = P + normalize(cross(T, V) + 1e-6) * (UV.x - 0.5) * w2 + V * 0.0004; NORMAL = normalize(V + vec3(0.0, 0.25, 0.0));
}
void fragment(){ float e = smoothstep(0.0, 0.4, 0.5 - abs(u.x - 0.5)); vec3 wn = normalize((INV_VIEW_MATRIX * vec4(NORMAL, 0.0)).xyz); ALBEDO = kol * (0.75 + 0.55 * lo); ROUGHNESS = 0.6; SPECULAR = 0.2; ALPHA = vk * mix(0.5, 1.0, e) * krycie * smoothstep(0.0, 0.12, u.y) * mix(1.0, smoothstep(1.0, 0.45, u.y), miekkosc); IRRADIANCE = vec4(sonda(sw, wn), 1.0); }
