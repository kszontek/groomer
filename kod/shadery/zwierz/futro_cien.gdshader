shader_type spatial; render_mode cull_disabled, skip_vertex_transform, unshaded, shadows_disabled;
#include "res://shadery/zwierz/wlos.gdshaderinc"
uniform float skrot=0.6; // pasma cienia krotsze: zewnetrzna warstwa siersci nie zacienia samej siebie
void vertex(){ vec3 WP=vec3(0.,-9e4,0.);
	int i=INSTANCE_ID*64+int(VERTEX.x+.5),t=int(VERTEX.y+.5); vec4 c2=cecha(i,2); float n=float(pkt-1),z=VERTEX.z;
	if(c2.w<.5){} else {
		float f=float(t)*.5*n*skrot; int a=int(f); vec3 P=mix(punkt(i,a),punkt(i,min(a+1,pkt-1)),fract(f)),Q=punkt(i,min(a+1,pkt-1))-punkt(i,max(a-1,0));
		mat3 M=mat3(MODEL_MATRIX); P=(MODEL_MATRIX*vec4(P,1.)).xyz; WP=P+normalize(cross(M*Q,INV_VIEW_MATRIX[2].xyz)+vec3(1e-6))*z*gr*lod*mix(1.,.5,float(t)*.5); }
	VERTEX=(VIEW_MATRIX*vec4(WP,1.)).xyz;
}
void fragment(){ ALBEDO=vec3(0.); }
