// Wspolne: uklad wspolrzednych, wczytywanie danych json+bin, narzedzia matematyczne
using Godot; using System; using System.Collections.Generic; using System.Runtime.InteropServices; using System.Text.Json;
namespace Groomer;
public static class K {
	/// Blender (x,y,z; Z w gore) -> Godot (x,z,-y). Kat obrotu wokol pionu ma ten sam znak; przod postaci/zwierzaka przy kacie 0 = +X.
	public static Vector3 V(float x,float y,float z)=>new(x,z,-y);
	public static Vector3 V(double x,double y,double z)=>new((float)x,(float)z,(float)-y);
	public static Vector3 Przod(float kat)=>new(MathF.Cos(kat),0,-MathF.Sin(kat));
	public static float Kat(Vector3 d)=>MathF.Atan2(-d.Z,d.X);
	public static float Zaw(float a){ a%=MathF.Tau; return a>MathF.PI?a-MathF.Tau:a<-MathF.PI?a+MathF.Tau:a; }
	public static float Ogr(float x,float a,float b)=>x<a?a:x>b?b:x;
	public static float Gl(float a,float b,float x){ var t=Ogr((x-a)/(b-a),0,1); return t*t*(3-2*t); }
	public static float Ku(float a,float b,float szybkosc,double dt)=>a+(b-a)*(1-MathF.Exp(-szybkosc*(float)dt));
	public static Vector3 Ku(Vector3 a,Vector3 b,float szybkosc,double dt)=>a.Lerp(b,1-MathF.Exp(-szybkosc*(float)dt));
	public static readonly Random Los=new();
	public static float Losuj(float a,float b)=>a+(float)Los.NextDouble()*(b-a);
	public static T Wyb<T>(IReadOnlyList<T> l)=>l[Los.Next(l.Count)];
}
/// Plik danych: nazwa.json + nazwa.bin; pola [przesuniecie, liczba, typ] jak w wersji przegladarkowej.
public sealed class Dane {
	public readonly JsonElement J; public readonly byte[] B;
	public Dane(string sciezka){ J=JsonDocument.Parse(Godot.FileAccess.GetFileAsString(sciezka+".json")).RootElement; B=Godot.FileAccess.GetFileAsBytes(sciezka+".bin"); if(B.Length==0) GD.PushError("Brak danych "+sciezka); }
	public static bool Jest(string sciezka)=>Godot.FileAccess.FileExists(sciezka+".json");
	public T[] Tab<T>(JsonElement e) where T:struct { int o=e[0].GetInt32(),n=e[1].GetInt32(); return MemoryMarshal.Cast<byte,T>(B.AsSpan(o,n*Marshal.SizeOf<T>())).ToArray(); }
	public float[] F(JsonElement e)=>Tab<float>(e); public byte[] Bajty(JsonElement e)=>Tab<byte>(e); public int[] I(JsonElement e)=>Tab<int>(e);
	public static Vector3 Wek(JsonElement e)=>new(e[0].GetSingle(),e[1].GetSingle(),e[2].GetSingle());
}
