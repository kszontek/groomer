// Zwierzak: cialo + siersc + pozy (stoi/siedzi/lezy/na rekach/otrzepuje) z IK lap, chod bez slizgania, mimika. Wezel = Transform w swiecie, kosci w ukladzie wlasnym (+X przod).
using Godot; using System; using System.Collections.Generic; using System.Text.Json; using System.Threading.Tasks;
namespace Groomer;
static class RejestrB{ [System.Runtime.CompilerServices.ModuleInitializer] internal static void R()=>Fabryka.Zwierze=Zwierze.Nowe; }
public sealed partial class Zwierze:IZwierze{
	static readonly Dictionary<string,float> MASY=new(){["doodle"]=27,["buldog"]=12,["husky"]=23,["owczarek"]=34,["pudel"]=25,["corgi"]=12,["jamnik"]=8.5f,["mops"]=8,["brytyjczyk"]=5.5f,["mainecoon"]=7.5f,["ragdoll"]=6.5f,["krolik"]=2.2f,["swinka"]=1.05f,["chomik"]=.14f,["fretka"]=1.2f,["szynszyla"]=.6f};
	public static readonly string[] Gatunki={"doodle","buldog","husky","owczarek","pudel","corgi","jamnik","mops","brytyjczyk","mainecoon","ragdoll","krolik","swinka","chomik","fretka","szynszyla"};
	public static async Task<IZwierze> Nowe(Node rodzic,string gat){ if(gat is "charlie" or "golden") gat="doodle"; var d=await DaneZw.Wez(gat); return new Zwierze(rodzic,d); }
	public readonly DaneZw D; public readonly SzkieletZw Sk; public readonly Futro F; readonly List<ShaderMaterial> mat=new(); readonly ShaderMaterial mStrefa; readonly MeshInstance3D cialo,strefa; readonly Dictionary<string,ShaderMaterial> m=new();
	public Node3D Wezel{get;} public string Gat=>D.Gat; public float Masa{get;} public Aabb Wymiar{get;} public float Skala{get;} public bool Widac{ get=>Wezel.Visible; set=>Wezel.Visible=value; }
	Vector3 poz; float obr; bool skok=true; public Vector3 Poz{ get=>poz; set{ if(poz.DistanceTo(value)>.4f) skok=true; poz=value; } } public float Obr{ get=>obr; set{ if(MathF.Abs(K.Zaw(value-obr))>.8f) skok=true; obr=value; } } public float ObrC{get;set;}
	public float Spokoj{get;set;}=1; public Vector3? Patrz{get;set;}
	Zwierze(Node rodzic,DaneZw d){ D=d; Sk=new SzkieletZw(d.J.GetProperty("kosci")); Skala=d.P("skala",1); Masa=MASY.TryGetValue(d.Gat,out var kg)?kg:5; Wezel=new Node3D{Name="Zwierze_"+d.Gat}; rodzic.AddChild(Wezel); Wymiar=new Aabb(d.Min*Skala,(d.Max-d.Min)*Skala); kot=d.P("kot",0)>0; maly=d.P("kuc",0)>0||d.Gat=="fretka";
		var me=new ArrayMesh(); float korz=d.PF("korz",0); long fl=((long)Mesh.ArrayCustomFormat.Rgba8Unorm<<(int)Mesh.ArrayFormat.FormatCustom0Shift)|((long)Mesh.ArrayCustomFormat.Rgba8Unorm<<(int)Mesh.ArrayFormat.FormatCustom1Shift);
		foreach(var (n,a) in Scal(d.Siatki)){ if(n=="obroza"&&Foto.Arg("bezobrozy")!=null) continue; me.AddSurfaceFromArrays(Mesh.PrimitiveType.Triangles,a,null,null,(Mesh.ArrayFormat)fl); me.SurfaceSetMaterial(me.GetSurfaceCount()-1,Material(n,korz)); }
		var ab=new Aabb((d.Min+d.Max)/2-Vector3.One*d.Dlug,Vector3.One*2*d.Dlug); me.CustomAabb=ab; cialo=new MeshInstance3D{Mesh=me,CustomAabb=ab,GIMode=GeometryInstance3D.GIModeEnum.Disabled}; Wezel.AddChild(cialo);
		var mo=new ArrayMesh(); mo.AddSurfaceFromArrays(Mesh.PrimitiveType.Triangles,d.ObA,null,null,(Mesh.ArrayFormat)fl); mo.CustomAabb=ab; mStrefa=new ShaderMaterial{Shader=GD.Load<Shader>("res://shadery/zwierz/strefa.gdshader"),RenderPriority=8}; strefa=new MeshInstance3D{Mesh=mo,MaterialOverride=mStrefa,CustomAabb=ab,Visible=false,CastShadow=GeometryInstance3D.ShadowCastingSetting.Off,Layers=2}; Wezel.AddChild(strefa);
		var barwa=Vector3.One; F=new Futro(Wezel,d,barwa); obW=new Vector3[d.ObP.Length]; styk=new Styk(Wezel,d,Sk,Skala,d.Dlug*Skala*1.7f); Przygotuj(); czas=K.Losuj(0,9); mrugT=K.Losuj(1,4); Krok(1/60.0); }
	static List<(string,Godot.Collections.Array)> Scal(List<(string,Godot.Collections.Array)> l){ var w=new List<(string,Godot.Collections.Array)>(); var g=new Dictionary<string,List<Godot.Collections.Array>>(); foreach(var (n,a) in l){ if(!g.TryGetValue(n,out var q)) g[n]=q=new(); q.Add(a); }
		foreach(var (n,q) in g){ if(q.Count==1){ w.Add((n,q[0])); continue; } var V=new List<Vector3>();var N=new List<Vector3>();var U=new List<Vector2>();var C=new List<Color>();var I=new List<int>();var b0=new List<byte>();var b1=new List<byte>(); foreach(var a in q){ int o=V.Count; var v=a[0].AsVector3Array(); V.AddRange(v); N.AddRange(a[1].AsVector3Array()); C.AddRange(a[(int)Mesh.ArrayType.Color].AsColorArray()); if(a[(int)Mesh.ArrayType.TexUV].VariantType!=Variant.Type.Nil) U.AddRange(a[(int)Mesh.ArrayType.TexUV].AsVector2Array()); foreach(var i in a[(int)Mesh.ArrayType.Index].AsInt32Array()) I.Add(i+o); b0.AddRange(a[(int)Mesh.ArrayType.Custom0].AsByteArray()); b1.AddRange(a[(int)Mesh.ArrayType.Custom1].AsByteArray()); }
			var z=new Godot.Collections.Array(); z.Resize((int)Mesh.ArrayType.Max); z[0]=V.ToArray(); z[1]=N.ToArray(); z[(int)Mesh.ArrayType.Color]=C.ToArray(); if(U.Count==V.Count) z[(int)Mesh.ArrayType.TexUV]=U.ToArray(); z[(int)Mesh.ArrayType.Index]=I.ToArray(); z[(int)Mesh.ArrayType.Custom0]=b0.ToArray(); z[(int)Mesh.ArrayType.Custom1]=b1.ToArray(); w.Add((n,z)); } return w; }
	ShaderMaterial Material(string n,float korz){ var s=new ShaderMaterial{Shader=GD.Load<Shader>("res://shadery/zwierz/"+(n=="oko"?"oko":"skora")+".gdshader")}; void U(string k,Variant v)=>s.SetShaderParameter(k,v); mat.Add(s); m[n]=s;
		switch(n){
			case "skora": U("vk",true); U("futro",1f); U("chrop",.8f); U("polysk",.15f); U("kolor",D.Gat=="doodle"?new Vector3(.88f,.70f,.53f):korz>.6f?new Vector3(1.08f,1.05f,1.02f):korz>0?new Vector3(.84f,.81f,.78f):new Vector3(.90f,.80f,.69f)); break;
			case "oko": U("kolor",D.PV("oko",new(.10f,.045f,.015f))); U("kot",kot?1f:0f); U("zrenica",kot?.50f:maly?.62f:.34f); break;
			case "nos_k": U("vk",true); U("kolor",D.PV("nos",new(.013f,.0105f,.0105f))); U("chrop",.40f); U("polysk",.8f); U("szum",1500f/MathF.Max(.5f,D.PG("nos",1))); break;
			case "powieka": U("kolor",D.PV("powieka",new(.022f,.015f,.013f))); U("chrop",.34f); break;
			case "jezyk": U("kolor",new Vector3(.62f,.20f,.22f)); U("chrop",.36f); U("sss",.5f); U("szum",420f); U("polysk",.45f); U("cien",.25f); break;
			case "powieka_g": U("vk",true); U("chrop",.92f); U("polysk",.08f); U("szum",1400f); U("sss",.08f); break;
			case "dziaslo": U("vk",true); U("chrop",.28f); U("sss",.3f); U("polysk",.9f); break;
			case "zab": U("kolor",new Vector3(.80f,.74f,.62f)); U("chrop",.22f); U("sss",.2f); break;
			case "pazur": U("kolor",D.PV("pazur",new(.05f,.04f,.035f))); U("chrop",.35f); break;
			case "obroza": U("kolor",D.PV("obroza",new(.03f,.05f,.12f))); U("chrop",.55f); break;
			case "wasy": U("kolor",new Vector3(.85f,.83f,.80f)); U("chrop",.4f); break;
			default: U("vk",true); U("chrop",.6f); U("sss",.4f); break; }
		return s; }
	public void Usun(){ F.Usun(); Wezel.QueueFree(); }
	// ---------- futro ----------
	public int Wlosy=>D.NW; public byte[] X=>F.X; public float DlugoscMM(int i)=>D.L[i]*F.X[i*4]/255f*1000*Skala; public Vector3 Korzen(int i)=>D.Korz[i]; 
	/// Barwa siersci taka, jaka widac na zwierzaku (z rozjasnieniem i nasyceniem z shadera), sRGB: klaki biora ja wprost.
	public Color Kolor(int i){ float jr=D.PF("jas",1.35f)*1.30f,sz=D.PF("szar",.84f); var k=new Vector3(MathF.Pow(D.Kol[i*4]/255f,2.2f),MathF.Pow(D.Kol[i*4+1]/255f,2.2f),MathF.Pow(D.Kol[i*4+2]/255f,2.2f)); var g=Vector3.One*k.Dot(new(.3f,.5f,.2f)); k=g.Lerp(k,sz)*jr; float mx=Math.Max(k.X,Math.Max(k.Y,k.Z)); if(mx>.95f) k*=.95f/mx; return new(MathF.Pow(k.X,1/2.2f),MathF.Pow(k.Y,1/2.2f),MathF.Pow(k.Z,1/2.2f)); }
	public int NaFutrze(Vector3 rest,float r,Action<int,float> f)=>D.NaFutrze(rest,r/Skala,f); public void OddajX(){ F.OddajX(); double s=0; int n=0; for(int i=2;i<F.X.Length;i+=4*97){ s+=F.X[i]; n++; } m["skora"].SetShaderParameter("mokre",(float)(s/255/n)); }
	readonly Vector4[] dlonie=new Vector4[4]; Vector4 wiatr; public void Dlon(int i,Vector3 p,float r)=>dlonie[i]=new(p.X,p.Y,p.Z,r); public void Wiatr(Vector3 p,float moc)=>wiatr=new(p.X,p.Y,p.Z,moc);
	public IReadOnlyList<Strefa> Strefy=>D.Strefy; public void PokazStrefe(Strefa s,float moc){ strefa.Visible=s!=null&&moc>.01f; if(s==null) return; mStrefa.SetShaderParameter("sc",s.C); mStrefa.SetShaderParameter("sa",s.A); mStrefa.SetShaderParameter("sb",s.B); mStrefa.SetShaderParameter("sr",s.Polosie); mStrefa.SetShaderParameter("moc",moc); }
	// ---------- trafienia ----------
	readonly Vector3[] obW; bool obSwieza;
	void Skoruj(){ if(obSwieza) return; obSwieza=true; var P=D.ObP; var bi=D.ObBi; var w=D.ObW; var B=Sk.B; for(int i=0;i<P.Length;i++){ var s=Vector3.Zero; for(int k=0;k<4;k++){ float q=w[i*4+k]; if(q>0) s+=B[bi[i*4+k]]*P[i]*q; } obW[i]=s; } }
	public Vector3 Swiat(Vector3 r){ Skoruj(); int n=-1; float b=9e9f; var P=D.ObP; for(int i=0;i<P.Length;i++){ float q=P[i].DistanceSquaredTo(r); if(q<b){ b=q; n=i; } } var s=Vector3.Zero; for(int k=0;k<4;k++){ float q=D.ObW[n*4+k]; if(q>0) s+=Sk.B[D.ObBi[n*4+k]]*r*q; } return Wezel.GlobalTransform*s; }
	public Trafienie? Traf(Vector3 o,Vector3 d){ Skoruj(); var iv=Wezel.GlobalTransform.AffineInverse(); o=iv*o; var dl=iv.Basis*d; float sk=dl.Length(); d=dl/sk; var W=obW; var I=D.ObI; float best=9e9f,bu=0,bv=0; int h=-1;
		for(int i=0;i<I.Length;i+=3){ var a=W[I[i]]; var e1=W[I[i+2]]-a; var e2=W[I[i+1]]-a; var p=d.Cross(e2); float det=e1.Dot(p); if(det<1e-12f) continue; var t0=o-a; float u=t0.Dot(p)/det; if(u<0||u>1) continue; var q=t0.Cross(e1); float v=d.Dot(q)/det; if(v<0||u+v>1) continue; float t=e2.Dot(q)/det; if(t>0&&t<best){ best=t; h=i; bu=u; bv=v; } }
		if(h<0) return null; int A=I[h],Bb=I[h+2],C=I[h+1]; Vector3 M(Vector3[] X)=>X[A]*(1-bu-bv)+X[Bb]*bu+X[C]*bv; var g=Wezel.GlobalTransform; var r=M(D.ObP); var n=(g.Basis*(W[Bb]-W[A]).Cross(W[C]-W[A])).Normalized(); string sn=null; float bf=1.15f; foreach(var s in D.Strefy){ var q=r-s.C; var x=new Vector3(q.Dot(s.A)/s.Polosie.X,q.Dot(s.B)/s.Polosie.Y,q.Dot(s.A.Cross(s.B))/s.Polosie.Z); float f=MathF.Pow(MathF.Pow(MathF.Abs(x.X),4)+MathF.Pow(MathF.Abs(x.Y),4)+MathF.Pow(MathF.Abs(x.Z),4),.25f); if(f<bf){ bf=f; sn=s.Nazwa; } }
		return new Trafienie{P=g*M(W),N=n,R=r,T=best/sk,Strefa=sn}; }
	List<(string,Vector3)> paz; public List<(string lapa,Vector3 rest)> Pazury(){ if(paz!=null) return paz; paz=new(); float fs=Math.Max(.2f,D.P("FS",1)); foreach(var e in D.J.GetProperty("punkty").GetProperty("pazury").EnumerateArray()) paz.Add((e[0].GetString(),new Vector3(e[1].GetSingle()+.010f*fs,.012f*fs,-e[2].GetSingle()))); return paz; }
	public (Vector3 l,Vector3 p) Uszy(){ var u=D.J.GetProperty("punkty").GetProperty("uszy"); var a=Dane.Wek(u[0]); var b=Dane.Wek(u[1]); return (new(a.X,a.Z,-a.Y),new(b.X,b.Z,-b.Y)); }
	public Transform3D Obroza{get{ int s=Sk["szyja"]; var g=Sk.P0[Sk["glowa"]]; var r=Sk.P0[s].Lerp(g,.45f); var t=Wezel.GlobalTransform*Sk.B[s]; return new Transform3D(t.Basis.Orthonormalized(),t*r); }}
	public (Vector3 klatka,Vector3 zad) PunktyChwytu(){ var g=Wezel.GlobalTransform; return (g*(Sk.B[Sk["klatka"]]*kl),g*(Sk.B[Sk["miednica"]]*zd)); }
}
