// Szkielet zwierzaka: spoczynek = same przesuniecia (uklad Godota, przod +X). Macierze skory jako 3 wiersze vec4 na kosc.
using Godot; using System.Collections.Generic; using System.Text.Json;
namespace Groomer;
public sealed class SzkieletZw{
	public readonly int N; public readonly Dictionary<string,int> Id=new(); public readonly string[] Nazwa; public readonly int[] Rod; public readonly Vector3[] P0,Off,T; public readonly Quaternion[] Q; public readonly float[] S; public readonly Vector3[] S2; public readonly Transform3D[] W,B; public readonly Quaternion[] WQ; public readonly Vector4[] Wiersze;
	public SzkieletZw(JsonElement ko){ N=ko.GetArrayLength(); Nazwa=new string[N]; Rod=new int[N]; P0=new Vector3[N]; Off=new Vector3[N]; T=new Vector3[N]; Q=new Quaternion[N]; S=new float[N]; S2=new Vector3[N]; W=new Transform3D[N]; B=new Transform3D[N]; WQ=new Quaternion[N]; Wiersze=new Vector4[132];
		for(int i=0;i<N;i++){ var k=ko[i]; Nazwa[i]=k.GetProperty("n").GetString(); Id[Nazwa[i]]=i; var r=k.GetProperty("r"); Rod[i]=r.ValueKind==JsonValueKind.Null?-1:Id[r.GetString()]; var p=Dane.Wek(k.GetProperty("p")); P0[i]=new(p.X,p.Z,-p.Y); Off[i]=Rod[i]<0?P0[i]:P0[i]-P0[Rod[i]]; Q[i]=Quaternion.Identity; S[i]=1; S2[i]=Vector3.One; } Licz(); }
	public int this[string n]=>Id.TryGetValue(n,out var i)?i:-1;
	public void Licz(int od=0){ for(int i=od;i<N;i++){ int r=Rod[i]; var m=new Transform3D(new Basis(Q[i]).Scaled(Vector3.One*S[i]),Off[i]+T[i]); W[i]=r<0?m:W[r]*m; WQ[i]=r<0?Q[i]:WQ[r]*Q[i]; } }
	public void Skora(){ for(int i=0;i<N;i++){ var b=W[i]; if(S2[i]!=Vector3.One) b=b*new Transform3D(Basis.FromScale(S2[i]),Vector3.Zero); b=b*new Transform3D(Basis.Identity,-P0[i]); B[i]=b; Wiersze[i*3]=new(b.Basis.X.X,b.Basis.Y.X,b.Basis.Z.X,b.Origin.X); Wiersze[i*3+1]=new(b.Basis.X.Y,b.Basis.Y.Y,b.Basis.Z.Y,b.Origin.Y); Wiersze[i*3+2]=new(b.Basis.X.Z,b.Basis.Y.Z,b.Basis.Z.Z,b.Origin.Z); } }
	/// pochyl = nos w gore +, obrot = w lewo + (wokol pionu), przechyl wokol osi X
	public static Quaternion E(float przechyl,float pochyl,float obrot)=>new Quaternion(Vector3.Up,obrot)*new Quaternion(Vector3.Back,pochyl)*new Quaternion(Vector3.Right,przechyl);
	public void Ust(int i,float przechyl,float pochyl,float obrot){ if(i>=0) Q[i]=E(przechyl,pochyl,obrot); }
}
