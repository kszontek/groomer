// Leniwa mapa bryl statycznych: w kazdej kolumnie 4x4 cm lista pelnych przedzialow wysokosci. Tania kolizja dla kabli, wezy, klakow i kropel.
using Godot; using System; using System.Collections.Generic;
namespace Groomer;
public sealed class Kolumny{
	const float C=.04f; const int M=8192; readonly Dictionary<int,(float d,float g)[]> k=new(); readonly PhysicsDirectSpaceState3D s; readonly PhysicsRayQueryParameters3D q=new(){CollisionMask=Warstwa.Swiat,HitFromInside=false,HitBackFaces=true};
	public Kolumny(World3D w){ s=w.DirectSpaceState; } public void Zapomnij()=>k.Clear();
	static int Kl(float x,float z)=>((int)MathF.Floor(x/C)+M/2)*M+(int)MathF.Floor(z/C)+M/2;
	float? Ray(Vector3 a,Vector3 b){ q.From=a; q.To=b; var h=s.IntersectRay(q); return h.Count==0?null:((Vector3)h["position"]).Y; }
	(float d,float g)[] Kol(float x,float z){ int key=Kl(x,z); if(k.TryGetValue(key,out var l)) return l; float X=(MathF.Floor(x/C)+.5f)*C,Z=(MathF.Floor(z/C)+.5f)*C; var o=new List<(float,float)>(); float y=2.95f;
		for(int i=0;i<10&&y>.02f;i++){ var g=Ray(new(X,y,Z),new(X,-.3f,Z)); if(g==null) break; float t=g.Value; if(t<.02f) break; float y2=t-.008f; var n=Ray(new(X,y2,Z),new(X,-.3f,Z)); float dol; float od=n??0; var u=Ray(new(X,od+.004f,Z),new(X,t+.01f,Z)); dol=u is float f&&f<t-.001f?f:MathF.Max(od,t-.02f); o.Add((dol,t)); y=MathF.Min(dol-.004f,y2); }
		return k[key]=o.ToArray(); }
	/// wysokosc najblizszej powierzchni pod p (min. podloga 0)
	public float Pod(Vector3 p,float zapas=.03f){ foreach(var (d,g) in Kol(p.X,p.Z)) if(g<=p.Y+zapas) return g; return 0; }
	public bool Pelne(Vector3 p){ foreach(var (d,g) in Kol(p.X,p.Z)) if(p.Y>d&&p.Y<g) return true; return false; }
	/// Wypycha punkt z bryl; zwraca true, gdy dotyka
	public bool Wypchnij(ref Vector3 p,Vector3 stary,float r){ bool t=false; if(p.Y<r){ p.Y=r; t=true; } foreach(var (d,g) in Kol(p.X,p.Z)){ if(p.Y>=g+r||p.Y<=d-r) continue; float gora=g+r-p.Y; if(gora<.05f||stary.Y>=g+r*.5f){ p.Y=g+r; return true; } if(p.Y-(d-r)<.02f){ p.Y=d-r; return true; } p.X=stary.X; p.Z=stary.Z; return true; } return t; }
}
