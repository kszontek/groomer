// Swiatlo posrednie dla rzeczy ruchomych (sondy SH L1 wypalone w Cycles). Uzycie w fragment():
//   IRRADIANCE = vec4(sonda(poz_swiat, normalna_swiat), 1.0);   (w ukladzie swiata Godota)
global uniform sampler3D sonda0 : filter_linear, repeat_disable;
global uniform sampler3D sondaX : filter_linear, repeat_disable;
global uniform sampler3D sondaY : filter_linear, repeat_disable;
global uniform sampler3D sondaZ : filter_linear, repeat_disable;
global uniform vec3 sonda_min; global uniform vec3 sonda_roz; global uniform float sonda_moc;
vec3 sonda(vec3 p, vec3 n){
	if(sonda_moc < 0.001) return mix(vec3(0.30,0.26,0.22), vec3(0.62,0.58,0.52), n.y*0.5+0.5);
	vec3 u = clamp((p + n*0.08 - sonda_min)/sonda_roz, 0.0, 1.0);
	return max(vec3(0.0), textureLod(sonda0,u,0.0).rgb + textureLod(sondaX,u,0.0).rgb*n.x + textureLod(sondaY,u,0.0).rgb*n.y + textureLod(sondaZ,u,0.0).rgb*n.z) * sonda_moc;
}
