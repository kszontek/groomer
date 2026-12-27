// Cien styku: analityczna okluzja od kul (lapy, zad, brzuch, ogon) na powierzchni tuz pod zwierzeciem. Blat i podloga maja wypalone swiatlo, wiec same go nie dostana.
shader_type spatial; render_mode unshaded, blend_mul, depth_draw_never, cull_disabled, shadows_disabled, fog_disabled;
uniform sampler2D glebia: hint_depth_texture, filter_nearest, repeat_disable; uniform vec4 kule[16]; uniform int ile=0; uniform float moc=.62; uniform float grunt=0.;
void fragment(){
	float d=texture(glebia,SCREEN_UV).r; vec4 v=INV_PROJECTION_MATRIX*vec4(SCREEN_UV*2.-1.,d,1.); vec3 P=(INV_VIEW_MATRIX*vec4(v.xyz/v.w,1.)).xyz; float poza=abs(P.y-grunt), a=1.;
	for(int i=0;i<ile;i++){ vec3 q=kule[i].xyz-P; float r=kule[i].w*.78,h=max(q.y,r*.55),l=sqrt(q.x*q.x+q.z*q.z+h*h); a*=1.-min(h*r*r/(l*l*l),.93)*smoothstep(.07,.01,q.y-r); }
	ALBEDO=vec3(mix(1.,a,moc*smoothstep(.030,.012,poza)));
}
