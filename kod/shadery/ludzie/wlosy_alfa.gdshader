// Cienkie wlosy na obrysie, linia czola, meszek, zarost: prawdziwe krycie (wlos ciensze niz piksel = polprzezroczysty)
shader_type spatial;
render_mode cull_disabled, skip_vertex_transform, ambient_light_disabled, fog_disabled, blend_mix, depth_draw_never, diffuse_lambert, specular_schlick_ggx;
#define ALFA
#define PROG 3.0
#define MINI 0.11
#define NAJM 1.35
#include "wlosy_wsp.gdshaderinc"
