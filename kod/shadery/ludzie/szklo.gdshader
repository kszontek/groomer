// szkla okularow: prawie przezroczyste, odbicie okna i lamp rosnace ku krawedzi (Fresnel), lekki odcien powloki
shader_type spatial;
render_mode blend_premul_alpha,depth_draw_never,cull_disabled,shadows_disabled,diffuse_burley;
uniform vec3 odcien:source_color=vec3(1.,.93,.82);
void fragment(){
	vec3 N=FRONT_FACING?NORMAL:-NORMAL; NORMAL=N; float f=pow(1.-clamp(dot(N,VIEW),0.,1.),5.);
	ALBEDO=vec3(0.); ROUGHNESS=.04; SPECULAR=.55; ALPHA=.045+.35*f;
	vec3 R=(INV_VIEW_MATRIX*vec4(reflect(-VIEW,N),0.)).xyz;              // miekkie odbicie okna nad horyzontem
	vec2 q=vec2(atan(R.x,R.z),R.y); float o=smoothstep(.16,.22,q.y)*smoothstep(.62,.54,q.y)*smoothstep(.55,.48,abs(abs(q.x)-1.35)); o*=1.-.75*smoothstep(.03,.015,abs(abs(q.x)-1.35));
	EMISSION=odcien*o*(.045+.5*f);
}
