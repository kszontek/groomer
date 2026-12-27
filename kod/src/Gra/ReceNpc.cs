// Rece asystentki i kuriera: te same czynnosci co u gracza (Wykonawca, czesc D), tylko ruch prowadzi komputer
using Godot; using System; using System.Collections.Generic; using System.Linq;
namespace Groomer;
public sealed partial class ReceNpc:Wykonawca{
	public ReceNpc(Node n,ISalon s,Rzeczy r,ICzlowiek p):base(s,r,p){ Name="Rece_"+p.GetHashCode(); n.AddChild(this); }
	public float Tempo_=1; protected override float OkoY=>1.55f; public bool Uwolniony=>rz(0)==null&&rz(1)==null&&!Zajety;
	/// Klatka: ruch po trasie zadania, potem rece i cialo. Poza zadaniem ruch prowadzi ten, kto kieruje osoba (PoDrodze)
	public void Krok(float d){ dt=MathF.Min(d,.05f); if(dt<=0) return; var P=Postac; Kier=K.Przod(P.Obr);
		if(trasa!=null){ trasaT+=dt; while(trasa.Count>0&&(trasa[0]-P.Poz with{Y=trasa[0].Y}).Length()<(trasa.Count==1?.03f:.12f)) trasa.RemoveAt(0); if(trasa.Count==0||trasaT>14) trasa=null; }
		Vector3 cel=default; if(trasa!=null&&!blokRuchu){ var k=trasa[0]-P.Poz; k.Y=0; float l=k.Length(); k/=l; cel=k*MathF.Min(1.3f*Tempo_,trasa.Count==1?MathF.Max(.12f,l*4):9); }
		vel=vel.Lerp(cel,1-MathF.Exp(-dt*12)); if(vel.LengthSquared()<1e-5f) vel=default; if(vel!=default&&Zajety){ var np=P.Poz+vel*dt; if(trasa==null||trasa.Count>1||S.Wolne(np,.12f)||!S.Wolne(P.Poz,.12f)) P.Poz=np; }
		if(patrzNa is Vector3 q){ var u=q-P.Poz; u.Y=0; if(u.LengthSquared()>.002f) P.ObrC=P.Obr+K.Ogr(K.Zaw(K.Kat(u)-P.Obr),-.55f,.55f); } else if(obrZadany is float oz) P.ObrC=P.Obr+K.Ogr(K.Zaw(oz-P.Obr),-.55f,.55f); else if(trasa!=null&&vel.LengthSquared()>.01f) P.ObrC=P.Obr+K.Ogr(K.Zaw(K.Kat(vel)-P.Obr),-.8f,.8f);
		KrokZadania(); if(!Zajety&&!wymPoza&&P.Poza is PozaCz.Kuca or PozaCz.Pochylona) P.Poza=PozaCz.Stoi; if(P.Poz.X>8.7f||P.Poz.Y<-.001f) P.Poz=P.Poz with{Y=Salon.WysUlicy(P.Poz)}; KrokRak(); P.Krok(dt); PoKrokuRak(); }
	/// Kurier jest wprawiony: niesie w rekach takze paczki, ktore gracz musi suwac po podlodze
	public bool WezPaczke(Rzecz x){ if(Zajety||x.Trzymana||rz(0)!=null||rz(1)!=null) return false; Zacznij(ZWez2(x)); return true; }
	/// Wypuszcza wszystko z rak tam, gdzie stoi (przerwana praca)
	public void Pusc_(){ zad=null; trasa=null; patrzNa=null; obrZadany=null; blokRuchu=wymPoza=false; for(int i=0;i<2;i++){ wym[i]=null; var x=r[i]; if(x==null) continue; if(r[0]==r[1]) r[1]=null; r[i]=null; x.Sterowana=false; x.Odloz(null); akt[i]=false; } Postac.Reka(Strona.Prawa,null); Postac.Reka(Strona.Lewa,null); Postac.Wysilek=0; }
}
