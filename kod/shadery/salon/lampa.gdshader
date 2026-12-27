shader_type spatial;
render_mode unshaded;
uniform vec3 kolor=vec3(1.0); uniform float szorst=0.5; uniform float metal=0.0; uniform float sila_n=1.0; uniform vec3 moc=vec3(6.0,5.6,5.1); uniform sampler2D tk:source_color,filter_linear_mipmap_anisotropic,repeat_enable,hint_default_white; uniform bool jest_k=false;
void fragment(){ ALBEDO=moc; if(jest_k) ALBEDO*=texture(tk,UV).rgb*(0.75+0.5*pow(clamp(dot(NORMAL,VIEW),0.0,1.0),0.7)); /* klosz z tkaniny */ }
