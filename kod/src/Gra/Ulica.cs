// Wyjscie na ulice: chodnik przed salonem jest otwarty o kazdej porze, a dalej postac sama zwalnia i zawraca
using Godot; using System; using System.Collections.Generic; using System.Linq;
namespace Groomer;
public partial class Gra{
	public const float Kraw=11.6f,Spacer=20; Vector3 ostG; bool ostJ; float tGran; public double NaDworze; bool mowUl;
	/// Miekka granica: im dalej, tym wolniejszy krok na zewnatrz; w bok i z powrotem idzie sie normalnie
	void KrokUlicy(float dt){ var p=PozG; tGran-=dt; if(!NaZewn(p)){ ostJ=false; NaDworze=0; mowUl=false; return; } NaDworze+=dt; if(ostJ&&Plas(p,ostG)<1){ var d=p-ostG; float ox=K.Ogr((p.X-Kraw)/.45f,0,1),z=p.Z-DrzP.Z,oz=K.Ogr((MathF.Abs(z)-Spacer)/2.5f,0,1); var q=p; if(d.X>0&&ox>0) q.X=ostG.X+d.X*(1-ox); if(d.Z*z>0&&oz>0) q.Z=ostG.Z+d.Z*(1-oz); if(q!=p){ G.Postac.Poz=q; if(tGran<=0&&(ox>.6f||oz>.6f)){ tGran=14; H.Toast(U.T(ox>oz?"m_jezdnia":"m_daleko")); } } } ostG=PozG; ostJ=true;
		if(!mowUl&&NaDworze>8&&Klienci.Any(q=>q.St is StK.Lada or StK.Odbior&&q.TStoi>6&&!q.Rozm)&&As?.Obsluguje==null){ mowUl=true; G3("dzwonek",DrzP+Vector3.Up*2.1f,.8f); var cz=Klienci.First(q=>q.St is StK.Lada or StK.Odbior&&!q.Rozm); var sl=Slowa.Los("czeka_sam",cz.K.Kto,cz.K.Imie); H.Toast($"{cz.K.Im}: {(U.En?sl.e:sl.p)}"); H.Toast(U.T("m_czekaL")); } }
	/// Klient widzi groomerke przez okno, wiec czeka spokojniej; po dwoch minutach juz nie
	float TempoCierp=>NaZewn(PozG)&&NaDworze<120?.35f:1;
	/// Zwierzak zostawiony na stole siada i czeka
	void KrokCzekania(){ foreach(var z in Zw) if(z.Gdzie==Gdzie.Stol&&z.Ma==null&&z.Uzyty>10&&z.Z.Poza==PozaZw.Stoi&&Plas(z.Z.Poz,PozG)>3.2f) z.Poza=PozaZw.Siedzi; }
	/// Klaki na blacie danego stanowiska (lezace na stole albo w wannie, nie na podlodze)
	public int NaBlacie(Stanowisko s)=>blaty.GetValueOrDefault(s); readonly Dictionary<Stanowisko,int> blaty=new(); float tCz;
	/// Czystosc salonu: podloga i blaty osobno; zwierzak zapamietuje, ile cudzej siersci zastal na stole
	void KrokCzysto(float dt){ KrokWody(dt); if((tCz-=dt)>0) return; tCz=.7f; float podl; if(Kl_ is Klaki kl){ podl=NaPodlodze.Count; var l=kl.Zapis(); foreach(var s in Stanow){ var o=s.T().Origin; int n=0; foreach(var k in l) if(k[1]>.3f&&MathF.Abs(k[1]-o.Y)<.35f&&(k[0]-o.X)*(k[0]-o.X)+(k[2]-o.Z)*(k[2]-o.Z)<.9f) n++; blaty[s]=n; } } else podl=Rz.KlakiIle*.8f;
		S.Czysto=K.Ogr(100-podl*.3f-Math.Min(40,blaty.Values.Sum()*.12f),0,100); foreach(var z in Zw) if(z.Gdzie==Gdzie.Stol&&z.Zastal<0) z.Zastal=NaBlacie(St(z)) is var n&&n>25?n:0; }
}
