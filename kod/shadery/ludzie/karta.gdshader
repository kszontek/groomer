// brwi / rzesy z tekstury (wersja podstawowa)
shader_type spatial;
render_mode cull_disabled, diffuse_lambert, specular_disabled, shadows_disabled, depth_draw_never;
#include "wspolne.gdshaderinc"
uniform sampler2D tk : source_color, filter_linear_mipmap_anisotropic; uniform vec3 kol = vec3(0.02); uniform float sila = 1.6;
void vertex(){ pr = CUSTOM0.xyz; nr = okt(CUSTOM0.w); sw = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz; }
void fragment(){ vec3 wn = normalize((INV_VIEW_MATRIX * vec4(normalize(NORMAL), 0.0)).xyz); ALBEDO = kol; ALPHA = clamp((texture(tk, UV).a - 0.08) * sila, 0.0, 1.0); IRRADIANCE = vec4(sonda(sw, wn), 1.0); }
