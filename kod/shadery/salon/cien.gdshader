shader_type spatial;
render_mode unshaded,blend_mix,depth_draw_never,cull_disabled;
uniform float moc=0.55; uniform bool plama=false;
void fragment(){ float a=plama?smoothstep(1.0,0.35,length((UV*2.0-1.0)*vec2(1.0,1.0))):pow(clamp(1.0-UV.y,0.0,1.0),1.6); ALBEDO=vec3(0.0); ALPHA=a*moc; }
