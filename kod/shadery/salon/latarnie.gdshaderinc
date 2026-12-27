const int LN=5; const vec3 LAT[5]={vec3(21.00,3.62,-5.40),vec3(21.00,3.62,12.00),vec3(21.00,3.62,-25.00),vec3(11.75,3.62,3.60),vec3(11.75,3.62,-13.00)};
uniform float latarnie=0.0; // swiatlo latarni ulicznych (wieczor)
vec3 swiatlo_lat(vec3 p,vec3 n){ float s=0.0; for(int i=0;i<LN;i++){ vec3 l=LAT[i]-p; float d2=dot(l,l); if(d2>200.0) continue; float o=1.0-d2/200.0; l/=sqrt(d2); s+=max(dot(n,l)*0.85+0.15,0.0)*o*o/(1.0+d2); } return vec3(1.0,0.80,0.55)*s*latarnie; }
