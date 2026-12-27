shader_type spatial;
// Delikatny pierscien na wolnym miejscu polki, gdy trzymamy cos, co sie tam zmiesci
render_mode unshaded, blend_add, cull_disabled, shadows_disabled, depth_draw_never;
instance uniform float moc : instance_index(0) = 1.0;
void fragment(){ vec2 p=UV*2.0-1.0; float r=length(p); float w=0.5+0.5*sin(TIME*3.2); float a=smoothstep(0.10,0.0,abs(r-0.78))*(0.55+0.45*w)+smoothstep(0.85,0.0,r)*0.16; ALBEDO=vec3(0.62,1.0,0.70)*a*0.55*moc*COLOR.a; }
