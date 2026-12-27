shader_type spatial;
render_mode unshaded,cull_disabled,depth_draw_never,fog_disabled;
// Panorama na koncu ulicy: gora rozplywa sie w niebie
uniform sampler2D tk:source_color,filter_linear_mipmap,repeat_disable; uniform bool jest_k=true; uniform vec3 kolor=vec3(1.0); uniform vec3 jasn=vec3(1.0); uniform vec3 mgla=vec3(2.0); uniform float szorst=0.8;
void fragment(){ vec3 t=texture(tk,UV).rgb; ALBEDO=mix(t*jasn*1.15,mgla*jasn,0.30); ALPHA=smoothstep(0.46,0.66,UV.y)*smoothstep(0.0,0.06,UV.x)*smoothstep(1.0,0.94,UV.x); }
