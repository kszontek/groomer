shader_type spatial;
render_mode unshaded,blend_add,depth_draw_never,cull_back,shadows_disabled;
uniform vec3 kol=vec3(0.2,0.9,0.4);
void fragment(){ float f=pow(1.0-clamp(dot(normalize(NORMAL),VIEW),0.0,1.0),2.0); ALBEDO=kol*(0.10+0.55*f); ALPHA=0.55; }
