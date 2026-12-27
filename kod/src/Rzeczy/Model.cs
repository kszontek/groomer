// Modele narzedzi: wczytanie rekw.json/bin, materialy, ruchome czesci
using Godot; using System; using System.Collections.Generic; using System.Linq; using System.Text.Json;
namespace Groomer;
public sealed class CzescM{ public string Nazwa; public Node3D W; public Vector3 Piw,Os; public List<MeshInstance3D> S=new(); }
public sealed class Model{
	public Node3D W; public Dictionary<string,CzescM> Cz=new(); public Vector3 Czubek; public Vector3? Kabel; public Aabb Ram; public List<GeometryInstance3D> Siatki=new();
	public void Podsw(float v){ foreach(var s in Siatki) s.SetInstanceShaderParameter("podsw",v); }
	public void Obroc(string cz,float kat){ if(Cz.TryGetValue(cz,out var c)) c.W.Basis=new Basis(c.Os,kat); }
	public void Przesun(string cz,Vector3 d){ if(Cz.TryGetValue(cz,out var c)) c.W.Position=c.Piw+d; }
}
public static class Materialy{
	static readonly Dictionary<string,Shader> sh=new(); static readonly Dictionary<string,Texture2D> tx=new(); static readonly Dictionary<string,ShaderMaterial> mt=new();
	public static Shader Sh(string n){ if(!sh.TryGetValue(n,out var s)) sh[n]=s=GD.Load<Shader>("res://shadery/rzeczy/"+n+".gdshader"); return s; }
	public static Texture2D Tex(string p){ if(tx.TryGetValue(p,out var t)) return t; if(!p.StartsWith("res://")) p="res://dane/rzeczy/"+p; var i=new Image(); var b=Godot.FileAccess.GetFileAsBytes(p); if(b.Length==0||(p.EndsWith("png")?i.LoadPngFromBuffer(b):i.LoadWebpFromBuffer(b))!=Error.Ok){ GD.PushWarning("Brak tekstury "+p); return null; } i.GenerateMipmaps(); return tx[p]=ImageTexture.CreateFromImage(i); }
	/// k = kolor liniowy; r chropowatosc; m metal
	public static ShaderMaterial Rob(Vector3 k,float r,float m=0,string tex=null,bool dwu=false,float puch=0,float spec=.5f){ var key=$"{k}{r}{m}{tex}{dwu}{puch}{spec}"; if(mt.TryGetValue(key,out var z)) return z; z=new ShaderMaterial{Shader=Sh(dwu?"rzecz2":"rzecz")}; z.SetShaderParameter("kol",k); z.SetShaderParameter("ro",r); z.SetShaderParameter("me",m); z.SetShaderParameter("puch",puch); z.SetShaderParameter("spec",spec); if(tex!=null&&Tex(tex) is Texture2D t) z.SetShaderParameter("tk",t); return mt[key]=z; }
	public static ShaderMaterial Z(JsonElement e,string n){ var k=Dane.Wek(e.GetProperty("k")); float g(string a,float d)=>e.TryGetProperty(a,out var v)?v.GetSingle():d; if(g("p",0)>0){ if(mt.TryGetValue("p"+n,out var z)) return z; z=new ShaderMaterial{Shader=Sh("plyn")}; z.SetShaderParameter("kol",k); z.SetShaderParameter("ro",g("r",.1f)); return mt["p"+n]=z; }
		return Rob(k,g("r",.5f),g("m",0),e.TryGetProperty("tex",out var t)?t.GetString()+"_kolor.webp":null,g("dwu",0)>0,g("puch",0),g("spec",.5f)); }
}
public static class Modele{
	static readonly Dictionary<string,List<(string cz,ArrayMesh m)>> cache=new(); static Dictionary<string,Dane> zr;
	/// Zrodla: rekw (narzedzia, pas) i prod (produkty, worek, mop)
	static Dictionary<string,Dane> Zr{ get{ if(zr!=null) return zr; zr=new(); foreach(var p in new[]{"rekw","prod"}) if(Dane.Jest("res://dane/rzeczy/"+p)){ var q=new Dane("res://dane/rzeczy/"+p); foreach(var e in q.J.GetProperty("siatki").EnumerateArray()) zr.TryAdd(e.GetProperty("n").GetString(),q); } return zr; } } static Dane D(string n)=>Zr[n];
	public static IEnumerable<string> Nazwy=>Zr.Keys;
	public static bool Jest(string n)=>Zr.ContainsKey(n);
	static List<(string,ArrayMesh)> Siatki(string n){ if(cache.TryGetValue(n,out var l)) return l; var po=new Dictionary<string,ArrayMesh>(); var D=Zr[n]; var mat=D.J.GetProperty("mat");
		foreach(var e in D.J.GetProperty("siatki").EnumerateArray()){ if(e.GetProperty("n").GetString()!=n) continue; var cz=e.GetProperty("cz").GetString(); if(!po.TryGetValue(cz,out var m)) po[cz]=m=new ArrayMesh(); var mz=Materialy.Z(mat.GetProperty(e.GetProperty("m").GetString()),e.GetProperty("m").GetString()); if(n.StartsWith("poj_")&&mz.Shader==Materialy.Sh("rzecz")){ /*pojemniki stoja w sloncu: scianki widac takze od srodka, biala naklejka jest matowa i przygaszona*/ bool et=mz.GetShaderParameter("tk").Obj is Texture2D; mz=(ShaderMaterial)mz.Duplicate(); mz.Shader=Materialy.Sh("rzecz2"); mz.SetShaderParameter("kol",mz.GetShaderParameter("kol").AsVector3()*(et?.36f:.85f)); if(et){ mz.SetShaderParameter("ro",.8f); mz.SetShaderParameter("spec",.2f); } } Dodaj(m,D,e,mz,Piw(n,cz).p); }
		return cache[n]=po.Select(q=>(q.Key,q.Value)).ToList(); }
	static (Vector3 p,Vector3 o) Piw(string n,string cz){ if(D(n).J.GetProperty("piwoty").TryGetProperty(n+":"+cz,out var q)){ var a=Dane.Wek(q[0]); var o=Dane.Wek(q[1]); return (K.V(a.X,a.Y,a.Z),K.V(o.X,o.Y,o.Z)); } return (Vector3.Zero,Vector3.Up); }
	/// Dodaje powierzchnie z pola danych w ukladzie Blendera
	public static void Dodaj(ArrayMesh m,Dane D,JsonElement e,Material mat,Vector3 piw){ var p=D.F(e.GetProperty("p")); var nr=D.Tab<short>(e.GetProperty("nr")); var ao=D.Bajty(e.GetProperty("ao")); var ix=D.I(e.GetProperty("i")); float[] uv=e.TryGetProperty("uv",out var u)?D.F(u):null; int c=p.Length/3; var P=new Vector3[c]; var N=new Vector3[c]; var C=new Color[c]; var U=new Vector2[c];
		for(int i=0;i<c;i++){ P[i]=K.V(p[i*3],p[i*3+1],p[i*3+2])-piw; N[i]=K.V(nr[i*3]/32767f,nr[i*3+1]/32767f,nr[i*3+2]/32767f).Normalized(); C[i]=new Color(ao[i]/255f,0,0); if(uv!=null) U[i]=new(uv[i*2],uv[i*2+1]); }
		for(int i=0;i<ix.Length;i+=3) (ix[i+1],ix[i+2])=(ix[i+2],ix[i+1]);
		var a=new Godot.Collections.Array(); a.Resize((int)Mesh.ArrayType.Max); a[(int)Mesh.ArrayType.Vertex]=P; a[(int)Mesh.ArrayType.Normal]=N; a[(int)Mesh.ArrayType.Color]=C; a[(int)Mesh.ArrayType.TexUV]=U; a[(int)Mesh.ArrayType.Index]=ix; m.AddSurfaceFromArrays(Mesh.PrimitiveType.Triangles,a); m.SurfaceSetMaterial(m.GetSurfaceCount()-1,mat); }
	public static Model Rob(string n){ var o=new Model{W=new Node3D{Name=n}}; Aabb? r=null; foreach(var (cz,m) in Siatki(n)){ var (p,os)=Piw(n,cz); var c=new CzescM{Nazwa=cz,Piw=p,Os=os,W=new Node3D{Position=p,Name=cz}}; var mi=new MeshInstance3D{Mesh=m}; c.W.AddChild(mi); c.S.Add(mi); o.Siatki.Add(mi); o.W.AddChild(c.W); o.Cz[cz]=c; var ab=m.GetAabb(); ab.Position+=p; r=r==null?ab:r.Value.Merge(ab); }
		o.Ram=r??new Aabb(); if(D(n).J.GetProperty("czubek").TryGetProperty(n,out var q)){ var v=Dane.Wek(q); o.Czubek=K.V(v.X,v.Y,v.Z); } if(D(n).J.GetProperty("kabel").TryGetProperty(n,out q)){ var v=Dane.Wek(q); o.Kabel=K.V(v.X,v.Y,v.Z); } return o; }
	/// Wierzcholki wszystkich czesci (do bryly zderzen)
	public static Vector3[] Punkty(string n){ var l=new List<Vector3>(); foreach(var (cz,m) in Siatki(n)){ var p=Piw(n,cz).p; for(int s=0;s<m.GetSurfaceCount();s++) foreach(var v in (Vector3[])m.SurfaceGetArrays(s)[(int)Mesh.ArrayType.Vertex]) l.Add(v+p); } return l.ToArray(); }
}
