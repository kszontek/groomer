// Rozbudowa (czesc A): meble przestawialne, sloty, sprawdzanie miejsca, przyciaganie, obrys. Uklad mebla: srodek obrysu na podlodze, przod = +X, szerokosc wzdluz Z.
using Godot; using System; using System.Collections.Generic; using System.Linq; using System.Runtime.CompilerServices; using System.Text.Json;
namespace Groomer;
static class RejestrRoz{ [ModuleInitializer] internal static void R()=>Rozbudowa.Pokoje=s=>((Salon)s).Rozb; }
public sealed class MebelA:IMebel{
	internal WzorA W; internal Salon S; internal AnimatableBody3D C; internal readonly List<Slot> Sl=new(); internal Transform3D T; internal string PokId;
	public string Id{get;internal set;} public WzorMebla Wzor=>W.W; public Node3D Wezel=>C; public Transform3D Gdzie=>T; public string Pokoj=>S.PokojW(T.Origin)??"salon"; public IReadOnlyList<Slot> Sloty=>Sl; public bool Wbudowany{get;internal set;}
	/// Stopy czlowieka przed meblem, przod (os X) w strone mebla
	public Transform3D Obsluga=>new(new Basis(Vector3.Up,T.Basis.GetEuler().Y+MathF.PI),T.Origin with{Y=0}+T.Basis.X*(W.W.Wymiar.Z/2+W.Obs));
	/// Ruchome czesci o nazwie z modelu (np. drzwiczki, "d0")
	public Node3D Czesc(string n)=>C.GetNodeOrNull<Node3D>(n);
	/// Nazwany punkt mebla w swiecie (blat, wanna, siad0...); brak = srodek mebla
	public Transform3D Punkt(string n)=>W.Punkty.TryGetValue(n,out var p)?C.GlobalTransform*p:T; public bool MaPunkt(string n)=>W.Punkty.ContainsKey(n);
}
public sealed class WzorA{ public WzorMebla W; public Mesh Siatka; public float Y0,Y1,Obs; public List<(string cz,Mesh m)> Czesci=new(); public List<(Vector3 a,Vector3 b)> Kol=new(); public List<(Vector3 a,Vector3 b,float r)> Okl=new(); public List<(Vector3 p,Vector3 wym,string rodzaj)> Sloty=new(); public List<(Vector3 p,Color k,float moc,float zas)> Swiatla=new(); public Dictionary<string,Transform3D> Punkty=new(); public Dictionary<string,Vector3> Osie=new(); }
public partial class Salon:IRozbudowa{
	public IRozbudowa Rozb=>this; readonly Dictionary<string,WzorA> wzory=new(); readonly List<WzorMebla> sklep=new(); readonly List<MebelA> meble=new(); int mebNr; float mebZm=-1; bool mebOkl;
	public IReadOnlyList<WzorMebla> Sklep=>sklep; public IReadOnlyList<IMebel> Meble=>meble; public event Action Zmiana;
	static readonly Dictionary<string,ShaderMaterial> mebMat=new();
	void WczytajMeble(){ foreach(var (k,w) in WczytajWzory("meble",MatMebla)){ wzory[k]=w; if(k[0]!='_') sklep.Add(w.W); } }
	static Dictionary<string,WzorA> WczytajWzory(string plik,Func<string,JsonElement,Material> mt){ var wy=new Dictionary<string,WzorA>();
		var d=new Dane("res://dane/salon/"+plik); var mat=d.J.GetProperty("mat"); foreach(var e in d.J.GetProperty("meble").EnumerateArray()){
			string S(string k)=>e.TryGetProperty(k,out var v)&&v.ValueKind==JsonValueKind.String?v.GetString():null; float F(string k)=>e.GetProperty(k).GetSingle(); Vector3 V(JsonElement q,int i=0)=>new(q[i].GetSingle(),q[i+1].GetSingle(),q[i+2].GetSingle());
			var w=new WzorA{Y0=F("z0"),Obs=F("obs")}; w.Y1=w.Y0+F("wys"); foreach(var g in e.GetProperty("siatki").EnumerateArray().GroupBy(q=>q.GetProperty("cz").GetString())){ var m=MatSalon.Siatka(d,g.Select(q=>(q,mt(q.GetProperty("m").GetString(),mat))),plik is not ("kurier" or "auta")); if(g.Key=="") w.Siatka=m; else w.Czesci.Add((g.Key,m)); }
			foreach(var k in e.GetProperty("kol").EnumerateArray()){ var a=V(k[0]); var b=V(k[1]); w.Kol.Add((a.Min(b),a.Max(b))); } foreach(var k in e.GetProperty("okl").EnumerateArray()) w.Okl.Add((V(k[0]),V(k[1]),k[2].GetSingle())); foreach(var k in e.GetProperty("sloty").EnumerateArray()) w.Sloty.Add((V(k),V(k,3),k[6].ValueKind==JsonValueKind.String?k[6].GetString():null));
			if(e.TryGetProperty("swiatla",out var sw)) foreach(var k in sw.EnumerateArray()) w.Swiatla.Add((V(k),new Color(k[3].GetSingle(),k[4].GetSingle(),k[5].GetSingle()),k[6].GetSingle(),k[7].GetSingle()));
			if(e.TryGetProperty("punkty",out var pu)) foreach(var k in pu.EnumerateObject()) w.Punkty[k.Name]=new(new Basis(Vector3.Up,Mathf.DegToRad(k.Value[3].GetSingle())),V(k.Value)); if(e.TryGetProperty("osie",out var os)) foreach(var k in os.EnumerateObject()) w.Osie[k.Name]=V(k.Value);
			w.W=new WzorMebla{Typ=S("typ"),En=S("en"),Pl=S("pl"),OpEn=S("open"),OpPl=S("oppl"),Cena=(int)F("cena"),Masa=F("masa"),Wymiar=new(F("szer"),F("wys"),F("gl")),Kat=Enum.Parse<KatMebla>(S("kat")),NaScianie=F("sciana")>0,Pod=F("pod")>0,Sloty=w.Sloty.Count,Wymaga=S("wymaga")}; wy[w.W.Typ]=w; } return wy; }
	static ShaderMaterial MatMebla(string n,JsonElement mat){ if(mebMat.TryGetValue(n,out var m)) return m; var d=mat.GetProperty(n); if(n.StartsWith("swieci")){ m=new ShaderMaterial{Shader=MatSalon.Sh("lampa")}; MatSalon.Ustaw(m,d); m.SetShaderParameter("moc",n=="swieci_k"?new Vector3(2.1f,1.45f,.86f):n=="swieci_c"?new Vector3(7f,7.2f,7.4f):new Vector3(8f,6.1f,4.0f)); } else { var b=MatSalon.Rzecz("meb_"+n,d); m=b; m.SetShaderParameter("mebel",true); } return mebMat[n]=m; }
	// ---------- stawianie
	public IMebel Postaw(string typ,Transform3D gdzie,string id=null){ if(!wzory.TryGetValue(typ,out var w)){ GD.PushError("Rozbudowa: brak mebla "+typ); return null; }
		if(id==null) do id=typ+"_"+(++mebNr); while(meble.Any(q=>q.Id==id)); var m=new MebelA{W=w,S=this,Id=id,C=new AnimatableBody3D{Name="mebel_"+id,CollisionLayer=Warstwa.Swiat,CollisionMask=0,SyncToPhysics=false,PhysicsMaterialOverride=new(){Friction=.7f,Bounce=.05f}}};
		if(w.Siatka!=null) m.C.AddChild(new MeshInstance3D{Name="k",Mesh=w.Siatka}); foreach(var (cz,s) in w.Czesci){ var o=new Node3D{Name=cz,Position=w.Osie.GetValueOrDefault(cz)}; o.AddChild(new MeshInstance3D{Mesh=s,Position=-o.Position}); m.C.AddChild(o); }
		foreach(var (a,b) in w.Kol) m.C.AddChild(new CollisionShape3D{Shape=new BoxShape3D{Size=(b-a).Max(Vector3.One*.004f)},Position=(a+b)/2}); foreach(var (p,k,moc,zas) in w.Swiatla) m.C.AddChild(new OmniLight3D{Position=p,LightColor=k,LightEnergy=moc,OmniRange=zas,OmniAttenuation=1.2f,LightSpecular=0,LightVolumetricFogEnergy=.15f,ShadowEnabled=false});
		foreach(var (p,wym,ro) in w.Sloty){ var q=p; m.Sl.Add(new Slot{Gdzie=()=>m.C.GlobalTransform*new Transform3D(Basis.Identity,q),Miejsce=wym,Rodzaj=ro}); }
		m.C.SetMeta("mebel",id); AddChild(m.C); meble.Add(m); Ustaw(m,gdzie); return m; }
	void Ustaw(MebelA m,Transform3D t){ m.T=new(new Basis(Vector3.Up,t.Basis.GetEuler().Y),t.Origin with{Y=0}); m.C.GlobalTransform=m.T; m.PokId=PokojW(m.T.Origin)??"salon"; if(m.PokId=="salon") m.C.Visible=true; mebOkl=true; mebZm=.15f; if(m!=zalP) mebWer++; }
	/// Mozna wolac co klatke podczas suwania: trasy i zdarzenie Zmiana licza sie 0,15 s po ostatnim ruchu
	public void Przesun(IMebel m,Transform3D gdzie){ if(m is MebelA q&&!q.Wbudowany&&IsInstanceValid(q.C)) Ustaw(q,gdzie); }
	public void Zabierz(IMebel m){ if(m is MebelA q&&meble.Remove(q)){ q.C.QueueFree(); mebWer++; zalP=null; mebOkl=true; mebZm=.02f; } }
	void KrokMebli(double dt){ if(mebOkl){ mebOkl=false; okMeb.Clear(); foreach(var m in meble) foreach(var (a,b,r) in m.W.Okl) okMeb.Add(new Kaps{A=m.T*a,B=m.T*b,R=-r,Z=MathF.Min(4.2f*r,.7f)}); okZmiana=true; } if(mebZm>0&&(mebZm-=(float)dt)<=0){ mebZm=-1; Budujsiatke(); OdswiezOdbicia(); Zmiana?.Invoke(); } }
	readonly List<Kaps> okMeb=new();
	public Slot WolnySlot(string rodzaj,Vector3 blisko,float zasieg=99){ Slot w=null; float b=zasieg*zasieg; foreach(var m in meble) foreach(var s in m.Sl){ if(s.Zajety!=null||s.Rodzaj!=null&&rodzaj!=null&&s.Rodzaj!=rodzaj) continue; float d=(s.Gdzie().Origin-blisko).LengthSquared(); if(s.Rodzaj==null&&rodzaj!=null) d*=1.02f; if(d<b){ b=d; w=s; } } return w; }
	// ---------- pomieszczenia jako prostokaty podlogi (Godot x,z) i odcinki scian do przyciagania
	internal sealed class Pok{ public string Id; public Rect2 R; public List<(Vector2 a,Vector2 b,Vector2 n)> Sc=new(); /*odcinki pelnej sciany, n do srodka*/ }
	readonly List<Pok> poki=new(); IEnumerable<Pok> Otw()=>poki.Where(p=>Jest(p.Id));
	internal string PokojW(Vector3 p)=>Otw().FirstOrDefault(q=>q.R.Grow(.05f).HasPoint(new(p.X,p.Z)))?.Id;
	static readonly (string n,Rect2 r)[] STREFY={("wejscie",new(7.05f,1.02f,1.4f,1.22f)),("wanna",new(1.0f,-4.70f,1.4f,.62f)),("stol",new(1.0f,-1.08f,1.1f,.62f)),("lada",new(3.45f,.05f,.85f,1.5f)),("klatki",new(6.72f,-3.8f,.66f,4.25f)),("zaplecze",new(-2.3f,.15f,.9f,1.1f)),("lazienka",new(-2.3f,-5.2f,.85f,1.1f)),("zaplecze",new(7.05f,2.0f,1.25f,.7f))};
	static Vector2[] Rogi(Vector3 w,Transform3D t,float zapas=0){ float x=w.Z/2+zapas,z=w.X/2+zapas; Vector2 q(float a,float b){ var p=t*new Vector3(a,0,b); return new(p.X,p.Z); } return new[]{q(-x,-z),q(x,-z),q(x,z),q(-x,z)}; }
	static bool Naklada(Vector2[] a,Vector2[] b){ foreach(var p in new[]{a,b}) for(int i=0;i<2;i++){ var o=(p[i+1]-p[i]).Normalized(); float a0=a.Min(q=>q.Dot(o)),a1=a.Max(q=>q.Dot(o)),b0=b.Min(q=>q.Dot(o)),b1=b.Max(q=>q.Dot(o)); if(a1<=b0+.004f||b1<=a0+.004f) return false; } return true; }
	static Vector2[] Rogi(Rect2 r)=>new[]{r.Position,new(r.End.X,r.Position.Y),r.End,new(r.Position.X,r.End.Y)};
	static Transform3D Plasko(Transform3D t)=>new(new Basis(Vector3.Up,t.Basis.GetEuler().Y),t.Origin with{Y=0});
	public string Blad(string typ,Transform3D gdzie,IMebel pomin=null){ if(!wzory.TryGetValue(typ,out var w)) return "kolizja"; gdzie=Plasko(gdzie); var wym=w.W.Wymiar; var ro=Rogi(wym,gdzie,-.006f);
		if(!Otw().Any(p=>ro.All(q=>p.R.Grow(.012f).HasPoint(q)))) return "sciana"; if(w.W.Wymaga!=null&&!Jest(w.W.Wymaga)) return "sciana";
		if(w.W.NaScianie){ var tyl=gdzie*new Vector3(-wym.Z/2,0,0); var t2=new Vector2(tyl.X,tyl.Z); var x=new Vector2(gdzie.Basis.X.X,gdzie.Basis.X.Z); if(!Otw().SelectMany(p=>p.Sc).Any(s=>s.n.Dot(x)>.995f&&MathF.Abs((t2-s.a).Dot(s.n))<.03f&&Wzdl(s,t2,wym.X/2))) return "sciana"; }
		foreach(var (g,r,y0,y1) in bry){ if(!Czynna(g)||y1<=w.Y0+.01f||y0>=w.Y1-.01f) continue; if(w.W.Pod&&y0>.03f) continue; if(Naklada(ro,Rogi(r))) return "kolizja"; }
		foreach(var m in meble){ if(m==pomin||m.W.W.Pod||w.W.Pod||m.W.Y1<=w.Y0+.01f||m.W.Y0>=w.Y1-.01f) continue; if(Naklada(ro,Rogi(m.W.W.Wymiar,m.T))) return "kolizja"; }
		if(w.W.Pod) return null; var ss=GetWorld3D()?.DirectSpaceState; if(ss!=null){ var q=new PhysicsShapeQueryParameters3D{Shape=new BoxShape3D{Size=new(wym.Z,MathF.Max(.05f,w.Y1-w.Y0-.06f),wym.X)},Transform=gdzie*new Transform3D(Basis.Identity,new(0,(w.Y0+w.Y1)/2+.03f,0)),CollisionMask=Warstwa.Zwierzeta}; if(ss.IntersectShape(q,1).Count>0) return "kolizja"; }
		if(w.Y0<2.2f) foreach(var (n,r) in Strefy()) if(Naklada(ro,Rogi(r))&&!(w.W.NaScianie&&w.Y0>.9f&&n is not ("wejscie" or "zaplecze" or "lazienka"))) return "drzwi";
		if(w.Y0>1.7f||w.W.NaScianie&&wym.Z<.3f) return null; return Przejscia(typ,gdzie,pomin)?null:"przejscie"; }
	IEnumerable<(string n,Rect2 r)> Strefy()=>STREFY.Concat(STREFYP.Where(q=>Jest(q.p)).Select(q=>("zaplecze",q.r)));
	static bool Wzdl((Vector2 a,Vector2 b,Vector2 n) s,Vector2 p,float pol){ var o=(s.b-s.a).Normalized(); float t=(p-s.a).Dot(o); return t>=pol-.02f&&t<=(s.b-s.a).Length()-pol+.02f; }
	// przejscie 80 cm: wszystkie wazne miejsca, ktore dalo sie obejsc z promieniem 40 cm, dalej sie da
	static readonly string[] WAZNE={"drzwi","lada_ja","lada_klient0","stol_ja","wanna_ja","klatka0_ja","klatka1_ja","klatka2_ja","klatka3_ja","kosz_ja","krzeslo0"}; float[] zal; 
	readonly int[] kolej=new int[GX*GZ]; readonly byte[] przed=new byte[GX*GZ],po=new byte[GX*GZ]; float[] zal2; IMebel zalP; int zalW=-1,mebWer; List<Vector3> zalC;
	void Zasieg(float[] t,float r,byte[] b){ Array.Clear(b); int s=BliskiW(t,Kom(Punkt("drzwi").Origin+new Vector3(-.4f,0,0)),r); if(t[s]<r) return; int h=0,n=0; kolej[n++]=s; b[s]=1; while(h<n){ int k=kolej[h++],i=k%GX; if(i>0&&b[k-1]==0&&t[k-1]>=r){ b[k-1]=1; kolej[n++]=k-1; } if(i<GX-1&&b[k+1]==0&&t[k+1]>=r){ b[k+1]=1; kolej[n++]=k+1; } if(k>=GX&&b[k-GX]==0&&t[k-GX]>=r){ b[k-GX]=1; kolej[n++]=k-GX; } if(k<GX*(GZ-1)&&b[k+GX]==0&&t[k+GX]>=r){ b[k+GX]=1; kolej[n++]=k+GX; } } }
	static int BliskiW(float[] t,int k,float r){ if(t[k]>=r) return k; int b=k; float bd=1e9f; for(int j=-7;j<=7;j++) for(int i=-7;i<=7;i++){ int x=k%GX+i,y=k/GX+j; if(x<0||y<0||x>=GX||y>=GZ) continue; float d=i*i+j*j; if(d<bd&&t[y*GX+x]>=r){ bd=d; b=y*GX+x; } } return b; }
	static bool Dojscie(WzorMebla w)=>w.Kat is not (KatMebla.Ozdoba or KatMebla.Swiatlo); // do ozdob i lamp nie trzeba podchodzic od przodu
	bool Przejscia(string typ,Transform3D gdzie,IMebel pomin){ const float r=.37f; if(zal==null||zalP!=pomin||zalW!=mebWer){ zal??=new float[GX*GZ]; zal2??=new float[GX*GZ]; zalP=pomin; zalW=mebWer; Siatka(zal,pomin); Zasieg(zal,r,przed);
			zalC=WAZNE.Select(n=>Punkt(n).Origin).Concat(meble.Where(m=>m!=pomin&&!m.Wzor.Pod&&!m.Wzor.NaScianie&&Dojscie(m.Wzor)).Select(m=>m.Obsluga.Origin)).Concat(Otw().Select(p=>new Vector3(p.R.GetCenter().X,0,p.R.GetCenter().Y))).Where(p=>przed[BliskiW(zal,Kom(p),r)]>0).ToList(); }
		Buffer.BlockCopy(zal,0,zal2,0,zal.Length*4); var w=wzory[typ]; NaniesMebel(zal2,w,gdzie); Zasieg(zal2,r,po); foreach(var c in zalC) if(po[BliskiW(zal2,Kom(c),r)]==0) return false; if(!Dojscie(w.W)) return true; var ob=gdzie.Origin+gdzie.Basis.X*(w.W.Wymiar.Z/2+w.Obs); int k=BliskiW(zal2,Kom(ob),r); return po[k]>0&&Sr(k).DistanceTo(ob with{Y=0})<.55f; }
	void NaniesMebel(float[] t,WzorA w,Transform3D g){ if(w.W.Pod||w.Y0>1.75f) return; float sz=w.W.Wymiar.X,gl=w.W.Wymiar.Z,k=MathF.Abs(MathF.Sin(2*g.Basis.GetEuler().Y)); int n=k<.05f?1:Math.Max(1,(int)MathF.Ceiling(sz/.12f)),m=k<.05f?1:Math.Max(1,(int)MathF.Ceiling(gl/.12f));
		for(int i=0;i<n;i++) for(int j=0;j<m;j++){ var ro=new Vector2[4]; int q=0; foreach(var a in new[]{0,1}) foreach(var b in new[]{0,1}){ var p=g*new Vector3(-gl/2+gl*(j+a)/m,0,-sz/2+sz*(i+b)/n); ro[q++]=new(p.X,p.Z); } var c=(ro[0]+ro[3])/2; var h=n==1?new Vector2(ro.Max(v=>v.X)-ro.Min(v=>v.X),ro.Max(v=>v.Y)-ro.Min(v=>v.Y))/2:new Vector2(sz/n,gl/m)/2; Nanies(t,new Rect2(c-h,h*2)); } }
	/// Siatka 5 cm, obrot co 15 stopni (blisko kata prostego: prosty), dosuniecie plecami lub bokiem do sciany i do sasiedniego mebla. Meble scienne: najblizsza sciana.
	public Transform3D Przyciagnij(string typ,Transform3D gdzie){ if(!wzory.TryGetValue(typ,out var w)) return gdzie; gdzie=Plasko(gdzie); float gl=w.W.Wymiar.Z,sz=w.W.Wymiar.X,k=gdzie.Basis.GetEuler().Y; var p=new Vector2(gdzie.Origin.X,gdzie.Origin.Z); var sc=Otw().SelectMany(q=>q.Sc).ToList();
		Transform3D Zl(Vector2 q,float kat)=>new(new Basis(Vector3.Up,kat),new(q.X,0,q.Y)); static float KatN(Vector2 n)=>MathF.Atan2(-n.Y,n.X);
		if(w.W.NaScianie){ float bd=1e9f; var wy=gdzie; foreach(var s in sc){ var o=(s.b-s.a).Normalized(); float L=(s.b-s.a).Length(); if(L<sz) continue; float t=Mathf.Snapped((p-s.a).Dot(o),.05f); t=K.Ogr(t,sz/2,L-sz/2); var q=s.a+o*t+s.n*(gl/2+.001f); float d=q.DistanceTo(p); if((p-s.a).Dot(s.n)<-.6f) continue; if(d<bd){ bd=d; wy=Zl(q,KatN(s.n)); } } return wy; }
		float pr=Mathf.Snapped(k,MathF.PI/2); k=MathF.Abs(K.Zaw(k-pr))<Mathf.DegToRad(20)?pr:Mathf.Snapped(k,MathF.PI/12); p=new(Mathf.Snapped(p.X,.05f),Mathf.Snapped(p.Y,.05f)); if(MathF.Abs(MathF.Sin(2*k))>.05f) return Zl(p,k);
		bool wx=MathF.Abs(MathF.Cos(k))>.5f; var pol=wx?new Vector2(gl,sz)/2:new Vector2(sz,gl)/2; foreach(var s in sc){ var o=(s.b-s.a).Normalized(); float t=(p-s.a).Dot(o); if(t<-.2f||t>(s.b-s.a).Length()+.2f) continue; float h=MathF.Abs(s.n.X)*pol.X+MathF.Abs(s.n.Y)*pol.Y,d=(p-s.a).Dot(s.n)-h; if(d<.16f&&d>-.35f) p-=s.n*(d-.004f); }
		foreach(var m in meble){ if(m.W.W.Pod||w.W.Pod) continue; var r=Rogi(m.W.W.Wymiar,m.T); var mi=new Vector2(r.Min(q=>q.X),r.Min(q=>q.Y)); var ma=new Vector2(r.Max(q=>q.X),r.Max(q=>q.Y)); if(p.Y+pol.Y>mi.Y+.02f&&p.Y-pol.Y<ma.Y-.02f){ if(MathF.Abs(p.X-pol.X-ma.X)<.09f) p.X=ma.X+pol.X+.006f; else if(MathF.Abs(p.X+pol.X-mi.X)<.09f) p.X=mi.X-pol.X-.006f; } if(p.X+pol.X>mi.X+.02f&&p.X-pol.X<ma.X-.02f){ if(MathF.Abs(p.Y-pol.Y-ma.Y)<.09f) p.Y=ma.Y+pol.Y+.006f; else if(MathF.Abs(p.Y+pol.Y-mi.Y)<.09f) p.Y=mi.Y-pol.Y-.006f; } }
		return Zl(p,k); }
	// ---------- obrys: ramka na podlodze i polprzezroczysty model
	Node3D obW; MeshInstance3D obR,obM; ShaderMaterial obMr,obMm; string obTyp;
	public void Obrys(string typ,Transform3D? gdzie,bool dobrze){ if(gdzie==null||typ==null||!wzory.TryGetValue(typ,out var w)){ if(obW!=null) obW.Visible=false; return; }
		if(obW==null){ obW=new Node3D{Name="Obrys"}; AddChild(obW); obMr=new ShaderMaterial{Shader=MatSalon.Sh("obrys")}; obMm=new ShaderMaterial{Shader=MatSalon.Sh("obrys_model")}; obR=new MeshInstance3D{Mesh=new PlaneMesh{Size=Vector2.One},MaterialOverride=obMr,CastShadow=GeometryInstance3D.ShadowCastingSetting.Off}; obM=new MeshInstance3D{MaterialOverride=obMm,CastShadow=GeometryInstance3D.ShadowCastingSetting.Off}; obW.AddChild(obR); obW.AddChild(obM); }
		if(obTyp!=typ){ obTyp=typ; obM.Mesh=w.Siatka; var r=new Vector2(w.W.Wymiar.Z,w.W.Wymiar.X)+Vector2.One*.14f; obR.Scale=new(r.X,1,r.Y); obR.Position=new(0,.008f,0); obMr.SetShaderParameter("roz",r); } var kol=dobrze?new Vector3(.18f,.85f,.42f):new Vector3(1f,.16f,.10f); obMr.SetShaderParameter("kol",kol); obMm.SetShaderParameter("kol",kol); obW.GlobalTransform=Plasko(gdzie.Value); obW.Visible=true; }
	// ---------- pokoje (Pokoje.cs)
	void Podstawa(){ var s=new Pok{Id="salon",R=new(-2.29f,-5.59f,10.73f,8.28f)}; poki.Add(s); PodstawaPokoi(); WczytajMeble(); Odcinki(); Postaw("polka_mala",new(new Basis(Vector3.Up,MathF.PI/2),new(3.93f,0,2.69f-.101f)),"polka_start"); KrokMebli(1); }
}
