// Salon od ulicy: fasada z szyldem, sasiedzi, zaklejona witryna przed zakupem poczekalni, cien budynku, przeszkody na chodniku
using Godot; using System; using System.Collections.Generic; using System.Linq; using System.Text.Json;
namespace Groomer;
public partial class Salon{
	readonly List<ShaderMaterial> mz=new(); readonly Dictionary<string,ShaderMaterial> mzN=new(); Node3D fasS,fasW; Dictionary<string,WzorA> wzZ=new(); float wiecz,eksp=-1;
	Material Zewn(string n,JsonElement mat){ if(n=="szyba_p") return Szyba(); if(mzN.TryGetValue(n,out var m)) return m; m=new ShaderMaterial{Shader=MatSalon.Sh("zewn"),ResourceName="z_"+n}; MatSalon.Ustaw(m,mat.GetProperty(n)); m.SetShaderParameter("tf",MatSalon.Tek("u_fasady_kolor")); m.SetShaderParameter("rodz",n=="szyba_sk"?1:n=="szyba_g"?2:0); mz.Add(m); return mzN[n]=m; }
	// (srodek x,z Godota, polowy) rzeczy stojacych na chodniku: drzewa, latarnie, stojak rowerowy, stolik kawiarni
	static readonly Rect2[] CHODNIK={new(11.27f,-6.73f,.36f,.36f),new(11.27f,6.62f,.36f,.36f),new(11.63f,3.48f,.24f,.24f),new(11.62f,-4.5f,.16f,1.56f),new(9.18f,-8.42f,.76f,1.74f)};
	void Fasada(){ if(!Dane.Jest("res://dane/salon/fasada")) return; wzZ=WczytajWzory("fasada",Zewn); foreach(var (k,v) in WczytajWzory("kurier",Zewn)) wzZ[k]=v;
		MeshInstance3D S(string n,Node3D r){ var m=new MeshInstance3D{Name=n,Mesh=wzZ[n].Siatka,CastShadow=GeometryInstance3D.ShadowCastingSetting.Off}; r.AddChild(m); return m; }
		S("_dom",this); fasW=S("_wynajem",this); fasS=new Node3D{Name="Sasiedzi"}; AddChild(fasS); S("_sasiad_n",fasS); S("_sasiad_s",fasS);
		// pietra rzucaja cien na ulice po poludniu
		foreach(var (z0,z1) in new[]{(-13f,-6.02f),(-6.02f,7.05f),(7.05f,17.6f)}){ float y0=z0==-6.02f?3.55f:0; AddChild(new MeshInstance3D{Mesh=new BoxMesh{Size=new(7,7.3f-y0,z1-z0)},Position=new(5.2f,(7.3f+y0)/2,(z0+z1)/2),MaterialOverride=masZas,CastShadow=GeometryInstance3D.ShadowCastingSetting.ShadowsOnly}); }
		var c=new StaticBody3D{Name="kol_fasada",CollisionLayer=Warstwa.Swiat,CollisionMask=0}; AddChild(c); void B(Vector3 a,Vector3 b)=>c.AddChild(new CollisionShape3D{Shape=new BoxShape3D{Size=b-a},Position=(a+b)/2});
		B(new(8.62f,0,-18),new(8.93f,3.5f,.95f)); B(new(8.62f,0,2.33f),new(8.93f,3.5f,18)); B(new(8.62f,2.96f,.9f),new(8.93f,3.5f,2.4f)); foreach(var r in CHODNIK){ float h=r==CHODNIK[3]?.8f:r==CHODNIK[4]?.8f:3.4f; B(new(r.Position.X+.05f,0,r.Position.Y+.05f),new(r.End.X-.05f,h,r.End.Y-.05f)); prz.Add(("chodnik",r)); }
		prz.Add(("fasada",new Rect2(8.62f,-10.5f,.31f,11.45f))); prz.Add(("fasada",new Rect2(8.62f,2.33f,.31f,8.2f)));
		Furgonetka(); Kontener(); AutaNaUlicy(this); }
	void KrokFasady(float dt){ if(fasS==null) return; var k=GetViewport()?.GetCamera3D(); fasS.Visible=k==null||k.GlobalPosition.X>8.0f; if(we!=null&&k!=null){ float u=K.Gl(8.3f,9.6f,k.GlobalPosition.X),ek=Fa("eksp",1f)*Mathf.Lerp(1,Fa("ekspU",.66f),u*(1-wiecz)); eksp=eksp<0?ek:K.Ku(eksp,ek,3.2f,dt); we.Environment.TonemapExposure=eksp; Dwor(u); } if(k!=null&&slo!=null) { float sm=Mathf.Lerp(Fa("sdal",25),34,K.Gl(8.3f,9.6f,k.GlobalPosition.X)); if(MathF.Abs(sm-slo.DirectionalShadowMaxDistance)>.05f){ slo.DirectionalShadowMaxDistance=sm; slo.DirectionalShadowSplit1=Mathf.Lerp(5.6f,9,K.Gl(8.3f,9.6f,k.GlobalPosition.X))/sm; } } fasW.Visible=(Pd("poczekalnia")?.Et??0)<.5f; KrokFurgonetki(dt); KrokKontenera(dt); }
	/// Widok z ulicy (u=1): czyste powietrze, mocniejszy kontrast slonca i cienia, niebo z chmurami. Od srodka (u=0) okno zostaje jak bylo
	float dwor=-1; void Dwor(float u){ u=MathF.Round(u*16)/16; if(u==dwor) return; dwor=u; float g=Mathf.Lerp(Fa("gest",.004f),Fa("gestU",.0007f),u),n=Mathf.Lerp(Fa("niebo",1.7f),Fa("nieboU",1.5f),u); foreach(var l in new[]{mu,mz}) foreach(var m in l){ m.SetShaderParameter("gest",g); m.SetShaderParameter("niebo",n); }
		foreach(var m in mu){ m.SetShaderParameter("dwor",u); if(m.ResourceName is "u_asfalt" or "u_chodnik") m.SetShaderParameter("kolor",Vector3.One.Lerp(m.ResourceName=="u_asfalt"?new(.50f,.545f,.61f):new(.74f,.76f,.80f),u)); }
		var e=we.Environment; e.AdjustmentSaturation=Mathf.Lerp(Fa("nasyc",.96f),Fa("nasycU",1.10f),u); e.AdjustmentContrast=Mathf.Lerp(1,Fa("kontrU",1.03f),u); e.VolumetricFogDensity=Fa("mglaV",.004f)*(1-u); (e.Sky?.SkyMaterial as ShaderMaterial)?.SetShaderParameter("dwor",u); }
	void PoraFasady(Vector3 ns,Vector3 mg){ wiecz=1-K.Gl(.3f,.95f,ns.Y); dwor=-1; foreach(var m in mz){ m.SetShaderParameter("jasn",ns*Fa("ulj",.85f)); m.SetShaderParameter("mgla",mg); m.SetShaderParameter("niebo",Fa("niebo",1.7f)); m.SetShaderParameter("gest",Fa("gest",.004f)); m.SetShaderParameter("alb",Fa("alb",.72f)); m.SetShaderParameter("okna",wiecz*1.1f); m.SetShaderParameter("lampy",wiecz*Fa("lampyF",7f)); }
		foreach(var l in new[]{mu,mz}) foreach(var m in l) m.SetShaderParameter("latarnie",wiecz*Fa("latar",15f)); foreach(var m in mu) m.SetShaderParameter("witr",new Vector3(1.5f,1.02f,.60f)*wiecz*Fa("witr",1f)); if(mzN.TryGetValue("klosz_f",out var kl)) kl.SetShaderParameter("swieci",wiecz*7); }
	/// Wysokosc gruntu na ulicy: chodnik 0, za kraweznikiem jezdnia -0,14 (dla ludzi idacych do furgonetki)
	public static float WysUlicy(Vector3 p)=>p.X<8.7f?0:-.138f*K.Gl(12.18f,12.34f,p.X)*(1-K.Gl(20.0f,20.15f,p.X));
}
