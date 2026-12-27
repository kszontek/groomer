shader_type spatial;
// Nadruk farba na tekturze: mnozy to, co pod spodem
render_mode unshaded, blend_mul, depth_draw_never, shadows_disabled, cull_back;
uniform sampler2D tk : source_color, filter_linear_mipmap_anisotropic, repeat_disable;
void fragment(){ ALBEDO=mix(vec3(1.0),texture(tk,UV).rgb,0.92); }
