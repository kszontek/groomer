// Slonce, pora dnia, srodowisko, sondy, odbicia
using Godot; using System; using System.Collections.Generic; using System.Linq; using System.Text.Json;
namespace Groomer;
public partial class Salon{
	DirectionalLight3D slo; Node3D gobo; WorldEnvironment we; readonly List<ReflectionProbe> odb=new(); float godz=-1; readonly List<ShaderMaterial> lampy=new(); byte[][] sondy; int snx,sny,snz; readonly ImageTexture3D[] ts=new ImageTexture3D[4];
	static float Fa(string k,float d)=>float.TryParse(Foto.Arg(k,""),System.Globalization.NumberStyles.Float,System.Globalization.CultureInfo.InvariantCulture,out var x)?x:d;
	/// lampy pokojow slabsze niz w salonie (te same mnozniki w blender/lm.py dla sond)
	static float LamPokoju(string n)=>n.StartsWith("p_magazynek")?.72f:n.StartsWith("p_lazienka")?.80f:1;
	static void Stroj(ShaderMaterial m,string g,string n,JsonElement d){
		if(g.StartsWith("p_")){ if(n=="czern_mat") m.SetShaderParameter("kolor",new Vector3(.085f,.085f,.09f)); if(n=="ocynk") m.SetShaderParameter("kolor",new Vector3(.34f,.355f,.37f)); if(n=="miedz") m.SetShaderParameter("kolor",new Vector3(.50f,.20f,.095f)); if(n=="chrom") m.SetShaderParameter("kolor",new Vector3(.56f,.57f,.58f)); }
		if(g=="podloga"){ m.SetShaderParameter("mokra",1); } if(g=="stol"&&n=="blat"){ m.SetShaderParameter("mokra",2); m.SetShaderParameter("sila_n",.18f); m.SetShaderParameter("szorst",.62f); m.SetShaderParameter("kolor",new Vector3(1.95f,2.36f,2.9f)); m.SetShaderParameter("metal",.72f); }
		if(g!="stol"&&n is "stal" or "stal_c") m.SetShaderParameter("kolor",Dane.Wek(d.GetProperty("k"))*new Vector3(.92f,1f,1.10f)); if(n=="gres") m.SetShaderParameter("fuga",Fa("fuga",1.3f)); if(n=="glazura") m.SetShaderParameter("fuga",Fa("fuga",1.3f)); if(n=="lakier") m.SetShaderParameter("kolor",new Vector3(.95f,.95f,.93f));
		if(n=="mata") m.SetShaderParameter("kolor",new Vector3(24f,23.5f,22.5f));
		if(g=="stol"&&(n=="stal"||n=="stal_c")){ m.SetShaderParameter("kolor",Dane.Wek(d.GetProperty("k"))*new Vector3(1.45f,1.55f,1.68f)); m.SetShaderParameter("metal",.45f); }
	}
	void Swiatla(JsonElement mat){
		slo=new DirectionalLight3D{Name="Slonce",ShadowEnabled=Fa("cien",1)>0,LightSpecular=Fa("slspec",.10f),LightAngularDistance=Fa("kat_s",.5f),DirectionalShadowMode=Fa("spl",2)>3?DirectionalLight3D.ShadowMode.Parallel4Splits:Fa("spl",2)>1?DirectionalLight3D.ShadowMode.Parallel2Splits:DirectionalLight3D.ShadowMode.Orthogonal,DirectionalShadowMaxDistance=Fa("sdal",25),DirectionalShadowFadeStart=.96f/*dalej cien znika i slonce przeswieca przez mury, takze w lustrze*/,DirectionalShadowSplit1=5.6f/Fa("sdal",25),ShadowBias=.03f,ShadowNormalBias=.8f,ShadowBlur=.6f,DirectionalShadowBlendSplits=true}; AddChild(slo); RenderingServer.DirectionalSoftShadowFilterSetQuality((RenderingServer.ShadowQuality)(int)Fa("sq",3));
		var mz=new StandardMaterial3D{ShadingMode=BaseMaterial3D.ShadingModeEnum.Unshaded,AlbedoColor=new(.16f,.13f,.11f)};
		masZas=mz; Zaslony();
		// listwa pod sufitem: zakrywa szew lightmap sciana/sufit
		var ml=MatSalon.Rzecz("listwa_sufitu",JsonDocument.Parse("{\"tex\":null,\"k\":[0.74,0.66,0.56],\"r\":0.7,\"m\":0,\"arm\":false,\"nor\":1,\"p\":null}").RootElement);
		foreach(var (a,b) in new[]{(K.V(8.405,-2.7,3.105),K.V(8.46,5.6,3.16)),(K.V(-2.31,-2.7,3.105),K.V(-2.265,5.6,3.16)),(K.V(-2.3,5.565,3.105),K.V(8.45,5.61,3.16)),(K.V(-2.3,-2.71,3.105),K.V(8.45,-2.665,3.16))}) AddChild(new MeshInstance3D{Mesh=new BoxMesh{Size=(b-a).Abs()},Position=(a+b)/2,MaterialOverride=ml,CastShadow=GeometryInstance3D.ShadowCastingSetting.Off});
		gobo=new Node3D{Name="Drzewo"}; var gm=new StandardMaterial3D{CullMode=BaseMaterial3D.CullModeEnum.Disabled}; gobo.AddChild(new MeshInstance3D{Mesh=MatSalon.Siatka(dn,dn.J.GetProperty("grupy").GetProperty("drzewo").EnumerateArray().Select(e=>(e,(Material)gm)),false),CastShadow=GeometryInstance3D.ShadowCastingSetting.ShadowsOnly,Position=-K.V(5.2,2.2,0)}); gobo.Position=K.V(5.2,2.2,0); AddChild(gobo);
		var sky=new Sky{SkyMaterial=new ShaderMaterial{Shader=MatSalon.Sh("niebo")},RadianceSize=Sky.RadianceSizeEnum.Size128,ProcessMode=Sky.ProcessModeEnum.Quality};
		var e=new Godot.Environment{BackgroundMode=Godot.Environment.BGMode.Sky,Sky=sky,AmbientLightSource=Godot.Environment.AmbientSource.Color,AmbientLightColor=Colors.Black,AmbientLightEnergy=0,ReflectedLightSource=Fa("nodb",0)>0?Godot.Environment.ReflectionSource.Sky:Godot.Environment.ReflectionSource.Disabled,TonemapMode=Godot.Environment.ToneMapper.Agx,TonemapExposure=Fa("eksp",1f),TonemapAgxContrast=Fa("kontr",1.5f),AdjustmentEnabled=true,AdjustmentSaturation=Fa("nasyc",.96f),AdjustmentContrast=1};
		e.SsaoEnabled=Fa("ssao",1)>0; e.SsaoRadius=.35f; e.SsaoIntensity=1.6f; e.SsaoPower=1.4f; e.SsaoLightAffect=0; e.SsrEnabled=Fa("ssr",1)>0; e.SsrMaxSteps=(int)Fa("ssrS",48); e.SsrFadeIn=Fa("ssrI",.1f); e.SsrFadeOut=Fa("ssrO",1.5f); e.SsrDepthTolerance=Fa("ssrT",.15f); e.GlowEnabled=Fa("glow",1)>0; e.GlowIntensity=.35f; e.GlowBloom=.02f; e.GlowHdrThreshold=1.6f; e.GlowBlendMode=Godot.Environment.GlowBlendModeEnum.Additive;
		if(Fa("mglaV",.004f)>0){ e.VolumetricFogEnabled=true; e.VolumetricFogDensity=Fa("mglaV",.004f); e.VolumetricFogAlbedo=new(1,.97f,.93f); e.VolumetricFogLength=14; e.VolumetricFogDetailSpread=1.4f; e.VolumetricFogAmbientInject=0; e.VolumetricFogGIInject=0; e.VolumetricFogSkyAffect=0; e.VolumetricFogAnisotropy=.35f; e.VolumetricFogTemporalReprojectionEnabled=true; }
		we=new WorldEnvironment{Name="Srodowisko",Environment=e}; AddChild(we);
		foreach(var (p,s) in new[]{(new Vector3(1.6f,1.5f,-1.6f),0),(new Vector3(5.9f,1.5f,-1.6f),1)}){ var r=new ReflectionProbe{Position=new(s==0?0.7f:5.875f,1.575f,-1.45f),Size=new(s==0?7.4f:6.55f,3.3f,8.5f),OriginOffset=new(s==0?.9f:0,-.1f,-.15f),BoxProjection=Fa("box",1)>0,Interior=Fa("inter",0)>0,UpdateMode=ReflectionProbe.UpdateModeEnum.Once,AmbientMode=ReflectionProbe.AmbientModeEnum.Disabled,EnableShadows=Fa("rs",1)>0,MaxDistance=Fa("rm",40),BlendDistance=Fa("rb",0),CullMask=1}; AddChild(r); odb.Add(r); }
		WczytajSondy(); foreach(var m in stat) if(m.Shader==MatSalon.Sh("lampa")) lampy.Add(m);
	}
	/// kierunek DO slonca w ukladzie Godota
	static Vector3 KierSlonca(float h){ float az=Mathf.DegToRad(-27.7f-(h-9.5f)*15.5f),el=Mathf.DegToRad(K.Ogr(52-MathF.Pow(MathF.Abs(h-13.2f)/6.6f,1.75f)*49.5f+Pop(h),-6,60)); return new(MathF.Cos(el)*MathF.Cos(az),MathF.Sin(el),-MathF.Cos(el)*MathF.Sin(az)); }
	static float Pop(float h)=>-5.0f*MathF.Exp(-(h-9.5f)*(h-9.5f)/6f);
	public float Godzina{get=>godz;set{ value=K.Ogr(value,6,21); if(MathF.Abs(value-godz)<.02f) return; bool duzo=MathF.Abs(value-godz)>.24f; godz=value; if(slo!=null) Pora(duzo); }}
	Vector3 wS,wB,wL; float godzOdb=-9;
	void Pora(bool odb_){
		var d=KierSlonca(godz); float el=Mathf.RadToDeg(MathF.Asin(d.Y)),dz=K.Gl(-3,16,el),nis=1-K.Gl(4,26,el);
		var ks=new Vector3(1,.86f-.34f*nis,.68f-.50f*nis); float moc=13.4f*K.Gl(-1,14,el)*(1-.25f*nis); // slonce
		slo.LightColor=new Color(ks.X,ks.Y,ks.Z).LinearToSrgb(); slo.LightEnergy=moc*Fa("slonce",.78f); slo.LightVolumetricFogEnergy=1-.75f*nis; slo.Visible=moc>.02f; slo.LookAtFromPosition(Vector3.Zero,-d,MathF.Abs(d.Y)>.98f?Vector3.Right:Vector3.Up);
		var d0=KierSlonca(9.5f); gobo.Basis=new Basis(new Quaternion(d0,d)).Scaled(Vector3.One*Fa("gobo",1f));
		var ns=new Vector3(1,1,1).Lerp(new(1.05f,.80f,.70f),nis*dz)*(.10f+.90f*dz); if(dz<.6f) ns*=new Vector3(.75f,.88f,1.15f).Lerp(Vector3.One,dz/.6f); // niebo
		var dn_=K.V(1,0,0); float wpada=K.Ogr(d.Dot(dn_)/d0.Dot(dn_),0,1.25f)*moc/13.4f; float lam=1+.75f*(1-dz); wS=ns*Fa("wS",1f); wB=ks/new Vector3(1,.86f,.68f)*wpada*Fa("wB",1.25f); wL=new Vector3(1f,1.05f,1.22f)*lam*Fa("wL",1.9f); wS*=new Vector3(1,1.01f,1.07f);
		foreach(var m in stat){ m.SetShaderParameter("wS",wS); bool po=m.ResourceName.StartsWith("p_poczekalnia"); m.SetShaderParameter("wB",po?wB*new Vector3(.90f,1f,1.16f):wB); m.SetShaderParameter("wL",(po?wL*new Vector3(.90f,1f,1.16f):wL)*LamPokoju(m.ResourceName)); } foreach(var m in lampy) m.SetShaderParameter("moc",(m.ResourceName.EndsWith("lampa_c")?new Vector3(9f,6.4f,4.0f):new Vector3(7f,6.6f,6f))*lam); PoraPokoi(ns);
		if(we.Environment.Sky.SkyMaterial is ShaderMaterial sm){ sm.SetShaderParameter("jasn",ns); sm.SetShaderParameter("slonce",d); sm.SetShaderParameter("ks",ks*K.Gl(-2,6,el)); sm.SetShaderParameter("nis",nis); }
		PoraUlicy(ns,ks,moc,d); PoraEfektow(); PoliczSondy(); if(odb_||MathF.Abs(godz-godzOdb)>.24f){ godzOdb=godz; OdswiezOdbicia(); }
	}
	public void OdswiezOdbicia(){ odbKl=(int)Fa("rk",3); widWym=24; } int odbKl; bool odbS;
	// ---- sondy: sondy.bin = 3 zestawy (S,B,L) x 4 (L0,X,Y,Z) x nz*ny*nx x rgb float16
	float[] sd;
	void WczytajSondy(){ if(!Godot.FileAccess.FileExists("res://dane/salon/sondy.json")) return; var j=JsonDocument.Parse(Godot.FileAccess.GetFileAsString("res://dane/salon/sondy.json")).RootElement; var n=j.GetProperty("n"); snx=n[0].GetInt32(); sny=n[1].GetInt32(); snz=n[2].GetInt32(); var b=Godot.FileAccess.GetFileAsBytes("res://dane/salon/sondy.bin"); sd=System.Runtime.InteropServices.MemoryMarshal.Cast<byte,float>(b).ToArray(); RenderingServer.GlobalShaderParameterSet("sonda_min",Dane.Wek(j.GetProperty("min"))); RenderingServer.GlobalShaderParameterSet("sonda_roz",Dane.Wek(j.GetProperty("roz"))); }
	// ---- odbity kolor po malowaniu: barwa.bin = udzial scian i podlogi w sondach; roznica = udzial * (nowy kolor / stary - 1)
	Half[] sb; byte[] spk; readonly Vector3[,] zmB=new Vector3[4,2]; static readonly string[] POKB={"salon","lazienka","magazynek","poczekalnia"}; readonly ImageTexture3D[] tb=new ImageTexture3D[4]; bool barwa;
	void Odbarw(string pokoj,int co,Vector3 iloraz){ int p=Array.IndexOf(POKB,pokoj); if(p<0||Fa("barwa",1)<=0) return; zmB[p,co]=iloraz-Vector3.One; bool b=false; foreach(var v in zmB) b|=v.Length()>.01f; barwa=b;
		if(sb==null&&b&&Godot.FileAccess.FileExists("res://dane/salon/barwa.bin")){ var q=Godot.FileAccess.GetFileAsBytes("res://dane/salon/barwa.bin"); int n=snx*sny; spk=q[^(snx*snz)..]; sb=System.Runtime.InteropServices.MemoryMarshal.Cast<byte,Half>(q.AsSpan(0,q.Length-snx*snz)).ToArray(); } if(sd!=null&&godz>0) PoliczSondy(); }
	float[] Zmiany(Vector3[] w){ if(sb==null||!barwa) return null; int N=snx*sny*snz,W=N*3; var r=new float[4*W]; System.Threading.Tasks.Parallel.For(0,4,s=>{ for(int i=0;i<N;i++){ int p=spk[(i/(snx*sny))*snx+i%snx]; for(int c=0;c<3;c++){ float v=0; for(int g=0;g<2;g++){ float z=zmB[p,g][c]; if(z!=0) for(int q=0;q<3;q++) v+=z*w[q][c]*(float)sb[((q*2+g)*4+s)*W+i*3+c]; } r[s*W+i*3+c]=v; } } }); return r; }
	void UstawBarwe(float[] dz){ if(dz!=null) for(int s=0;s<4;s++){ var im=new Godot.Collections.Array<Image>(); int M=snx*sny; for(int z=0;z<snz;z++){ var b=new Half[M*4]; for(int i=0;i<M;i++){ for(int c=0;c<3;c++) b[i*4+c]=(Half)dz[s*M*snz*3+(z*M+i)*3+c]; b[i*4+3]=(Half)1; } im.Add(Image.CreateFromData(snx,sny,false,Image.Format.Rgbah,System.Runtime.InteropServices.MemoryMarshal.AsBytes(b.AsSpan()).ToArray())); }
			if(tb[s]==null){ tb[s]=new ImageTexture3D(); tb[s].Create(Image.Format.Rgbah,snx,sny,snz,false,im); foreach(var m in stat) m.SetShaderParameter("barwa"+s,tb[s]); } else tb[s].Update(im); } foreach(var m in stat) m.SetShaderParameter("barwa",dz!=null?1f:0f); }
	void PoliczSondy(){ if(sd==null) return; int N=snx*sny*snz,W=N*3; Vector3[] w={wS,wB,wL}; var dz=Zmiany(w); UstawBarwe(dz); var kn=new float[N]; float ko=Fa("kol",.6f),kd=Fa("kolod",.7f); for(int i=0;i<N;i++){ float l=0; for(int c=0;c<3;c++) for(int q=0;q<3;q++) l+=sd[q*4*W+i*3+c]*w[q][c]*(c==0?.3f:c==1?.6f:.1f); if(dz!=null) l+=dz[i*3]*.3f+dz[i*3+1]*.6f+dz[i*3+2]*.1f; kn[i]=1/(1+MathF.Max(0,l-kd)*ko); } // to samo kolano co w stat.gdshader
		 for(int s=0;s<4;s++){ var im=new Godot.Collections.Array<Image>(); for(int z=0;z<snz;z++){ var b=new Half[snx*sny*4]; for(int i=0;i<snx*sny;i++){ int o=(z*snx*sny+i)*3; for(int c=0;c<3;c++){ float v=0; for(int q=0;q<3;q++) v+=sd[(q*4+s)*W+o+c]*w[q][c]; if(dz!=null) v=s==0?MathF.Max(v*.12f,v+dz[o+c]):v+dz[s*W+o+c]; b[i*4+c]=(Half)(v*kn[z*snx*sny+i]); } b[i*4+3]=(Half)1; } im.Add(Image.CreateFromData(snx,sny,false,Image.Format.Rgbah,System.Runtime.InteropServices.MemoryMarshal.AsBytes(b.AsSpan()).ToArray())); }
			if(ts[s]==null){ ts[s]=new ImageTexture3D(); ts[s].Create(Image.Format.Rgbah,snx,sny,snz,false,im); RenderingServer.GlobalShaderParameterSet(new[]{"sonda0","sondaX","sondaY","sondaZ"}[s],ts[s]); } else ts[s].Update(im); }
		RenderingServer.GlobalShaderParameterSet("sonda_moc",1f); }
	OmniLight3D dod; void LampaLed(){ var l=new SpotLight3D{Position=K.V(1.5,1.54,2.40),RotationDegrees=new(-90,0,0),SpotAngle=62,SpotRange=3.2f,LightEnergy=2.6f,LightColor=new(1,.97f,.92f),SpotAttenuation=1.1f,LightSize=.25f,ShadowEnabled=true,LightSpecular=.6f}; AddChild(l); }
	void KrokOdbic(){ if(odbKl>0&&--odbKl==0) { odbS=!odbS; foreach(var r in odb) r.Position+=new Vector3(0,odbS?.05f:-.05f,0); } }
}
