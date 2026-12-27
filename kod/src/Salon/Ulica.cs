// Ulica za oknem (modele z reliefem, drzewa), szyby
using Godot; using System; using System.Collections.Generic; using System.Linq;
namespace Groomer;
public partial class Salon{
	readonly List<ShaderMaterial> mu=new(); ShaderMaterial mszyba; float jedzie=-1,nast=9; int jkier; readonly List<ShaderMaterial> klosze=new();
	Material Szyba()=>mszyba??=new ShaderMaterial{Shader=MatSalon.Sh("szyba")};
	void Ulica(){
		foreach(var (y0,y1) in new[]{(-.885f,.115f),(.185f,1.715f),(1.785f,3.515f),(3.585f,5.085f)}) AddChild(new MeshInstance3D{Mesh=new QuadMesh{Size=new(y1-y0,2.30f)},Position=K.V(8.595,(y0+y1)/2,1.73),RotationDegrees=new(0,-90,0),MaterialOverride=Szyba(),CastShadow=GeometryInstance3D.ShadowCastingSetting.Off});
		AddChild(new MeshInstance3D{Mesh=new QuadMesh{Size=new(1.14f,.58f)},Position=K.V(8.58,-1.65,2.59),RotationDegrees=new(0,-90,0),MaterialOverride=Szyba(),CastShadow=GeometryInstance3D.ShadowCastingSetting.Off});
		if(!Dane.Jest("res://dane/salon/ulica")) return; var d=new Dane("res://dane/salon/ulica"); var u=new Node3D{Name="Ulica"}; AddChild(u);
		ShaderMaterial M(string n){ ShaderMaterial m=new(){Shader=MatSalon.Sh(n=="lisc"?"liscie":n=="cien"?"cien":n=="dal"?"dal":"ulica"),ResourceName="u_"+n}; if(n!="cien"){ m.SetShaderParameter("kolor",Vector3.One); mu.Add(m); }
			void T(string t,bool nor){ m.SetShaderParameter("tk",MatSalon.Tek(t+"_kolor")); m.SetShaderParameter("jest_k",true); if(nor){ m.SetShaderParameter("tn",MatSalon.Tek(t+"_normal")); m.SetShaderParameter("jest_n",true); } }
			switch(n){ case "chodnik":case "asfalt": T(n,true); m.SetShaderParameter("szorst",.85f); break; case "fasady": T("u_fasady",false); m.SetShaderParameter("szyby",1f); m.SetShaderParameter("szorst",.85f); break; case "dal": T("u_dal",false); break; case "metal": m.SetShaderParameter("szorst",.45f); break; case "klosz": klosze.Add(m); m.SetShaderParameter("szorst",.4f); break; default: m.SetShaderParameter("szorst",.85f); break; } return m; }
		foreach(var e in d.J.GetProperty("siatki").EnumerateArray()){ var n=e.GetProperty("m").GetString(); u.AddChild(new MeshInstance3D{Name=n,Mesh=MatSalon.Siatka(d,new[]{(e,(Material)M(n))},n=="kora"),CastShadow=n is "lisc" or "kora" or "metal"?GeometryInstance3D.ShadowCastingSetting.On:GeometryInstance3D.ShadowCastingSetting.Off}); }
	}
	void PoraUlicy(Vector3 ns,Vector3 ks,float moc,Vector3 d){ float n=K.Gl(3,26,Mathf.RadToDeg(MathF.Asin(d.Y))); float sz=(ns.X+ns.Y+ns.Z)/3; ns=ns.Lerp(new(sz,sz*.99f,sz*1.02f),.65f*(1-n)); foreach(var m in mu){ m.SetShaderParameter("jasn",ns*Fa("ulj",.85f)); m.SetShaderParameter("mgla",new Vector3(2.9f,2.75f,2.5f).Lerp(new(2.4f,1.7f,1.25f),1-n)*Fa("mgla",.62f)); m.SetShaderParameter("niebo",Fa("niebo",1.7f)); m.SetShaderParameter("gest",Fa("gest",.004f)); m.SetShaderParameter("alb",Fa("alb",.72f)); } foreach(var m in mu) m.SetShaderParameter("okna",(1-K.Gl(.3f,.95f,ns.Y))*1.1f); foreach(var m in klosze) m.SetShaderParameter("swieci",(1-K.Gl(.25f,.8f,ns.Y))*4); mszyba?.SetShaderParameter("jasn",ns); PoraFasady(ns,new Vector3(2.9f,2.75f,2.5f).Lerp(new(2.4f,1.7f,1.25f),1-n)*Fa("mgla",.62f)); }
}
