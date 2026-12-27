shader_type spatial;
render_mode unshaded,blend_mix,depth_draw_never,cull_disabled,shadows_disabled;
// Obrys mebla na podlodze: zaokraglona ramka, delikatne wypelnienie, strzalka przodu (+X)
uniform vec3 kol=vec3(0.2,0.9,0.4); uniform vec2 roz=vec2(1.0);
float ram(vec2 p,vec2 b,float r){ vec2 q=abs(p)-b+r; return length(max(q,0.0))+min(max(q.x,q.y),0.0)-r; }
void fragment(){ vec2 p=(UV-0.5)*roz; float d=ram(p,roz*0.5-0.03,0.05); float w=fwidth(d); float l=1.0-smoothstep(0.006,0.006+w,abs(d)); float po=exp(-abs(d)*60.0)*0.5; float wy=(1.0-smoothstep(-w,w,d))*(0.13+0.05*step(0.5,fract((p.x+p.y)*9.0)));
	vec2 a=vec2(roz.x*0.5-0.10-p.x,abs(p.y)); float st=(1.0-smoothstep(0.0,0.006,abs(a.x-a.y*0.8)-0.006))*step(a.y,0.07); ALBEDO=kol*2.2; ALPHA=clamp(max(max(l,po),max(wy,st*0.9)),0.0,0.95); }
