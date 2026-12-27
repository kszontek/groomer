// ROZBUDOWA I ZAOPATRZENIE: typy wspolne dla A (pokoje, meble), D (kartony, produkty, rece), E (sklep, kurier, zapis). Opis: ROZBUDOWA.md
using Godot; using System; using System.Collections.Generic;
namespace Groomer;
public enum KatMebla{Praca,Magazyn,Klienci,Zwierzeta,Ozdoba,Swiatlo}
/// Pozycja w sklepie z meblami. Wymiar: x = szerokosc, y = wysokosc, z = glebokosc (przod mebla = +X)
public sealed class WzorMebla{ public string Typ,En,Pl,OpEn,OpPl; public int Cena; public float Masa=20; public Vector3 Wymiar; public KatMebla Kat; public bool NaScianie,Pod; /*dywan: mozna na nim stac*/ public int Sloty; public string Wymaga; /*id pokoju*/ }
public sealed class WzorPokoju{ public string Id,En,Pl,OpEn,OpPl; public int Cena,Dni=1; public string Wymaga; }
/// Miejsce na jedna rzecz na polce/blacie. Zajety ustawia ten, kto fizycznie odklada lub zabiera (D)
public sealed class Slot{ public Func<Transform3D> Gdzie; public Vector3 Miejsce; /*max wymiar rzeczy*/ public IRzecz Zajety; public string Rodzaj; /*null = dowolna*/ }
public interface IMebel{ string Id{get;} WzorMebla Wzor{get;} Node3D Wezel{get;} Transform3D Gdzie{get;} string Pokoj{get;} IReadOnlyList<Slot> Sloty{get;} bool Wbudowany{get;} /*nie do ruszenia*/ Transform3D Obsluga{get;} /*gdzie staje czlowiek*/ }
/// Czesc A
public interface IRozbudowa{
	IReadOnlyList<WzorMebla> Sklep{get;} IReadOnlyList<WzorPokoju> Pokoje{get;} IReadOnlyList<IMebel> Meble{get;}
	bool Jest(string pokoj); void Budowa(string pokoj,float postep); /*0..1 folia i surowe sciany, 1 = otwarte; wolac, gdy gracz nie patrzy (noc)*/
	string Blad(string typ,Transform3D gdzie,IMebel pomin=null); // null = mozna postawic; inaczej klucz tekstu: kolizja, przejscie, drzwi, sciana
	Transform3D Przyciagnij(string typ,Transform3D gdzie); IMebel Postaw(string typ,Transform3D gdzie,string id=null); void Przesun(IMebel m,Transform3D gdzie); void Zabierz(IMebel m);
	void Obrys(string typ,Transform3D? gdzie,bool dobrze); // null chowa
	void Wyglad(string pokoj,string sciany,string podloga); Slot WolnySlot(string rodzaj,Vector3 blisko,float zasieg=99); event Action Zmiana; // przestawiono: przelicz trasy i podpowiedzi
}
/// Czesc D. Produkt = IRzecz z polem Ilosc; Karton niesie sie oburacz
public interface IProdukt:IRzecz{ string Rodzaj{get;} /*szampon, odzywka, spray, waciki, smakolyki, reczniki, worki, ostrza*/ float Pojemnosc{get;} string Marka{get;} /*tania, zwykla, premium*/ Slot Slot{get;set;} }
public interface IKarton:IRzecz{ IReadOnlyList<(string rodzaj,string marka,int ile)> Zawartosc{get;} string Mebel{get;} /*typ mebla w paczce lub null*/ bool Otwarty{get;} bool Zlozony{get;} IReadOnlyList<IProdukt> WSrodku{get;} }
public interface IZaopatrzenie{
	IReadOnlyList<IProdukt> Produkty{get;} IReadOnlyList<IKarton> Kartony{get;}
	IKarton NowyKarton(IEnumerable<(string rodzaj,string marka,int ile)> co,string mebel,Transform3D gdzie); // tworzyc poza widokiem: w furgonetce
	float Stan(string rodzaj); // ile naprawde jest w salonie (suma, bez zamknietych kartonow osobno: StanWKartonach)
	float StanWKartonach(string rodzaj); IProdukt DoUzycia(string rodzaj,Vector3 blisko); bool TrybUrzadzania{get;set;}
	float SierscNaSzufelce{get;} float Kosz{get;} /*0..1*/ string Zapis(); void Wczytaj(string json);
}
public static class Rozbudowa{ public static Func<ISalon,IRozbudowa> Pokoje; public static Func<IRzeczy,IRozbudowa,IZaopatrzenie> Zaopatrzenie; } // rejestracja w [ModuleInitializer] czesci A i D
