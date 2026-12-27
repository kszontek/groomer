// Materialy i siatki salonu. Wspolne dla czesci statycznej i rzeczy ruchomych (czesc D moze uzywac wprost).
using Godot; using System; using System.Collections.Generic; using System.Linq; using System.Text.Json;
namespace Groomer;
public static class MatSalon{
	public const string D="res://dane/salon/"; static readonly Dictionary<string,ShaderMaterial> C=new(); static readonly Dictionary<string,Texture2D> T=new(); static readonly Dictionary<string,Shader> S=new();
	public static Shader Sh(string n){ if(!S.TryGetValue(n,out var s)) S[n]=s=GD.Load<Shader>("res://shadery/salon/"+n+".gdshader"); return s; }
	public static Texture2D Tek(string n){ if(!T.TryGetValue(n,out var t)){ var p=D+"tex/"+n+".webp"; T[n]=t=ResourceLoader.Exists(p)?GD.Load<Texture2D>(p):null; } return t; }
	static float L(JsonElement d,string k,float dom)=>d.TryGetProperty(k,out var e)&&e.ValueKind==JsonValueKind.Number?e.GetSingle():dom; static bool B(JsonElement d,string k)=>d.TryGetProperty(k,out var e)&&(e.ValueKind==JsonValueKind.True||e.ValueKind==JsonValueKind.Number&&e.GetDouble()!=0);
	/// d = wpis z "mat" w ruchome.json / salon.json
	public static void Ustaw(ShaderMaterial m,JsonElement d){ Salon.OkTekstury(m);
		var k=d.GetProperty("k"); m.SetShaderParameter("kolor",Dane.Wek(k)); m.SetShaderParameter("szorst",Math.Max(.05f,L(d,"r",.5f))); m.SetShaderParameter("metal",L(d,"m",0)); m.SetShaderParameter("sila_n",L(d,"nor",1));
		var t=d.TryGetProperty("tex",out var e)&&e.ValueKind==JsonValueKind.String?e.GetString():null; if(t==null) return;
		void U(string u,string f,string s){ var x=Tek(t+"_"+s); if(x!=null){ m.SetShaderParameter(u,x); m.SetShaderParameter(f,true); } }
		U("tk","jest_k","kolor"); if(B(d,"arm")) U("ta","jest_a","arm"); if(B(d,"nor")) U("tn","jest_n","normal");
	}
	/// Material rzeczy ruchomej (wspolny dla wszystkich rzeczy o tej nazwie materialu)
	public static ShaderMaterial Rzecz(string nazwa,JsonElement d){ if(C.TryGetValue(nazwa,out var m)) return m; bool p=d.TryGetProperty("p",out var q)&&q.ValueKind==JsonValueKind.Number; m=new ShaderMaterial{Shader=Sh(p?"rzecz_szklo":"rzecz"),ResourceName=nazwa}; Ustaw(m,d); if(p) m.SetShaderParameter("przezr",q.GetSingle()); return C[nazwa]=m; }
	/// Siatka z pol p,nr,uv[,uv2],i ; lod=true -> poziomy szczegolowosci
	public static Mesh Siatka(Dane dn,IEnumerable<(JsonElement e,Material m)> cz,bool lod=true){
		var im=new ImporterMesh(); foreach(var (e,mt) in cz){ var a=new Godot.Collections.Array(); a.Resize((int)Mesh.ArrayType.Max); a[(int)Mesh.ArrayType.Vertex]=dn.Tab<Vector3>(Zm(e.GetProperty("p"),3)); a[(int)Mesh.ArrayType.Normal]=dn.Tab<Vector3>(Zm(e.GetProperty("nr"),3)); a[(int)Mesh.ArrayType.TexUV]=dn.Tab<Vector2>(Zm(e.GetProperty("uv"),2)); if(e.TryGetProperty("uv2",out var u2)) a[(int)Mesh.ArrayType.TexUV2]=dn.Tab<Vector2>(Zm(u2,2)); if(e.TryGetProperty("kol",out var kk)) a[(int)Mesh.ArrayType.Color]=dn.Tab<Color>(Zm(kk,4));
			var ix=dn.I(e.GetProperty("i")); for(int i=0;i<ix.Length;i+=3) (ix[i+1],ix[i+2])=(ix[i+2],ix[i+1]); a[(int)Mesh.ArrayType.Index]=ix; im.AddSurface(Mesh.PrimitiveType.Triangles,a,null,null,mt,mt.ResourceName); }
		if(lod) im.GenerateLods(25,60,new Godot.Collections.Array()); return im.GetMesh();
	}
	static JsonElement Zm(JsonElement e,int n)=>JsonDocument.Parse($"[{e[0].GetInt32()},{e[1].GetInt32()/n}]").RootElement;
	public static Transform3D Tr(JsonElement e){ Vector3 v(int i)=>new(e[i].GetSingle(),e[i+1].GetSingle(),e[i+2].GetSingle()); return new(v(0),v(3),v(6),v(9)); }
	/// Wyglad rzeczy z ruchome.json: wezel z siatkami; ruchome czesci (ostrza, pokrywy, przyciski) jako dzieci o nazwie czesci, z poczatkiem w osi obrotu
	public static Node3D Wyglad(Dane dn,JsonElement r){
		var w=new Node3D{Name=r.GetProperty("id").GetString()}; var mat=dn.J.GetProperty("mat"); foreach(var g in r.GetProperty("siatki").EnumerateArray().GroupBy(s=>s.GetProperty("cz").GetString())){
			var mi=new MeshInstance3D{Mesh=Siatka(dn,g.Select(s=>{ var n=s.GetProperty("m").GetString(); return (s,(Material)Rzecz(n,mat.GetProperty(n))); }))}; if(g.Key==""){ mi.Name="k"; w.AddChild(mi); continue; }
			var o=new Node3D{Name=g.Key}; if(r.GetProperty("osie").TryGetProperty(g.Key,out var os)) o.Position=Dane.Wek(os.GetProperty("p")); mi.Position=-o.Position; o.AddChild(mi); w.AddChild(o); }
		return w;
	}
	/// Bryly kolizji rzeczy (wypukle)
	public static IEnumerable<CollisionShape3D> Bryly(Dane dn,JsonElement r){ foreach(var k in r.GetProperty("kol").EnumerateArray()) yield return new CollisionShape3D{Shape=new ConvexPolygonShape3D{Points=dn.Tab<Vector3>(Zm(k,3)),Margin=.002f}}; }
}
