// Zapis produktow, kartonow i kosza (dopoki czesc D nie zapisuje ich sama), towar na start, kontenery przed salonem
using Godot; using System; using System.Collections.Generic; using System.Linq; using System.Text.Json;
namespace Groomer;
public partial class Gra{
	public sealed class ProdS{ public string R,M; public float I; public float[] T; } public sealed class KartS{ public float[] T; public string M; public bool O,Z; public List<string> C=new(); } public sealed class ZaopS{ public List<ProdS> P=new(); public List<KartS> K=new(); public float Kosz=-1; public string Worek; }
	static float[] T12(Transform3D t){ var b=t.Basis; return new[]{b.X.X,b.X.Y,b.X.Z,b.Y.X,b.Y.Y,b.Y.Z,b.Z.X,b.Z.Y,b.Z.Z,t.Origin.X,t.Origin.Y,t.Origin.Z}.Select(x=>MathF.Round(x,4)).ToArray(); } static Transform3D T12(float[] q)=>new(new Vector3(q[0],q[1],q[2]),new(q[3],q[4],q[5]),new(q[6],q[7],q[8]),new(q[9],q[10],q[11]));
	string ZapisZaop(){ if(ZaopP is not Zaopatrzenie z) return Zaop.Zapis(); var j=z.Zapis(); if(j!=null&&j.Length>2) return j; var o=new ZaopS{Kosz=z.Kosz,Worek=z.Worek_};
		foreach(Produkt p in z.Produkty) if(p.Pojemnik==null) o.P.Add(new(){R=p.Rodzaj,M=p.Marka,I=p.Ilosc,T=T12(p.Cialo.GlobalTransform)});
		foreach(Karton k in z.Kartony) if(!k.Trzymana||k.Kto==G.Postac||k.Kto==As?.P) o.K.Add(new(){T=T12(k.Cialo.GlobalTransform),M=k.Mebel,O=k.Otwarty,Z=k.Zlozony,C=k.Rozpakowany?k.WSrodku.Select(q=>$"{q.Rodzaj}/{q.Marka}/1").ToList():k.Zawartosc.Select(q=>$"{q.rodzaj}/{q.marka}/{q.ile}").ToList()});
		return JsonSerializer.Serialize(o,U.Js); }
	void WczytajZaop(string js){ if(ZaopP is not Zaopatrzenie z){ Zaop.Wczytaj(js); return; } if(!js.Contains("\"P\":")){ z.Wczytaj(js); return; } var o=JsonSerializer.Deserialize<ZaopS>(js,U.Js);
		foreach(var q in o.P){ var p=z.NowyProdukt(q.R,q.M,Transform3D.Identity,q.I); Transform3D T; if(q.T.Length<12){ if(Rb.WolnySlot(q.R,Tf(q.T).Origin,.12f) is Slot s&&p.Miesci(s)){ p.Ustaw(s); continue; } var b=p.Pion(q.T[3]); T=new(b,new Vector3(q.T[0],q.T[1]+p.Spod(b)+.004f,q.T[2])); } else T=T12(q.T); p.Odloz(T); }
		foreach(var q in o.K){ var k=(Karton)KartonTu(q.C.Select(c=>c.Split('/')).Select(c=>(c[0],c[1],int.Parse(c[2]))).GroupBy(c=>(c.Item1,c.Item2)).Select(g=>(g.Key.Item1,g.Key.Item2,g.Sum(c=>c.Item3))),q.M,q.T.Length<12?Tf(q.T):default); if(q.O&&!q.Z&&q.M==null){ k.Rozpakuj(z); k.OdrazuOtwarty(0); } if(q.Z) k.OdrazuOtwarty(1); if(q.T.Length>=12){ var t=T12(q.T); if(!q.Z&&t.Origin.Y<.6f){ var b=k.Pion(K.Kat(t.Basis.X)); t=new(b,t.Origin with{Y=k.W.Y/2+.003f}); } k.Odloz(t); if(k.Otwarty&&!k.Pusty){ k.Cialo.GlobalTransform=t; k.Odswiez(); } } }
		if(o.Kosz>=0) z.UstawKosz(o.Kosz,o.Worek); }
	/// Nowa gra: w salonie stoi troche napoczetych opakowan
	void PoczatekZaop(){ if(!Rb.Meble.Any(m=>m.Id=="polka_2")) foreach(var x in new[]{4.76f,5.06f,5.36f}){ var T=Rb.Przyciagnij("polka_mala",new(new Basis(Vector3.Up,MathF.PI/2),new(x,0,2.589f))); if(Rb.Blad("polka_mala",T)==null){ Rb.Postaw("polka_mala",T,"polka_2"); break; } } foreach(var (r,il) in new[]{("szampon",.6f),("spray",.6f),("waciki",.5f),("smakolyki",.5f),("reczniki",1f)}) if(Rb.WolnySlot(r,PozG) is Slot s) ZaopP.NaPolke(r,"zwykla",s,il); else ZaopP.NowyProdukt(r,"zwykla",Transform3D.Identity,il).Odloz(new(Basis.Identity,PStol+Vector3.Up*.3f)); }
	/// Karton stojacy na podlodze: T to srodek dna
	public IKarton KartonTu(IEnumerable<(string,string,int)> co,string mebel,Transform3D T){ var k=Zaop.NowyKarton(co,mebel,T); if(k is Karton q){ q.Odloz(NaDnie(q,T)); } return k; } public static Transform3D NaDnie(IKarton k,Transform3D T)=>k is Karton q?new(q.Pion(K.Kat(T.Basis.X)),T.Origin+Vector3.Up*(q.W.Y/2+.003f)):T;
	/// Ruchome pojemniki czesci D staja w miejscu kontenera przed salonem
	void UstawKontener(){ if(ZaopP==null||Sal is not Salon s) return; ZaopP.Ustaw("smieci",Sal.Punkt("kontener")); ZaopP.Ustaw("papier",Sal.Punkt("kontener_papier")); s.UkryjKontener(); }
}
