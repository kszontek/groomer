// Wlosy z pasm Hair Curves: MultiMesh (instancja = wlos), punkty w teksturze, wstazka ustawiana do kamery
shader_type spatial;
render_mode cull_disabled, skip_vertex_transform, ambient_light_disabled, fog_disabled, diffuse_lambert, specular_schlick_ggx;
#define PROG 2.2
#define MINI 0.13
#define NAJM 0.80
#include "wlosy_wsp.gdshaderinc"
