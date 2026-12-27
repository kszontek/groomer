shader_type spatial;
render_mode unshaded, blend_mix, depth_draw_never, shadows_disabled, cull_back;
uniform vec4 kolor = vec4(0.55,0.95,0.65,1.0);
void fragment(){ float f=pow(1.0-clamp(dot(normalize(NORMAL),VIEW),0.0,1.0),1.6); ALBEDO=kolor.rgb; ALPHA=(0.16+0.60*f)*kolor.a; }
