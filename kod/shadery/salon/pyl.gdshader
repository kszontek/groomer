shader_type spatial;
render_mode blend_add,depth_draw_never,cull_disabled;
// Kurz / para: swieci tylko tam, gdzie pada slonce
uniform vec3 kol=vec3(1.0); uniform float jasn=1.0;
void vertex(){ MODELVIEW_MATRIX=VIEW_MATRIX*mat4(INV_VIEW_MATRIX[0],INV_VIEW_MATRIX[1],INV_VIEW_MATRIX[2],MODEL_MATRIX[3]); }
void fragment(){ float d=length(UV*2.0-1.0); ALBEDO=kol*jasn; ALPHA=smoothstep(1.0,0.2,d)*COLOR.a; IRRADIANCE=vec4(0.0,0.0,0.0,1.0); SPECULAR=0.0; }
void light(){ DIFFUSE_LIGHT+=ATTENUATION*LIGHT_COLOR*0.09; }
