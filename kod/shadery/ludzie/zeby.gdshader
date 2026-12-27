shader_type spatial;
render_mode diffuse_lambert, specular_schlick_ggx;
#include "wspolne.gdshaderinc"
uniform sampler2D tk : source_color, filter_linear_mipmap_anisotropic;
varying float vao;
void vertex(){ pr = CUSTOM0.xyz; nr = okt(CUSTOM0.w); vao = COLOR.r; sw = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz; }
void fragment(){ vec3 wn = normalize((INV_VIEW_MATRIX * vec4(normalize(NORMAL), 0.0)).xyz); ALBEDO = texture(tk, UV).rgb * vec3(0.98, 0.88, 0.74) * mix(0.55, 1.0, vao); ROUGHNESS = 0.22; SPECULAR = 0.5 * vao; IRRADIANCE = vec4(sonda(sw, wn) * mix(0.35, 1.0, vao), 1.0); }
