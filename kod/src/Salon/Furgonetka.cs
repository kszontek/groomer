// Furgonetka kurierska (podjazd, drzwi paki, odjazd) i kontener na smieci przed salonem
using Godot; using System; using System.Collections.Generic; using System.Linq;
namespace Groomer;
public enum EtapAuta{Brak,Czeka,Jedzie,Staje,Otwarte,Zamyka,Odjezdza}
public partial class Salon:IFurgonetka{
	// staje przy krawezniku, przodem w strone +z; pas ruchu x=13,8; wjazd i wyjazd za panorama na koncach ulicy
	const float AX=13.42f,AZ=4.4f,PAS=13.8f,WJAZD=-54,WYJAZD=52; AnimatableBody3D fur; Node3D nad; readonly List<Node3D> furK=new(); Node3D furL,furP; SpotLight3D furS; float fZ,fV,fD,fT,fPoch,fPV; bool fOdj; public EtapAuta Auto{get;private set;}
	static Transform3D FurT(float z,float x=AX,float skret=0)=>new(new Basis(Vector3.Up,-MathF.PI/2+skret),new(x,-.138f,z));
	void Furgonetka(){ var w=wzZ["_furgon"]; fur=new AnimatableBody3D{Name="Furgonetka",CollisionLayer=Warstwa.Swiat,CollisionMask=0,SyncToPhysics=false}; nad=new Node3D{Name="nadwozie"}; fur.AddChild(nad); nad.AddChild(new MeshInstance3D{Mesh=w.Siatka}); foreach(var (cz,s) in w.Czesci){ var o=new Node3D{Name=cz,Position=w.Osie.GetValueOrDefault(cz)}; o.AddChild(new MeshInstance3D{Mesh=s,Position=-o.Position}); if(cz.StartsWith("kolo")){ furK.Add(o); fur.AddChild(o); } else { nad.AddChild(o); if(cz=="drzwiL") furL=o; else furP=o; } }
		foreach(var (a,b) in w.Kol) fur.AddChild(new CollisionShape3D{Shape=new BoxShape3D{Size=b-a},Position=(a+b)/2}); var mc=new ShaderMaterial{Shader=MatSalon.Sh("cien")}; mc.SetShaderParameter("plama",true); mc.SetShaderParameter("moc",.85f); fur.AddChild(new MeshInstance3D{Mesh=new PlaneMesh{Size=new(6.2f,2.7f)},Position=new(0,.006f,0),MaterialOverride=mc,CastShadow=GeometryInstance3D.ShadowCastingSetting.Off});
		furS=new SpotLight3D{Position=new(2.9f,.95f,0),RotationDegrees=new(-9,-90,0),SpotAngle=38,SpotRange=15,LightColor=new(1,.93f,.8f),ShadowEnabled=false,LightSpecular=.2f}; nad.AddChild(furS); AddChild(fur); FurWidac(false); }
	void FurWidac(bool w){ fur.Visible=w; fur.ProcessMode=w?ProcessModeEnum.Inherit:ProcessModeEnum.Disabled; if(!w) fur.GlobalTransform=FurT(-200); }
	/// Wjezdza zza konca ulicy, staje przed drzwiami i otwiera pake (ok. 11 s)
	public void Podjedz(){ fOdj=false; if(Auto is EtapAuta.Brak) Auto=EtapAuta.Czeka; else if(Auto==EtapAuta.Zamyka) Auto=EtapAuta.Staje; else if(Auto==EtapAuta.Odjezdza) fPow=true; } bool fPow;
	/// Zamyka drzwi i odjezdza; wywolane w trakcie podjazdu: zatrzyma sie i pojedzie dalej
	public void Odjedz(){ fPow=false; if(Auto==EtapAuta.Czeka) Auto=EtapAuta.Brak; else if(Auto==EtapAuta.Otwarte) Auto=EtapAuta.Zamyka; else if(Auto is EtapAuta.Jedzie or EtapAuta.Staje) fOdj=true; }
	/// Stoi z otwarta paka
	public bool Stoi=>Auto==EtapAuta.Otwarte; public float DrzwiPaki=>fD; /// Od wjazdu do otwarcia drzwi paka jest zakryta: wtedy mozna tworzyc w niej kartony
	public bool PakaZakryta=>Auto is EtapAuta.Jedzie or EtapAuta.Staje&&fD<.02f; public Node3D Fura=>fur;
	/// Gdzie staje czlowiek przy otwartej pace, +X = od auta. Y = jezdnia
	public Transform3D Tyl=>new(new Basis(Vector3.Up,MathF.PI/2),new(AX,-.138f,AZ-3.42f));
	/// Miejsca na kartony na podlodze paki (0..3), wzgledem auta: do przyczepienia do Fura, gdy jedzie; na postoju Punkt("kurier_karton")
	public static Transform3D MiejsceWAucie(int i)=>new(new Basis(Vector3.Up,MathF.PI),i<0?new(-2.28f,.614f,0):new(i%4<2?-2.28f:-1.66f,.614f+(i/4)*.46f,i%2==0?.36f:-.36f));
	/// Dlugi krok (przyspieszony czas, zaciecie) dzielony na krotkie, zeby auto nie zostawalo za zegarem gry
	void KrokFurgonetki(float dt){ dt=MathF.Min(dt,6); do{ KrokFur(MathF.Min(dt,.1f)); dt-=.1f; } while(dt>.001f); }
	void KrokFur(float dt){ if(fur==null||Auto==EtapAuta.Brak) return; float a=0;
		switch(Auto){
			case EtapAuta.Czeka: if(jedzie<0||jkier==0||jedzie>14){ Auto=EtapAuta.Jedzie; fZ=WJAZD; fV=8.6f; fD=0; fT=0; FurWidac(true); } break;
			case EtapAuta.Jedzie:{ float s=AZ-fZ,c=MathF.Min(8.8f,MathF.Sqrt(MathF.Max(0,2*2.3f*(s-.02f)))+.10f); if(jedzie>=0&&jkier==1) c=MathF.Min(c,Hamuj(jauto.C.GlobalPosition.Z-jauto.L/2-fZ-2.9f,8.8f)); c=Hamuj(Wolne(fur,2.9f),c); a=K.Ogr((c-fV)/MathF.Max(dt,.001f),-3.4f,2); fV=MathF.Max(0,fV+a*dt); fZ+=fV*dt; if(s<.03f){ fZ=AZ; fV=0; fT=0; Auto=EtapAuta.Staje; } break; }
			case EtapAuta.Staje: fT+=dt; if(fOdj){ fOdj=false; Auto=EtapAuta.Zamyka; break; } if(fT>.8f){ fD=MathF.Min(1,fD+dt/1.3f); if(fD>=1) Auto=EtapAuta.Otwarte; } break;
			case EtapAuta.Zamyka: fD=MathF.Max(0,fD-dt/1.1f); if(fD<=0){ fT+=dt; if(fT>1.9f){ Auto=EtapAuta.Odjezdza; } } break;
			case EtapAuta.Odjezdza: a=fV<9?1.9f*K.Ogr(1.3f-fV/9,.3f,1):0; { float c=Hamuj(Wolne(fur,2.9f),12); if(c<fV+a*dt) a=K.Ogr((c-fV)/MathF.Max(dt,.001f),-4.5f,0); } fV=MathF.Max(0,fV+a*dt); fZ+=fV*dt; if(fZ>WYJAZD){ Auto=EtapAuta.Brak; FurWidac(false); if(fPow){ fPow=false; Podjedz(); } return; } break; }
		if(Auto==EtapAuta.Czeka) return; if(Auto==EtapAuta.Otwarte) fT=0;
		float X(float z)=>z<AZ?Mathf.Lerp(AX,PAS,K.Gl(AZ-3,AZ-19,z)):Mathf.Lerp(AX,PAS,K.Gl(AZ+1.5f,AZ+15,z)); float x=X(fZ),sk=fV>.01f?MathF.Atan((X(fZ+.6f)-x)/.6f):0; fur.GlobalTransform=FurT(fZ,x,sk);
		fPV+=(-a*.011f*60-fPoch*60-fPV*7)*dt; fPoch+=fPV*dt; nad.Transform=new(new Basis(Vector3.Back,K.Ogr(-fPoch*-1,-.03f,.03f)),new(0,fV>.2f?.004f*MathF.Sin(fZ*2.3f):0,0)); foreach(var k in furK) k.RotateObjectLocal(Vector3.Back,-fV*dt/.345f);
		float e=fD*fD*(3-2*fD); furL.Rotation=new(0,-1.78f*e,0); furP.Rotation=new(0,1.78f*K.Ogr(e*1.15f-.15f,0,1),0);
		void Sw(string n,float v){ if(mzN.TryGetValue(n,out var m)) m.SetShaderParameter("swieci",v); } bool post=Auto is EtapAuta.Staje or EtapAuta.Otwarte or EtapAuta.Zamyka; float mig=Time.GetTicksMsec()%720<390?1:0; Sw("lampa_t",wiecz*1.2f+(a<-.4f||Auto==EtapAuta.Staje&&fT<.6f?5:0)); Sw("kierunek",post||Auto==EtapAuta.Jedzie&&AZ-fZ<22||Auto==EtapAuta.Odjezdza&&fZ<AZ+9?mig*2.6f:0); Sw("soczewka",.15f+wiecz*(post?2:9)); furS.Visible=wiecz>.05f&&!post; furS.LightEnergy=wiecz*5; }
	// ---- kontener na smieci. Gdy czesc D postawi wlasne pojemniki (wezly poj_*), ten znika
	StaticBody3D kon; Node3D konK; float konX,konS=1f; int konN; public float Klapa{get=>konC;set=>konC=K.Ogr(value,0,1);} float konC; public float KlapaStan=>konX; public Node3D KontenerWezel=>kon!=null&&kon.Visible?kon:null;
	static readonly Rect2 KONR=new(8.93f,7.36f,1.02f,1.38f),PAPR=new(8.93f,8.66f,1.02f,1.28f);
	void Kontener(){ var w=wzZ["_kontener"]; kon=new StaticBody3D{Name="Kontener",CollisionLayer=Warstwa.Swiat,CollisionMask=0}; kon.AddChild(new MeshInstance3D{Mesh=w.Siatka}); foreach(var (cz,s) in w.Czesci){ konK=new Node3D{Name=cz,Position=w.Osie.GetValueOrDefault(cz)}; konK.AddChild(new MeshInstance3D{Mesh=s,Position=-konK.Position}); kon.AddChild(konK); } foreach(var (a,b) in w.Kol) kon.AddChild(new CollisionShape3D{Shape=new BoxShape3D{Size=b-a},Position=(a+b)/2}); AddChild(kon); kon.GlobalTransform=Punkt("kontener"); prz.Add(("kontener",KONR)); }
	public void UkryjKontener(){ if(kon==null||!kon.Visible) return; Wlacz(kon,false); prz.Add(("kontener",PAPR)); Budujsiatke(); }
	/// Pojemniki czesci D staja pod murem, w punktach kontener i kontener_papier
	void UstawPojemniki(){ if(Gra.Ja?.Zaop is not Zaopatrzenie z||z.Pojemniki.Count==0) return; konU=true; konN=9; z.Ustaw("smieci",Punkt("kontener")); z.Ustaw("papier",Punkt("kontener_papier")); UkryjKontener(); if(Foto.Arg("dbg") is not null) GD.Print("POJEMNIKI ",string.Join(" ",z.Pojemniki.Select(p=>p.Typ+p.C.GlobalPosition))); } bool konU; float konT;
	void KrokKontenera(float dt){ if(kon==null) return; if(!konU&&(konT-=dt)<0){ konT=.5f; UstawPojemniki(); } if(konN<4&&(konS-=dt)<0){ konS=2.5f; konN++; if(GetTree().Root.FindChild("poj_*",true,false)!=null){ konN=9; UkryjKontener(); } } if(MathF.Abs(konX-konC)>1e-4f){ konX=K.Ku(konX,konC,konC>konX?5:8,dt); if(MathF.Abs(konX-konC)<.001f) konX=konC; konK.Rotation=new(0,0,konX*1.08f); } }
}
