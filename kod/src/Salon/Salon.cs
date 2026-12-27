// Salon (czesc A): wczytanie geometrii, kolizje, punkty, ruchome elementy stale
using Godot; using System; using System.Collections.Generic; using System.Linq; using System.Runtime.CompilerServices; using System.Text.Json; using System.Threading.Tasks;
namespace Groomer;
static class RejestrA{ [ModuleInitializer] internal static void R()=>Fabryka.Salon=async n=>{ var s=new Salon{Name="Salon"}; await s.Wczytaj(n); return s; }; }
public partial class Salon:Node3D,ISalon{
	public Node3D Wezel=>this; Dane dn; readonly Dictionary<string,Node3D> gr=new(); readonly Dictionary<string,StaticBody3D> cia=new(); readonly List<ShaderMaterial> stat=new(); readonly Dictionary<string,ShaderMaterial> mst=new();
	ShaderMaterial mled; static readonly string[] LM={"podloga","sciany","meble","stol"}; readonly HashSet<string> kupione=new();
	public async Task Wczytaj(Node rodzic){ ProcessPriority=50; PodepnijOkludery();
		dn=new Dane("res://dane/salon/salon"); var mat=dn.J.GetProperty("mat");
		foreach(var g in dn.J.GetProperty("grupy").EnumerateObject()){ var w=new Node3D{Name=g.Name}; var l=g.Value.EnumerateArray().ToList(); bool lm=LM.Contains(g.Name)||g.Name.StartsWith("p_")||g.Name.StartsWith("lata_");
			if(g.Name!="dyn_lustro"&&g.Name!="drzewo"&&g.Name!="dyn_kartka"){ var mi=new MeshInstance3D{Name="k",Mesh=MatSalon.Siatka(dn,l.Select(e=>{ var n=e.GetProperty("m").GetString(); var d=mat.GetProperty(n); return (e,(Material)(lm?Stat(g.Name,n,d):Zywy(n,d))); }),!lm)}; if(g.Name=="sciany"||g.Name.StartsWith("p_")||g.Name.StartsWith("lata_")) mi.CastShadow=GeometryInstance3D.ShadowCastingSetting.DoubleSided; w.AddChild(mi); }
			gr[g.Name]=w; if(!g.Name.StartsWith("dyn_klatka")&&g.Name is not ("dyn_drzwi" or "dyn_mag")) AddChild(w); if(g.Name.StartsWith("u_")||g.Name.StartsWith("p_")) w.Visible=false; }
		foreach(var k in dn.J.GetProperty("kol").EnumerateArray()){ var g=k[0].GetString(); var p=dn.F(k[1]); var pt=new Vector3[p.Length/3]; for(int i=0;i<pt.Length;i++) pt[i]=new(p[i*3],p[i*3+1],p[i*3+2]); if(Mur(new(pt.Min(q=>q.X),pt.Min(q=>q.Z)),new(pt.Max(q=>q.X),pt.Max(q=>q.Z)))&&pt.Min(q=>q.Y)<1||pt.Max(q=>q.X)<-2.18f&&pt.Min(q=>q.Z)>.19f&&pt.Max(q=>q.Z)<1.21f&&pt.Max(q=>q.Y)>.5f) continue; // mury i skrzydlo drzwi magazynku maja wlasne ciala

			if(!cia.TryGetValue(g,out var b)){ cia[g]=b=new StaticBody3D{Name="kol_"+g,CollisionLayer=Warstwa.Swiat,CollisionMask=0,PhysicsMaterialOverride=new(){Friction=.7f,Bounce=.08f}}; AddChild(b); if(g.StartsWith("u_")) b.ProcessMode=ProcessModeEnum.Disabled; }
			b.AddChild(new CollisionShape3D{Shape=new ConvexPolygonShape3D{Points=pt,Margin=.002f}}); Przeszkoda(g,pt); }
		RuchomeElementy(); rodzic.AddChild(this); KolizjeMurow(); Podstawa(); Budujsiatke(); Swiatla(mat); Ulica(); Fasada(); Budujsiatke(); Efekty(); LustroUstaw(); Godzina=9.5f; await ToSignal(GetTree(),SceneTree.SignalName.ProcessFrame);
	}
	ShaderMaterial Stat(string g,string n,JsonElement d){ if(g.StartsWith("lata_")) g="sciany"; if(MatPokoju(g,n) is {} mp) return mp; var k=g+":"+n; if(mst.TryGetValue(k,out var m)) return m; m=new ShaderMaterial{Shader=MatSalon.Sh(n is "lampa" or "lampa_c"?"lampa":"stat"),ResourceName=k}; MatSalon.Ustaw(m,d); foreach(var q in "SBL"){ var p=$"res://dane/salon/lm/{q}_{g}.exr"; if(ResourceLoader.Exists(p)) m.SetShaderParameter("lm"+q,GD.Load<Texture2D>(p)); } Stroj(m,g,n,d); mst[k]=m; stat.Add(m); return m; }
	ShaderMaterial Zywy(string n,JsonElement d){ if(n=="led"){ if(mled==null){ mled=new ShaderMaterial{Shader=MatSalon.Sh("lampa")}; mled.SetShaderParameter("moc",new Vector3(9f,8.8f,8.2f)); } return mled; } var m=MatSalon.Rzecz(n,d); return m; }
	// ---- punkty (wspolrzedne Blendera: x,y,z,kat)
	static readonly Dictionary<string,(float x,float y,float z,float k)> PU=new(){
		["drzwi"]=(8.15f,-1.65f,0,180),["ulicaL"]=(10.3f,9.5f,0,-90),["ulicaP"]=(10.3f,-9.5f,0,90),["lada_klient0"]=(5.62f,-.75f,0,180),["lada_klient1"]=(5.62f,-1.5f,0,180),["lada_ja"]=(3.95f,-.40f,0,0),["komputer"]=(4.80f,-.95f,1.195f,180),["komputer_ja"]=(3.86f,-.95f,0,0),
		["stol"]=(1.51f,1.54f,.82f,180),["stol_ja"]=(1.78f,.80f,0,90),["wanna"]=(1.68f,5.12f,.715f,180),["wanna_ja"]=(1.68f,4.36f,0,90),
		["klatka0"]=(7.89f,3.40f,.115f,180),["klatka1"]=(7.89f,2.16f,.125f,180),["klatka2"]=(7.85f,1.11f,.115f,180),["klatka3"]=(7.82f,.07f,.115f,180),["klatka4"]=(7.89f,4.27f,.115f,180),["klatka5"]=(7.89f,4.27f,.735f,180),
		["klatka0_ja"]=(6.95f,3.40f,0,0),["klatka1_ja"]=(6.95f,2.16f,0,0),["klatka2_ja"]=(6.88f,1.11f,0,0),["klatka3_ja"]=(6.80f,.07f,0,0),["klatka4_ja"]=(6.95f,4.27f,0,0),["klatka5_ja"]=(6.95f,4.27f,0,0),
		["krzeslo0"]=(6.05f,-2.33f,0,90),["krzeslo1"]=(6.75f,-2.33f,0,90),["kosz_smieci"]=(2.80f,5.20f,0,-90),["kosz_ja"]=(2.80f,4.62f,0,90),["lustro"]=(2.2f,-2.665f,1.55f,90),["lustro_ja"]=(2.2f,-1.6f,0,-90),["miotla"]=(.55f,-2.08f,0,-90),["prysznic"]=(1.81f,5.515f,1.30f,-90),["lampa"]=(1.50f,1.54f,2.42f,0),
		["kurier_auto"]=(13.42f,-.98f,-.138f,-90),["kurier_karton"]=(13.42f,-2.12f,.476f,90),["kurier_kierowca"]=(14.95f,-5.5f,-.138f,180),["paczka_duza"]=(11.22f,.95f,0,90),["paczka_duza_ja"]=(10.35f,.95f,0,0),["kontener"]=(9.46f,-8.05f,0,0),["kontener_ja"]=(10.42f,-8.05f,0,180),["kontener_papier"]=(9.46f,-9.30f,0,0),["kontener_papier_ja"]=(10.42f,-9.30f,0,180)};
	public const float WysKrzesla=.455f;
	public Transform3D Punkt(string n){ if(!PU.TryGetValue(n,out var p)){ GD.PushError("Salon: brak punktu "+n); return Transform3D.Identity; } return new(new Basis(Vector3.Up,Mathf.DegToRad(p.k)),K.V(p.x,p.y,p.z)); }
	// ---- drzwi, kartka, klatki
	class Zaw{ public AnimatableBody3D b; public float cel,x,max,tl; public Vector3 os=Vector3.Up; } Zaw drz; readonly Zaw[] kl=new Zaw[6]; Node3D kartka,kartka2; float karX; bool otw;
	Zaw Zawias(string g,Vector3 p,float max,float tl,(Vector3 a,Vector3 b)[] br){ var b=new AnimatableBody3D{Name=g,Position=p,CollisionLayer=Warstwa.Swiat,CollisionMask=0,SyncToPhysics=false}; gr[g].Position=-p; b.AddChild(gr[g]); foreach(var q in br) b.AddChild(new CollisionShape3D{Shape=new BoxShape3D{Size=(q.b-q.a).Abs()},Position=(q.a+q.b)/2-p}); AddChild(b); return new Zaw{b=b,max=max,tl=tl}; }
	void RuchomeElementy(){
		drz=Zawias("dyn_drzwi",K.V(8.57,-2.22,0),1.62f,3.2f,new[]{(K.V(8.55,-2.21,.02),K.V(8.59,-1.085,2.215))});
		var szy=new MeshInstance3D{Mesh=new QuadMesh{Size=new(1.0f,2.03f)},RotationDegrees=new(0,-90,0),Position=K.V(8.57,-1.65,1.16)-drz.b.Position,CastShadow=GeometryInstance3D.ShadowCastingSetting.Off,MaterialOverride=Szyba()}; drz.b.AddChild(szy);
		(float x,float y0,float y1,float h,float p)[] kd={(7.476f,3.028f,3.772f,.588f,3.772f),(7.503f,1.93f,2.392f,.532f,2.392f),(7.396f,.728f,1.492f,.608f,1.492f),(7.336f,-.412f,.552f,.608f,.552f),(7.476f,3.928f,4.612f,.588f,4.612f),(7.476f,3.928f,4.612f,.588f,4.612f)};
		for(int i=0;i<6;i++){ var k=kd[i]; float dz=i==5?.62f:0; kl[i]=Zawias("dyn_klatka"+i,K.V(k.x,k.p,0),-1.95f,4f,new[]{(K.V(k.x-.006,k.y0,.03+dz),K.V(k.x+.006,k.y1,k.h+dz))}); if(i>3) Wlacz(kl[i].b,false); }
		// kartka na szybie drzwi: os pionowa przez srodek
		var kp=K.V(8.538,-1.65,1.525); kartka=new Node3D{Position=kp-drz.b.Position}; foreach(var g in new[]{"dyn_kartka"}) { var gk=gr[g]; RemoveChild(gk); gk.QueueFree(); gr.Remove(g); } var mat=dn.J.GetProperty("mat"); var mk=new MeshInstance3D{Mesh=MatSalon.Siatka(dn,dn.J.GetProperty("grupy").GetProperty("dyn_kartka").EnumerateArray().Where(e=>e.GetProperty("m").GetString()!="chrom").Select(e=>{ var n=e.GetProperty("m").GetString(); ShaderMaterial m=Zywy(n,mat.GetProperty(n)); if(n=="kartka"&&MatSalon.Tek("kartka_kolor") is {} t){ m.SetShaderParameter("tk",t); m.SetShaderParameter("jest_k",true); m.SetShaderParameter("kolor",Vector3.One); } return (e,(Material)m); }),false),Position=-kp}; kartka.AddChild(mk); drz.b.AddChild(kartka); kartka2=(Node3D)kartka.Duplicate(); kartka2.Position+=Vector3.Left*.007f; drz.b.AddChild(kartka2); // druga strona: ten sam stan widziany od srodka
	}
	static void Wlacz(Node3D n,bool w){ n.Visible=w; n.ProcessMode=w?ProcessModeEnum.Inherit:ProcessModeEnum.Disabled; }
	public float Drzwi{get=>drz.cel;set=>drz.cel=K.Ogr(value,0,1);} public float DrzwiStan=>drz.x; public bool Otwarte{get=>otw;set=>otw=value;} public void KlatkaDrzwi(int i,float c){ if(i>=0&&i<6) kl[i].cel=K.Ogr(c,0,1); } public float KlatkaStan(int i)=>kl[i].x; public int Klatki=>kupione.Contains("klatki2")?6:4;
	static void Ruszaj(Zaw z,double dt){ if(Math.Abs(z.x-z.cel)<1e-4) return; float d=z.cel-z.x; z.x+=Math.Clamp(d*(1-MathF.Exp(-z.tl*(float)dt)),-(float)dt*1.6f,(float)dt*1.6f); if(Math.Abs(z.x-z.cel)<.0005f) z.x=z.cel; z.b.Rotation=new(0,z.x*z.max,0); }
	public override void _PhysicsProcess(double dt){ Ruszaj(drz,dt); foreach(var z in kl) Ruszaj(z,dt); KrokDrzwiMag(dt); }
	public override void _Process(double dt){ karX=K.Ku(karX,otw?1:0,7,dt); kartka.Rotation=new(MathF.Sin(karX*MathF.PI)*.18f,karX*MathF.PI,0); kartka2.Rotation=new(MathF.Sin(karX*MathF.PI)*.18f,(karX+1)*MathF.PI,0); KrokEfektow(dt); KrokMebli(dt); KrokPokoi((float)dt); KrokFasady((float)dt); KrokOkluzji(); KrokLustra(); }
	public void Kup(string id){ if(!kupione.Add(id)) return; var g="u_"+(id=="lampa_led"?"lampa":id); if(gr.TryGetValue(g,out var w)) w.Visible=true; if(cia.TryGetValue(g,out var b)) b.ProcessMode=ProcessModeEnum.Inherit; if(id=="fotele"){ gr["krzesla"].Visible=false; cia["krzesla"].ProcessMode=ProcessModeEnum.Disabled; } if(id=="klatki2") for(int i=4;i<6;i++) Wlacz(kl[i].b,true); if(id=="lampa_led") LampaLed(); Budujsiatke(); OdswiezOdbicia(); }
}
