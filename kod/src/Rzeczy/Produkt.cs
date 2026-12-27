// Produkty z dostaw: 8 rodzajow x 3 marki. Plyn, patyczki, reczniki i smakolyki ubywaja naprawde (Ilosc 0..1)
using Godot; using System; using System.Collections.Generic; using System.Linq;
namespace Groomer;
public sealed class Produkt:Rzecz,IProdukt{
	public static readonly string[] Rodzaje={"szampon","odzywka","spray","waciki","smakolyki","reczniki","worki","ostrza"},Marki={"tania","zwykla","premium"};
	/// porcje w pelnym opakowaniu, masa pelna i pusta, grubosc chwytu
	static readonly Dictionary<string,(float por,float m,float m0,float gr,Narz n)> DANE=new(){["szampon"]=(8,.56f,.05f,.033f,Narz.Szampon),["odzywka"]=(8,.45f,.045f,.031f,Narz.Szampon),["spray"]=(12,.31f,.06f,.027f,Narz.Spray),["waciki"]=(24,.14f,.06f,.034f,Narz.Brak),["smakolyki"]=(30,.42f,.03f,.030f,Narz.Brak),["reczniki"]=(3,.90f,.02f,.042f,Narz.Brak),["worki"]=(15,.40f,.03f,.033f,Narz.Brak),["ostrza"]=(1,.09f,.02f,.018f,Narz.Brak)};
	public string Marka{get;} public float Pojemnosc=>DANE[Rodzaj].por; Slot IProdukt.Slot{get=>Miej;set=>Miej=value;} readonly List<Node3D> szt=new(); Node3D korp,opas; float pokaz=-1;
	public static float PorcjiW(string r)=>DANE[r].por; public static float MasaPelna(string r)=>DANE[r].m; public float Porcje=>Ilosc*Pojemnosc; public bool Pusty=>Ilosc<=.004f;
	public Produkt(Rzeczy z,string id,string rodzaj,string marka,Transform3D gdzie):this(z,id,rodzaj,marka,gdzie,Modele.Rob(rodzaj+"_"+marka)){}
	Produkt(Rzeczy z,string id,string rodzaj,string marka,Transform3D gdzie,Model m):base(z,id,"p_"+rodzaj,DANE[rodzaj].n,DANE[rodzaj].m,m.W,new[]{new CollisionShape3D{Shape=Rzeczy.Bryla(rodzaj+"_"+marka)}},gdzie){ Rodzaj=rodzaj; Marka=marka; Chwyt=ChwytR.Piesc; Gora=new(0,0,-1); CzubekL=m.Czubek; Ram=m.Ram; Gr=DANE[rodzaj].gr; var os=new Dictionary<string,(Vector3,Vector3)>(); foreach(var e in m.Cz) os[e.Key]=(e.Value.Piw,e.Value.Os); Czesci(os); for(int i=0;m.Cz.TryGetValue("tr"+i,out var c);i++) szt.Add(c.W); korp=m.Cz.GetValueOrDefault("k")?.W; if(rodzaj=="reczniki") opas=m.Cz.GetValueOrDefault("opaska")?.W; bezDomu=true;
		if(Narz==Narz.Brak) foreach(var g in m.Siatki) g.SetInstanceShaderParameter("poziom",-9f); }
	/// Wyglad zgodny z iloscia: patyczki i reczniki znikaja po sztuce (biora je dlonie), torebka chudnie
	internal override void Odswiez(){ if(Narz!=Narz.Brak) Poziom(); if(pokaz==Ilosc) return; pokaz=Ilosc; if(szt.Count>0){ int n=Mathf.CeilToInt(Ilosc*szt.Count-.001f); for(int i=0;i<szt.Count;i++) szt[i].Visible=i>=szt.Count-n; } if(Rodzaj=="smakolyki"&&Marka!="premium"&&korp!=null) korp.Scale=new(.45f+.55f*Ilosc,1,1); if(opas!=null) opas.Scale=new(1,1,.12f+.88f*MathF.Ceiling(Ilosc*3-.001f)/3); if(Rodzaj=="worki"&&korp!=null) korp.Scale=new(.35f+.65f*Ilosc,.35f+.65f*Ilosc,1); Cialo.Mass=Mathf.Max(.03f,Mathf.Lerp(DANE[Rodzaj].m0,DANE[Rodzaj].m,Ilosc)); }
	/// Zuzycie jednej lub kilku porcji; zwraca, ile naprawde bylo
	public float Zuzyj(float porcje){ float w=MathF.Min(porcje,Porcje); Ilosc=MathF.Max(0,Ilosc-w/Pojemnosc); if(Ilosc<.004f) Ilosc=0; return w; }
	/// Obrot na polce: dlugie opakowania klada sie w glab, reszta etykieta do przodu
	public override Basis NaPolce(Basis slot)=>slot.Orthonormalized()*new Basis(Vector3.Up,(Ram.Size.Y>.17f?MathF.PI/2:MathF.PI)+Skret)*new Basis(Vector3.Right,MathF.PI/2);
	/// Lekki, staly dla sztuki skret, zeby polka nie wygladala jak z matrycy
	float Skret=>((Id.Sum(c=>c*37)&255)/255f-.5f)*.16f;
	/// Nastepna sztuka na wierzchu (recznik) w swiecie: model tylko z tej czesci, srodek w poczatku
	internal (Node3D w,Transform3D T,Aabb ram)? Sztuka(){ int i=szt.FindIndex(q=>q.Visible); if(i<0) return null; var mi=szt[i].GetChildren().OfType<MeshInstance3D>().First(); var a=mi.Mesh.GetAabb(); var c=a.GetCenter(); var n=new Node3D{Name="k"}; n.AddChild(new MeshInstance3D{Mesh=mi.Mesh,Position=-c}); return (n,mi.GlobalTransform*new Transform3D(Basis.Identity,c),new Aabb(-a.Size/2,a.Size)); }
}
