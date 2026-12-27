// INTERFEJSY MIEDZY CZESCIAMI. Wszystko w ukladzie Godota (Y w gore, metry). Zmiany tylko za zgoda koordynatora (mozna DODAWAC wlasne metody w klasach).
using Godot; using System; using System.Collections.Generic; using System.Threading.Tasks;
namespace Groomer;
public enum Strona{Prawa,Lewa}
public static class Warstwa{ public const uint Swiat=1,Rzeczy=2,Ludzie=4,Zwierzeta=8,Interakcje=16; }

// ---------- A: SALON ----------
public interface ISalon{
	Node3D Wezel{get;}
	/// Punkty (stopy/srodek na powierzchni; przod = os X). Nazwy: drzwi, ulicaL, ulicaP, lada_klient0..1, lada_ja, komputer, stol, stol_ja, wanna, wanna_ja, klatka0..3, klatka0_ja..3, krzeslo0..1, kosz_smieci, lustro, miotla
	Transform3D Punkt(string nazwa);
	float Drzwi{get;set;} /*0..1 cel, plynnie*/ bool Otwarte{get;set;} /*kartka*/ void KlatkaDrzwi(int i,float cel);
	int Klatki{get;} // ile postawionych (4, po ulepszeniu 6)
	float Godzina{get;set;} // 7..20: slonce, niebo, lampy
	SubViewport Ekran{get;} // obraz monitora komputera (E rysuje do niego Control)
	bool Woda{get;set;} /*kran w wannie*/ float Temperatura{get;set;} /*0..1*/ Node3D Sluchawka{get;} // uchwyt weza przy baterii (D robi ruchoma sluchawke od tego punktu)
	void Mokro(Vector3 p,float r,float ile); // mokre plamy na podlodze/blacie (odbicia), schna same
	void Para(float ile); // skroplona para na lustrze i w powietrzu 0..1
	/// Droga po podlodze omijajaca przeszkody (punkty na y=0)
	List<Vector3> Droga(Vector3 od,Vector3 dokad); bool Wolne(Vector3 p,float r);
	void Kup(string id); // wystroj/ulepszenia widoczne w salonie: lampa_led, fotele, obrazy, klatki2, regal, rosliny
}
// ---------- B: ZWIERZETA ----------
public enum PozaZw{Stoi,Siedzi,Lezy,NaRekach,Otrzepuje}
public struct Trafienie{ public Vector3 P,N,R; public float T; public string Strefa; } // R = punkt w pozie spoczynkowej
public sealed class Strefa{ public string Nazwa; public Vector3 C,A,B,Polosie; public float DlCel; }
public interface IZwierze{
	Node3D Wezel{get;} string Gat{get;} float Masa{get;} /*kg*/ Aabb Wymiar{get;} bool Widac{get;set;}
	Vector3 Poz{get;set;} float Obr{get;set;} float ObrC{get;set;} PozaZw Poza{get;set;} void Idz(float v); void Krok(double dt); void Usun();
	float Spokoj{get;set;} /*0..1*/ Vector3? Patrz{get;set;} void Strzep(float s); void Glos(string co); // "szczek","miau","skomli","mruczy" -> tylko mimika; dzwiek robi E
	/// NaRekach: rece niosacego (swiat): jedna pod klatka, druga pod zadem; zwierzak uklada sie na nich
	void Trzymaj(Transform3D podKlatka,Transform3D podZad); (Vector3 klatka,Vector3 zad) PunktyChwytu(); // gdzie chwytac, gdy stoi
	Transform3D Obroza{get;} // do smyczy
	Trafienie? Traf(Vector3 o,Vector3 d);
	IReadOnlyList<Strefa> Strefy{get;} void PokazStrefe(Strefa s,float moc); Vector3 Swiat(Vector3 rest); // punkt spoczynkowy -> swiat
	// futro: 4 bajty na wlos: dlugosc (255=pelna), koltun, mokre, piana
	int Wlosy{get;} byte[] X{get;} float DlugoscMM(int i); Vector3 Korzen(int i); Color Kolor(int i); int NaFutrze(Vector3 rest,float r,Action<int,float> f); void OddajX();
	void Dlon(int i,Vector3 p,float r); /*i 0..3 kule rozpychajace siersc*/ void Wiatr(Vector3 p,float moc);
	List<(string lapa,Vector3 rest)> Pazury(); (Vector3 l,Vector3 p) Uszy();
}
// ---------- C: LUDZIE ----------
public enum PozaCz{Stoi,Siedzi,Kuca,Pochylona}
public interface ICzlowiek{
	Node3D Wezel{get;} string Id{get;} bool Widac{get;set;} Vector3 Poz{get;set;} float Obr{get;set;} float ObrC{get;set;} void Krok(double dt); void Usun(); // chod wynika ze zmian Poz
	PozaCz Poza{get;set;} float WysSiedziska{get;set;}
	/// Chwyt dloni w swiecie: poczatek = srodek chwytu, +X wzdluz narzedzia do przodu, +Y grzbiet dloni. null = reka luzno
	void Reka(Strona s,Transform3D? chwyt); Transform3D Dlon(Strona s); void Zacisk(Strona s,float z); // po Krok()
	Vector3? Patrz{get;set;} bool Mowi{get;set;} float Usmiech{get;set;} /*-1..1*/ Vector3 Oko{get;} void Glowa(bool widac); // 1. osoba: glowa ukryta w kamerze, widoczna w lustrze i cieniu
	float Wysilek{get;set;} // 0..1 niesienie ciezaru: postawa, oddech
}
// ---------- D: RZECZY I GRACZ ----------
public enum Narz{Brak=0,Szczotka=1,Maszynka,Nozyczki,Suszarka,Szampon,Spray,Obcinacz,Prysznic,Miotla,Recznik,Smakolyk,Wacik}
public interface IRzecz{
	string Id{get;} string Nazwa{get;} /*klucz tekstu*/ Narz Narz{get;} RigidBody3D Cialo{get;} float Masa{get;} bool Trzymana{get;} ICzlowiek Kto{get;} Transform3D Dom{get;} /*miejsce odkladania*/ bool NaMiejscu{get;}
	void Wez(ICzlowiek kto,Strona s); void Odloz(Transform3D? gdzie=null); void Rzuc(Vector3 v); void Wlacz(bool w); Vector3 Czubek{get;} /*swiat*/ Vector3 Kierunek{get;} float Ilosc{get;set;} // szampon/spray 0..1
}
public interface IRzeczy{ IReadOnlyList<IRzecz> Lista{get;} IRzecz Znajdz(Narz n,Vector3 blisko); void Krok(double dt); void Klaki(Vector3 p,Vector3 v,Color k,int n); int Zamiec(Vector3 p,float r); int KlakiIle{get;} void Czastki(string typ,Vector3 p,Vector3 v,int n); Dictionary<string,float[]> Zapis(); void Wczytaj(Dictionary<string,float[]> d); }
/// Wszystko, na co mozna spojrzec i nacisnac klawisz.
public interface IInterakcja{ Vector3 Miejsce{get;} float Zasieg{get;} string Opis{get;} /*null = nieaktywna*/ float Przytrzymaj{get;} /*s, 0 = klik*/ void Akcja(IGracz g); }
public interface IGracz{
	ICzlowiek Postac{get;} Camera3D Kamera{get;} bool Osoba1{get;set;} IRzecz WRece(Strona s); IRzecz[] Pas{get;} /*1..7*/ IZwierze Niesie{get;} IZwierze NaSmyczy{get;}
	void Podnies(IZwierze z); void Postaw(Transform3D gdzie); void Smycz(IZwierze z); /*null = odepnij*/ bool Zablokowany{get;set;} /*okno UI*/ void Krok(double dt);
	List<IInterakcja> Interakcje{get;} IInterakcja Celuje{get;} Trafienie? NaZwierzu{get;} bool Uzywa{get;} /*LPM z narzedziem*/ bool Precyzja{get;}
	Vector2? WymusCel{get;set;} // testy: celowanie bez myszy; Wcisnij: symulacja klawisza
	void Wcisnij(string akcja,bool w);
}
// ---------- E: GRA ---------- (Dzien, Klient, Asystentka, Ekonomia, Pielegnacja, HUD, Dzwiek, Zapis)
public interface IDzwiek{ void Graj(string n,Vector3? gdzie=null,float glos=1); void Petla(string n,float moc,Vector3? gdzie=null,float ton=1); }

/// Rejestr wykonan. Kazda czesc rejestruje sie w [ModuleInitializer]; brak = atrapa z Atrapy.cs
public static class Fabryka{
	public static Func<Node,Task<ISalon>> Salon; public static Func<Node,string,Task<IZwierze>> Zwierze; public static Func<Node,string,Task<ICzlowiek>> Czlowiek; public static Func<Node,ISalon,Task<IRzeczy>> Rzeczy; public static Func<Node,ISalon,IRzeczy,ICzlowiek,Task<IGracz>> Gracz; public static IDzwiek Dzwiek;
}
