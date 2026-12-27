// Stanowiska pracy: stol i wanna z salonu oraz dokupione (stol2, wanna2). Zwierzak zajmuje to, na ktorym naprawde stoi
using Godot; using System; using System.Collections.Generic; using System.Linq;
namespace Groomer;
public sealed class Stanowisko{ public Gdzie Gd; public Func<Transform3D> T,Ja; public string Id; public bool Drugie=>Id.Length>0; public Func<Vector3> Prysznic; }
public partial class Gra{
	public readonly List<Stanowisko> Stanow=new(); readonly Dictionary<string,Inter> stI=new(); readonly Dictionary<Stanowisko,Zwierzak> rezS=new();
	void OdswiezStanowiska(){ if(Stanow.Count==0){ Stanow.Add(new(){Gd=Gdzie.Stol,Id="",T=()=>Sal.Punkt("stol"),Ja=()=>Sal.Punkt("stol_ja")}); Stanow.Add(new(){Gd=Gdzie.Wanna,Id="",T=()=>Sal.Punkt("wanna"),Ja=()=>Sal.Punkt("wanna_ja")}); }
		var l=Rb?.Meble.Where(m=>m is MebelA&&(m.Wzor.Typ=="stol2"||m.Wzor.Typ=="wanna2"&&WodaPodl(m))).ToList()??new(); foreach(var s in Stanow.Where(s=>s.Drugie&&l.All(m=>m.Id!=s.Id)).ToList()){ Stanow.Remove(s); if(stI.Remove(s.Id,out var i)) G.Interakcje.Remove(i); }
		foreach(MebelA m in l) if(Stanow.All(s=>s.Id!=m.Id)){ bool w=m.Wzor.Typ=="wanna2"; var s=new Stanowisko{Gd=w?Gdzie.Wanna:Gdzie.Stol,Id=m.Id,T=()=>m.Punkt(w?"wanna":"blat").Orthonormalized(),Ja=()=>m.Punkt("ja").Orthonormalized()}; Stanow.Add(s); InterSt(s); } }
	/// Dokupiona wanna dziala dopiero po podlaczeniu wody (Wykonawca.PodlaczWode)
	bool WodaPodl(IMebel m)=>PrzylM(m)?.Podlaczona==true; Przylacze PrzylM(IMebel m)=>(Rz as Rzeczy)?.Przylacza.FirstOrDefault(p=>p.M==m); int ilePodl; float tPodl;
	/// Wanna, ktora czeka na podlaczenie wezy
	public Przylacze BezWody=>(Rz as Rzeczy)?.Przylacza.FirstOrDefault(p=>!p.Podlaczona);
	void KrokWody(float dt){ if((tPodl-=dt)>0||Rz is not Rzeczy r) return; tPodl=.5f; int n=r.Przylacza.Count(p=>p.Podlaczona); if(n==ilePodl) return; ilePodl=n; OdswiezStanowiska(); }
	/// Narzedzie najblizej p; sluchawka tylko z wanny, ktora ma wode
	public IRzecz ZnajdzN(Narz n,Vector3 p)=>n!=Narz.Prysznic||Rz is not Rzeczy r?Rz.Znajdz(n,p):r.Lista.OfType<Rzecz>().Where(x=>x.Narz==n&&!x.Trzymana&&r.PrzylaczeSl(x)?.Podlaczona!=false).MinBy(x=>Plas(x.Dom.Origin,p));
	void InterSt(Stanowisko s){ string k=s.Gd==Gdzie.Stol?"i_stol":"i_wanna"; var i=new Inter(()=>s.T().Origin+Vector3.Up*.15f,1.9f,()=>Nios()&&Wolne(s,Nies())?U.T(k,Nies().Imie):null,()=>G.Postaw(s.T())); G.Interakcje.Add(i); if(s.Drugie) stI[s.Id]=i; }
	public Stanowisko St(Zwierzak z)=>St(z.Gdzie,z.Z.Poz); public Stanowisko St(Gdzie g,Vector3 p)=>Stanow.Where(s=>s.Gd==g).MinBy(s=>s.T().Origin.DistanceTo(p));
	public bool Wolne(Stanowisko s,Zwierzak dla=null)=>Zw.All(z=>z==dla||z.Gdzie!=s.Gd||St(z)!=s)&&(!rezS.TryGetValue(s,out var r)||r==dla||r.Ma==null||!Zw.Contains(r));
	public bool Wolny(Gdzie g,Zwierzak dla=null)=>Stanow.Any(s=>s.Gd==g&&Wolne(s,dla));
	/// Wolne stanowisko dla zwierzaka; asystentka rezerwuje je sobie na czas niesienia i chetniej bierze drugie, zeby nie wchodzic w droge
	public Stanowisko Wybierz(Gdzie g,Vector3 p,Zwierzak z,bool rez=false){ var s=Stanow.Where(s=>s.Gd==g&&Wolne(s,z)).OrderBy(s=>(rez&&!s.Drugie?2:0)+s.T().Origin.DistanceTo(p)*.2f).FirstOrDefault(); if(rez&&s!=null) rezS[s]=z; return s; }
	public void ZwolnijRez(Zwierzak z){ foreach(var k in rezS.Where(q=>q.Value==z).Select(q=>q.Key).ToList()) rezS.Remove(k); }
	public Vector3 PSt(Zwierzak z)=>z==null?PStol:St(z)?.T().Origin??PStol;
}
