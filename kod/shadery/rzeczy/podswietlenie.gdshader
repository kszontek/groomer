shader_type spatial;
render_mode unshaded, blend_add, depth_draw_never, shadows_disabled, cull_back;
instance uniform float moc : instance_index(3) = 1.0;
void fragment(){ float f=pow(1.0-clamp(dot(normalize(NORMAL),VIEW),0.0,1.0),2.2); ALBEDO=vec3(1.0,0.82,0.50)*(0.05+f*0.75)*moc; }
