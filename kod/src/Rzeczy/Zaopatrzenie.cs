// Zaopatrzenie: produkty, kartony, kosz z workiem, zapis. Wszystko, co tu powstaje, jest prawdziwa rzecza w swiecie.
using Godot; using System; using System.Collections.Generic; using System.Linq; using System.Runtime.CompilerServices; using System.Text.Json;
namespace Groomer;
static class RejestrZaop{ [ModuleInitializer] internal static void R()=>Rozbudowa.Zaopatrzenie=(r,b)=>new Zaopatrzenie((Rzeczy)r,b); }
public sealed partial class Zaopatrzenie:IZaopatrzenie{
	public readonly Rzeczy Rz; public readonly IRozbudowa B; readonly List<IProdukt> pr=new(); readonly List<IKarton> ka=new(); int nr;
	public IReadOnlyList<IProdukt> Produkty=>pr; public IReadOnlyList<IKarton> Kartony=>ka; public bool TrybUrzadzania{get;set;} /// null = wolno; inaczej powod dla gracza (np. sa klienci). Ustawia czesc E
	public Func<string> MoznaUrzadzac; /// Mebel zlozony z paczki (E: zapis, samouczek)
	public Action<IMebel> ZlozonyMebel;
	public Zaopatrzenie(Rzeczy r,IRozbudowa b){ Rz=r; B=b; r.Zaop=this; r.Rozb=b; Przylacze.Oczysc(r.S); BudujKosz(); }
	public Produkt NowyProdukt(string rodzaj,string marka,Transform3D gdzie,float ilosc=1,string id=null){ if(id==null) do id="pr_"+(++nr); while(Rz.Id(id)!=null); var p=new Produkt(Rz,id,rodzaj,marka,gdzie){Ilosc=ilosc}; p.Odswiez(); Rz.Dolacz(p); pr.Add(p); return p; }
	/// Tylko na poczatek gry albo z zapisu: produkt od razu na polce
	public Produkt NaPolke(string rodzaj,string marka,Slot s,float ilosc=1){ var p=NowyProdukt(rodzaj,marka,Transform3D.Identity,ilosc); p.Ustaw(s); return p; }
	public void Usun(Rzecz x){ (x as Karton)?.Zest?.Usun(); if(x is IProdukt p) pr.Remove(p); if(x is IKarton k) ka.Remove(k); Rz.Skresl(x); }
	bool WKartonie(IProdukt p)=>ka.Any(k=>!k.Otwarty&&k.WSrodku.Contains(p));
	public float Stan(string rodzaj)=>pr.Where(p=>p.Rodzaj==rodzaj&&!WKartonie(p)).Sum(p=>p.Ilosc*p.Pojemnosc);
	public IProdukt DoUzycia(string rodzaj,Vector3 blisko){ IProdukt w=null; float b=1e9f; foreach(var p in pr){ if(p.Rodzaj!=rodzaj||p.Ilosc<=.004f||p.Trzymana||WKartonie(p)) continue; float d=p.Cialo.GlobalPosition.DistanceTo(blisko)+(p.Ilosc>.98f?.35f:0); if(d<b){ b=d; w=p; } } return w; }
	internal void Krok(float dt){ foreach(Karton k in ka) k.Odswiez(); foreach(Produkt p in pr) p.Odswiez(); KrokKosza(dt); }
	public IKarton NowyKarton(IEnumerable<(string rodzaj,string marka,int ile)> co,string mebel,Transform3D gdzie){ string id; do id="karton_"+(++nr); while(Rz.Id(id)!=null); var k=Karton.Nowy(Rz,id,co,mebel,B?.Sklep.FirstOrDefault(m=>m.Typ==mebel),gdzie); Rz.Dolacz(k); ka.Add(k); return k; }
	public float StanWKartonach(string rodzaj)=>ka.Cast<Karton>().Where(k=>!k.Otwarty).Sum(k=>k.Zawartosc.Where(z=>z.rodzaj==rodzaj).Sum(z=>z.ile*Produkt.PorcjiW(z.rodzaj)));
}
