shader_type spatial;
render_mode cull_back,specular_schlick_ggx;
uniform sampler2D obraz:source_color,filter_linear_mipmap; uniform float moc=1.0;
void fragment(){ vec3 k=texture(obraz,UV).rgb; ALBEDO=vec3(0.012); ROUGHNESS=0.16; EMISSION=k*moc; IRRADIANCE=vec4(0.3,0.3,0.3,1.0); }
