shader_type spatial;
render_mode blend_mix,depth_draw_never,cull_disabled,unshaded;
uniform vec3 kol=vec3(0.9); uniform sampler2D glebia:hint_depth_texture,filter_nearest;
varying float s;
float h(vec2 p){ uvec2 q=uvec2(ivec2(floor(p))+8192); uint k=q.x*374761393u+q.y*668265263u; k=(k^(k>>13u))*1274126177u; return float((k^(k>>16u))&65535u)/65535.0; } // calkowite: sinus dawal rozne wartosci w sasiednich komorkach (widoczne kwadraty)
float n2(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.0-2.0*f); return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y); }
void vertex(){ s=fract(float(INSTANCE_ID)*0.618034+0.13); /* tylko numer czastki: zalezne od polozenia zmienialo wzor co klatke (migotanie) */ float k=length(MODEL_MATRIX[0].xyz); MODELVIEW_MATRIX=VIEW_MATRIX*mat4(INV_VIEW_MATRIX[0]*k,INV_VIEW_MATRIX[1]*k,INV_VIEW_MATRIX[2]*k,MODEL_MATRIX[3]); }
void fragment(){ vec2 u=UV*2.0-1.0; float a=s*6.28+TIME*0.05; mat2 R=mat2(vec2(cos(a),sin(a)),vec2(-sin(a),cos(a))); vec2 q=R*u*1.3+s*31.0; float n=0.0,w=0.5; for(int i=0;i<4;i++){ n+=w*n2(q+vec2(0.0,TIME*0.05)); q=mat2(vec2(1.6,1.2),vec2(-1.2,1.6))*q+3.7; w*=0.5; } float z=texture(glebia,SCREEN_UV).r; vec4 v=INV_PROJECTION_MATRIX*vec4(SCREEN_UV*2.0-1.0,z,1.0); float g=smoothstep(0.0,0.40,VERTEX.z-v.z/v.w)*smoothstep(0.12,0.60,-VERTEX.z); float br=max(0.0,1.0-dot(u,u)); br*=br; ALBEDO=kol; ALPHA=COLOR.a*br*smoothstep(0.18,0.80,n)*0.17*g; }
