// Pojedyncza ruchoma rzecz: cialo fizyczne, wyglad, chwyt, praca (ostrza, pompka, spust), kabel
using Godot; using System; using System.Collections.Generic; using System.Linq; using System.Text.Json;
namespace Groomer;
public enum ChwytR{Wzdluz,Piesc,Oburacz}
public class Rzecz:IRzecz{
	internal readonly Rzeczy Z; public string Id{get;} public string Nazwa{get;protected set;} public string Rodzaj{get;set;} public Narz Narz{get;} public RigidBody3D Cialo{get;} public float Masa{get;protected set;}
	public ChwytR Chwyt; public Vector3 Gora=Vector3.Up; public Vector3[] Rece; public Vector3 ChwytL; /*miejsce chwytu na rzeczy (wzdluz)*/ public Vector3 CzubekL,KierL=Vector3.Right; public Vector3? KoniecL; public Aabb Ram; public bool Wisi; public float Gr=.014f;
	public Node3D Wyg; readonly List<GeometryInstance3D> siatki=new(); readonly Dictionary<string,(Node3D w,Vector3 p,Vector3 os)> cz=new(); Node3D rozl,zloz; internal Lina Lina;
	public ICzlowiek Kto{get;private set;} public Strona Str{get;private set;} public bool Trzymana=>Kto!=null; public int Slot=-1; /*0..6 = na pasie*/ internal Transform3D dom; public Transform3D Dom=>Slot>=0&&Z.SlotPasa!=null?Z.SlotPasa(Slot,this):dom; public bool NaMiejscu=>Slot>=0||!Trzymana&&Cialo.GlobalPosition.DistanceTo(dom.Origin)<.12f;
	public float Ilosc{get;set;}=1; public bool Wl{get;private set;} float a,t; Transform3D rel; float relT=1,relC=.32f,relO; /*zwloka, zanim rzecz ulozy sie w dloni*/ bool zamien; internal bool Sterowana; internal Transform3D? Zadana; internal Vector3 vPop; public float Dl=>Ram.Size.X;
	/// Miejsce na polce (slot mebla), ktore rzecz zajmuje; jedzie razem z meblem
	public Groomer.Slot Miej{get;internal set;} Transform3D relM; internal bool bezDomu; /*nie ma stalego miejsca*/ internal Rzecz Pojemnik; /*karton, w ktorym lezy*/ internal Transform3D relP;
	internal virtual void Odswiez(){} public virtual Basis NaPolce(Basis slot)=>slot.Orthonormalized()*(Gora.Y>.9f?Basis.Identity:new Basis(Vector3.Right,MathF.PI/2));
	/// Polozenie rzeczy stojacej w slocie
	public Transform3D WSlocie(Groomer.Slot s){ var T=s.Gdzie(); var b=NaPolce(T.Basis); var c=b*Ram.GetCenter(); return new(b,T.Origin+Vector3.Up*(Spod(b)+.001f)-new Vector3(c.X,0,c.Z)); }
	public bool Miesci(Groomer.Slot s){ var b=NaPolce(Basis.Identity); var a=Vector3.Zero; for(int i=0;i<8;i++) for(int k=0;k<3;k++) a[k]=MathF.Max(a[k],MathF.Abs((b*(Ram.GetEndpoint(i)-Ram.GetCenter()))[k])*2); if(Foto.Arg("dbg")=="3") GD.Print($"miesci {Id} {a} {s.Miejsce} {a.Y<s.Miejsce.Y+.012f} {a.Z<s.Miejsce.Z+.056f} {a.X<s.Miejsce.X+.13f} {Trzymana} {rozl!=null}"); return a.Y<s.Miejsce.Y+.012f&&a.Z<s.Miejsce.Z+.066f&&a.X<s.Miejsce.X+.13f; }
	internal void Ustaw(Groomer.Slot s){ Odczep(); Miej=s; s.Zajety=this; var T=WSlocie(s); relM=s.Gdzie().AffineInverse()*T; Cialo.GlobalTransform=T; Cialo.Freeze=true; Z.aktywne.Remove(this); if(!Z.naMeblach.Contains(this)) Z.naMeblach.Add(this); if(bezDomu) dom=T; }
	internal void Odczep(){ if(Miej!=null){ if(Miej.Zajety==this) Miej.Zajety=null; Miej=null; } Z.naMeblach.Remove(this); }
	/// Rzecz stojaca w slocie jedzie za meblem (przesuwanie w trybie urzadzania)
	internal void ZaMeblem(){ if(Miej==null) return; var T=Miej.Gdzie()*relM; if(T.Origin.DistanceSquaredTo(Cialo.GlobalPosition)<1e-9f&&T.Basis.X.Dot(Cialo.GlobalBasis.X)>.999999f) return; Cialo.GlobalTransform=T.Orthonormalized(); if(bezDomu||dom.Origin.DistanceTo(T.Origin)<1) dom=T; }
	public bool Reczna=>Chwyt!=ChwytR.Oburacz||Narz==Narz.Recznik;
	static readonly Dictionary<Narz,float> GRUB=new(){[Narz.Szczotka]=.012f,[Narz.Maszynka]=.019f,[Narz.Nozyczki]=.004f,[Narz.Suszarka]=.017f,[Narz.Obcinacz]=.012f,[Narz.Prysznic]=.013f,[Narz.Miotla]=.012f};
	internal Rzecz(Rzeczy z,string id,string nazwa,Narz n,float masa,Node3D wyg,IEnumerable<CollisionShape3D> kol,Transform3D dom_){ Z=z; Id=id; Nazwa=nazwa; Narz=n; Masa=masa; Wyg=wyg; dom=dom_.Orthonormalized(); Gr=GRUB.GetValueOrDefault(n,.02f); if(n==Narz.Szampon||n==Narz.Spray) Gr=.033f;
		Cialo=new RigidBody3D{Name=id,Mass=Math.Max(.03f,masa),CollisionLayer=Warstwa.Rzeczy|(masa>2.8f?Rzeczy.Ciezkie:0),CollisionMask=Warstwa.Swiat|Warstwa.Rzeczy|Warstwa.Ludzie,Freeze=true,FreezeMode=RigidBody3D.FreezeModeEnum.Static,ContinuousCd=masa<.2f,PhysicsMaterialOverride=new PhysicsMaterial{Friction=.62f,Bounce=.12f},LinearDamp=.08f,AngularDamp=.6f};
		foreach(var k in kol) Cialo.AddChild(k); Cialo.AddChild(wyg); z.Wezel.AddChild(Cialo); Cialo.GlobalTransform=dom; Zbierz(wyg); }
	internal void OdswiezSiatki()=>Siatki_(); protected void Siatki_(){ siatki.Clear(); Zbierz(Wyg); } void Zbierz(Node n){ if(n is GeometryInstance3D g) siatki.Add(g); foreach(var c in n.GetChildren()) Zbierz(c); }
	internal void Czesci(Dictionary<string,(Vector3 p,Vector3 os)> o){ foreach(var c in Wyg.GetChildren().OfType<Node3D>()) if(c.Name!="k") cz[c.Name]=(c,c.Position,o.TryGetValue(c.Name,out var q)?q.os:Vector3.Up); }
	internal void Tkanina(Node3D zl,Node3D ro){ zloz=zl; rozl=ro; Zbierz(ro); rozl.Visible=false; }
	public void Podswietl(float m){ if(!GodotObject.IsInstanceValid(Cialo)) return; foreach(var s in siatki){ s.MaterialOverlay=m>.01f?Rzeczy.MatPodsw:null; if(m>.01f) s.SetInstanceShaderParameter("moc",m); } }
	/// Ideal ulozenia rzeczy wzgledem dloni (uklad Dlon) dla danej reki
	public Transform3D WDloni(Strona s){ var b=Basis.Identity; if(Chwyt==ChwytR.Piesc&&s==Strona.Lewa) b=new Basis(Vector3.Right,MathF.PI); if(Chwyt==ChwytR.Oburacz&&Rece!=null&&rozl==null){ return UchwytOb(s,Vector3.Right).AffineInverse(); } return new(b,-(b*ChwytL)); }
	/// Uchwyt dloni w ukladzie rzeczy dla rzeczy oburacz; przod = kierunek od osoby (uklad rzeczy, poziomy)
	public Transform3D UchwytOb(Strona s,Vector3 przod){ var bok=przod.Cross(Gora).Normalized()*(s==Strona.Prawa?1:-1); var c=(Rece[0]+Rece[1])*.5f; var d=Rece[1]-Rece[0]; var p=MathF.Abs(d.Dot(bok))>d.Length()*.7f?(d.Dot(bok)>0?Rece[1]:Rece[0]):PunktBoku(c,bok); if(Rodzaj=="poducha"||Id.StartsWith("poducha")) p+=Gora*.03f-przod*(MathF.Abs(Ram.Size.Dot(przod.Abs()))*.30f); var y=(bok*.75f-Gora*.66f).Normalized(); return new(new Basis(przod,y,przod.Cross(y)).Orthonormalized(),p); }
	Vector3 PunktBoku(Vector3 c,Vector3 bok){ var h=Ram.Size*.5f; var r=Ram.GetCenter(); float t=1e9f; for(int i=0;i<3;i++) if(MathF.Abs(bok[i])>1e-3f) t=MathF.Min(t,h[i]/MathF.Abs(bok[i])); var q=r+bok*t; return q-Gora*(q.Dot(Gora)-c.Dot(Gora)); }
	/// Naturalny chwyt w swiecie przy siegnieciu z kierunku 'ku' (od barku do rzeczy)
	public virtual Transform3D UchwytSwiat(Strona s,Vector3 ku){ var T=Cialo.GlobalTransform; var up=Vector3.Up; var kh=(ku with{Y=0}).Normalized(); var bok=kh.Cross(up)*(s==Strona.Prawa?1:-1); if(rozl!=null&&zloz.Visible){ var o=T*Ram.GetCenter(); var y0=(up*.9f-kh*.25f).Normalized(); return new(Rama(kh,y0),o+up*(Ram.Size.Y*.5f+.012f)-kh*MathF.Min(.10f,MathF.Min(Ram.Size.X,Ram.Size.Z)*.32f)); }
		if(Chwyt==ChwytR.Oburacz){ var pl=(T.Basis.Inverse()*kh); pl=(pl-Gora*pl.Dot(Gora)).Normalized(); return T*UchwytOb(s,pl); }
		if(Pojemnik!=null){ var gs=T*(Ram.GetCenter()+Gora*(MathF.Abs(Ram.Size.Dot(Gora))*.5f-.030f)); return new(Rama(Vector3.Down*.93f+kh*.32f,-kh*.8f+up*.4f),gs); } if(Chwyt==ChwytR.Piesc){ var os=T.Basis*Gora; if(os.Y>.5f){ var x=(kh-os*kh.Dot(os)).Normalized(); return new(Rama(x,bok),T.Origin); } }
		var X=T.Basis.X; var chX=(kh*.8f+up*.5f); if(Chwyt==ChwytR.Wzdluz&&X.Dot(chX)<-.35f) X=-X; if(Chwyt==ChwytR.Piesc) X=(T.Basis*Gora).Cross(up).LengthSquared()<.05f?kh:X.Dot(chX)<0?-X:X; var yz=(up*.75f-kh*.45f+bok*.25f); return new(Rama(X,yz),T*ChwytL); }
	static Basis Rama(Vector3 x,Vector3 y){ x=x.Normalized(); y=y-x*y.Dot(x); if(y.LengthSquared()<1e-4f) y=MathF.Abs(x.Y)<.9f?Vector3.Up-x*x.Y:Vector3.Right-x*x.X; y=y.Normalized(); return new Basis(x,y,x.Cross(y)); }
	public static Basis Rm(Vector3 x,Vector3 y)=>Rama(x,y);
	/// Przyczepienie do dloni; w dloni plynnie uklada sie do wlasciwego chwytu
	public void Wez(ICzlowiek kto,Strona s){ if(Kto==kto&&Str==s) return; Odczep(); if(Pojemnik is Karton ka){ Pojemnik=null; ka.Zabrane(this); relO=.55f; } Z.Odmroz(Cialo.GlobalPosition,Ram.Size.Length()*.5f+.06f,this); Kto=kto; Str=s; Slot=-1; Cialo.Freeze=true; Cialo.CollisionLayer=0; Cialo.CollisionMask=0; Cialo.LinearVelocity=Cialo.AngularVelocity=Vector3.Zero; Rozloz(true); var h=kto.Dlon(s).Orthonormalized(); rel=h.AffineInverse()*Cialo.GlobalTransform.Orthonormalized(); relT=0; relC=.30f+MathF.Min(.35f,(rel.Origin-WDloni(s).Origin).Length()*.7f); Cialo.Visible=true; Z.trzym.Add(this); Podswietl(0); if(kto is Czlowiek c) c.Grubosc(s,Gr); kto.Zacisk(s,Chwyt==ChwytR.Oburacz&&rozl==null?.25f:Narz==Narz.Recznik?.15f:.72f); }
	void Rozloz(bool w){ if(rozl==null) return; rozl.Visible=w; zloz.Visible=!w; }
	void Pusc(){ if(Kto!=null){ if(Kto is Czlowiek c) c.Grubosc(Str,0); Kto.Zacisk(Str,.3f); } Kto=null; Zadana=null; Z.trzym.Remove(this); Wlacz(false); Cialo.CollisionLayer=Warstwa.Rzeczy|(Masa>2.8f?Rzeczy.Ciezkie:0); Cialo.CollisionMask=Warstwa.Swiat|Warstwa.Rzeczy|Warstwa.Ludzie; }
	public void Odloz(Transform3D? gdzie=null){ Pusc(); Rozloz(false); if(gdzie is Transform3D g){ Cialo.GlobalTransform=g.Orthonormalized(); if(Z.SlotW(this,g) is Groomer.Slot sl){ Ustaw(sl); return; } if(bezDomu) dom=g.Orthonormalized(); if(!bezDomu&&Slot<0&&g.Origin.DistanceTo(dom.Origin)<.02f&&g.Basis.X.Dot(dom.Basis.X)>.98f){ Cialo.GlobalTransform=dom; Cialo.Freeze=true; Z.aktywne.Remove(this); return; } } Ozyw(); }
	public void Rzuc(Vector3 v){ Pusc(); Rozloz(false); Ozyw(); Cialo.LinearVelocity=v; Cialo.AngularVelocity=new(K.Losuj(-3,3),K.Losuj(-3,3),K.Losuj(-5,1)); }
	internal void Ozyw(){ if(Pojemnik!=null||this is Karton{Otwarty:true,Pusty:false}) return; if(Miej!=null) Odczep(); Cialo.Freeze=false; Cialo.Sleeping=false; vPop=Vector3.Zero; if(!Z.aktywne.Contains(this)) Z.aktywne.Add(this); }
	internal void NaPas(int i){ Pusc(); Slot=i; Cialo.Freeze=true; Cialo.CollisionLayer=0; Cialo.CollisionMask=0; Z.aktywne.Remove(this); }
	public void Wlacz(bool w){ Wl=w; if(w&&a<.01f) t=0; }
	public Vector3 Czubek=>Cialo.GlobalTransform*CzubekL; public Vector3 Kierunek=>(Cialo.GlobalBasis*KierL).Normalized();
	public bool Ma(string czesc)=>cz.ContainsKey(czesc); void Ob(string n,float k){ if(cz.TryGetValue(n,out var c)) c.w.Basis=new Basis(c.os.Normalized(),k); } void Prz(string n,Vector3 d){ if(cz.TryGetValue(n,out var c)) c.w.Position=c.p+d; }
	/// Po Krok() wszystkich osob: polozenie w dloni i ruch czesci
	List<GeometryInstance3D> plyny; float plPop=-9,plIl=-1; Vector3 plG; protected void Poziom(){ plyny??=siatki.FindAll(g=>g.MaterialOverride is ShaderMaterial m&&m.Shader==Materialy.Sh("plyn")); if(plyny.Count==0) return; var B=Cialo.GlobalBasis; if(plIl==Ilosc&&Cialo.Freeze&&Cialo.GlobalPosition==plG&&!Trzymana) return; plIl=Ilosc; plG=Cialo.GlobalPosition; float a=1e9f,b=-1e9f; for(int i=0;i<8;i++){ float y=(B*Ram.GetEndpoint(i)).Y; a=MathF.Min(a,y); b=MathF.Max(b,y); } float h=Cialo.GlobalPosition.Y+a+(b-a)*(.02f+.60f*Ilosc); if(MathF.Abs(h-plPop)<2e-4f) return; plPop=h; foreach(var g in plyny) g.SetInstanceShaderParameter("poziom",h); }
	internal Quaternion? CelQ; Quaternion? dlQ; internal void KrokT(float dt){ if(Narz is Narz.Spray or Narz.Szampon) Poziom(); if(Kto!=null){ Transform3D T; if(Sterowana&&Zadana is Transform3D q) T=q; else { var h=Kto.Dlon(Str).Orthonormalized(); var id=WDloni(Str); if(relO>0) relO-=dt; else relT=MathF.Min(1,relT+dt/relC); T=h*(relT<1?rel.InterpolateWith(id,K.Gl(0,1,relT)):id); if(WisiZDloni(h,dt,out var Tw)) T=relT<1?T.InterpolateWith(Tw,K.Gl(0,1,relT)):Tw; }
			// dlugi kij: przy szybkim przelozeniu nadgarstka dlon obraca sie na trzonku, a koniec nie przeskakuje
			if(Dl>.6f&&!Sterowana&&this is not Platforma){ var q1=T.Basis.Orthonormalized().GetRotationQuaternion().Normalized(); if(CelQ is Quaternion cq){ /*kij idzie tak, jak prowadza go obie rece, a dlon obejmuje trzonek*/ var g=T*ChwytL; q1=q1.Slerp(cq,K.Gl(0,1,relT)).Normalized(); var B=new Basis(q1); T=new(B,g-B*ChwytL); } if(dlQ is Quaternion q0){ float a=q0.AngleTo(q1),m=4.2f*dt; if(a>m){ var g=T*ChwytL; q1=q0.Slerp(q1,m/a).Normalized(); var B=new Basis(q1); T=new(B,g-B*ChwytL); } } dlQ=q1; } else dlQ=null;
			Cialo.GlobalTransform=T; }
		else { dlQ=null; if(Slot>=0) Cialo.GlobalTransform=Dom; } bool r=Wl||a>.004f; if(!r) return; a=K.Ku(a,Wl?1:0,14,dt); t+=dt; if(!Wl&&a<=.004f) a=0;
		switch(Narz){ case Narz.Maszynka: Prz("ostrze",new(0,0,MathF.Sin(t*220)*.0014f*a)); Prz("wlacznik",new(.006f*a,0,0)); if(Wl) Wyg.Position=new(0,MathF.Sin(t*270)*.00012f,MathF.Sin(t*310)*.00012f); break;
			case Narz.Nozyczki: { float k=.05f+a*.17f*(.5f+.5f*MathF.Cos(t*15)); Ob("a",-k); Ob("b",k); break; } case Narz.Obcinacz: { float k=.17f-.155f*a*(.5f-.5f*MathF.Cos(MathF.Min(t*7,MathF.PI*1.0f))); if(cz.Count>0&&!Id.StartsWith("pas")) k-=.17f; Ob("a",-k); Ob("b",k); break; }
			case Narz.Suszarka: Prz("wlacznik",new(0,0,-.0035f*a)); if(Wl) Wyg.Position=new(MathF.Sin(t*190)*.0001f,MathF.Sin(t*170)*.0001f,0); break; case Narz.Szampon: Prz("pompka",new(0,0,.012f*a*(.55f+.45f*MathF.Sin(t*7)))); break; case Narz.Spray: Ob("spust",-.30f*a*(.55f+.45f*MathF.Sin(t*11))); break; } }
	protected virtual bool WisiZDloni(Transform3D h,float dt,out Transform3D T){ T=default; return false; } internal bool doKosza; internal float wPoj;
	public float Faza=>t; public float Moc=>a;
	/// Otwieranie pokrywy (kosz, sloiki) 0..1
	public void Pokrywa(float k){ Ob("pokrywa",-1.2f*k); Prz("pokrywka",Gora*.05f*k); }
	public Node3D Widmo(){ var n=(Node3D)(zloz??Wyg).Duplicate(); void U(Node q){ if(q is GeometryInstance3D g){ g.MaterialOverride=Rzeczy.MatWidmo; g.MaterialOverlay=null; g.CastShadow=GeometryInstance3D.ShadowCastingSetting.Off; } foreach(var c in q.GetChildren()) U(c); } U(n); n.TopLevel=true; return n; }
	/// Najnizszy punkt bryly przy obrocie b (ile podniesc srodek nad powierzchnie)
	public float Spod(Basis b){ float m=1e9f; for(int i=0;i<8;i++) m=MathF.Min(m,(b*Ram.GetEndpoint(i)).Y); return -m; }
	/// Obrot przy odkladaniu na plaszczyzne
	public virtual Basis Lezy(float kat)=>Pion(kat);
	public Basis Pion(float kat){ var g=Gora; var b=new Basis(Vector3.Up,kat); return g.Y>.9f?b:b*new Basis(Vector3.Right,MathF.PI/2); }
}
