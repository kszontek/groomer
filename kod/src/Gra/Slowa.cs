// Kwestie klientow, opinie i odzywki asystentek (dane/gra/slowa.json): kazda postac ma wlasny jezyk, bez powtorek pod rzad
using Godot; using System; using System.Collections.Generic; using System.Linq; using System.Text.Json;
namespace Groomer;
public static class Slowa{
	static JsonElement D=JsonDocument.Parse(FileAccess.GetFileAsString("res://dane/gra/slowa.json")).RootElement; static readonly Dictionary<string,List<int>> ost=new();
	static (string p,string e)[] L(string dz,string kto){ var e=D; foreach(var k in dz.Split('/')) e=e.GetProperty(k); return e.GetProperty(kto).EnumerateArray().Select(x=>(x[0].GetString(),x[1].GetString())).ToArray(); }
	static (string p,string e) W((string p,string e) t,string im)=>(t.p.Replace("{0}",im),t.e.Replace("{0}",im));
	public static (string p,string e) Nr(string dz,string kto,int nr,string im){ var l=L(dz,kto); return W(l[nr%l.Length],im); }
	public static (string p,string e) Los(string dz,string kto,string im){ var l=L(dz,kto); var o=ost.TryGetValue(dz+kto,out var q)?q:ost[dz+kto]=new(); if(o.Count>=l.Length) o.RemoveRange(0,l.Length-1); var w=Enumerable.Range(0,l.Length).Where(i=>!o.Contains(i)).ToList(); int n=w[Groomer.K.Los.Next(w.Count)]; o.Add(n); return W(l[n],im); }
	public static string T((string p,string e) t)=>U.En?t.e:t.p;
}
