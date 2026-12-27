// Podest (dwa stopnie): po rzeczy z wysokiej polki wchodzi sie nogami, a nie przyciaga ich do dloni. Kto go nie ma pod polka, slyszy "za wysoko"
using Godot; using System; using System.Collections; using System.Collections.Generic; using System.Linq;
namespace Groomer;
public abstract partial class Wykonawca{
	public const float ZaWysoko=1.90f; Rzecz pod; float podY; /*na jakiej wysokosci stoja stopy*/ public bool NaPodescie=>podY>.01f;
	static readonly Vector3 St1=new(.13f,.2265f,0),St2=new(-.10f,.4465f,0);
	/// Podest stojacy tak, ze z jego szczytu dlon dosiegnie do p
	Rzecz PodestDo(Vector3 p){ Rzecz w=null; float b=.80f; foreach(Rzecz x in Rz.Lista) if(x.Rodzaj=="podest"&&!x.Trzymana&&x.Cialo.GlobalBasis.Y.Y>.98f&&x.Cialo.GlobalPosition.Y<.06f){ var d=x.Cialo.GlobalTransform*St2-p; d.Y=0; if(d.Length()<b){ b=d.Length(); w=x; } } return w; }
	protected IEnumerator ZWejdz(Rzecz x,Vector3 p){ pod=x; x.Cialo.Freeze=true; var T=x.Cialo.GlobalTransform.Orthonormalized(); var pr=T*new Vector3(.52f,0,0); if(!S.Wolne(pr with{Y=0},.15f)) pr=T*new Vector3(.42f,0,0); patrzNa=null; var e=Podejdz(pr with{Y=0},.03f); while(e.MoveNext()) yield return null; if((Postac.Poz-pr with{Y=Postac.Poz.Y}).Length()>.25f){ pod=null; yield break; }
		wymPoza=true; Postac.Poza=PozaCz.Stoi; blokRuchu=true; patrzNa=T*new Vector3(-.6f,.9f,0); e=Czekaj(.25f); while(e.MoveNext()) yield return null; foreach(var c in new[]{St1,St2}){ e=ZStopien(T*c); while(e.MoveNext()) yield return null; } patrzNa=p; e=Czekaj(.12f); while(e.MoveNext()) yield return null; }
	/// Jeden stopien: najpierw noga w gore, potem ciezar ciala
	IEnumerator ZStopien(Vector3 c){ var a=Postac.Poz; bool gora=c.Y>a.Y; float t=0; while(t<1){ t=MathF.Min(1,t+dt/.62f); float h=Kr(t),y=gora?Kr(K.Ogr(t*1.35f,0,1)):Kr(K.Ogr(t*1.35f-.35f,0,1)); Postac.Poz=new(Mathf.Lerp(a.X,c.X,h),Mathf.Lerp(a.Y,c.Y,y),Mathf.Lerp(a.Z,c.Z,h)); podY=Postac.Poz.Y; yield return null; } Fabryka.Dzwiek?.Graj("odloz",c,.25f); }
	/// Schodzi tylem, twarza do polki, jak z drabinki
	protected IEnumerator ZZejdz(){ if(pod==null||!NaPodescie) yield break; siega=false; float t=0; while(wych!=Vector3.Zero&&t<.6f){ t+=dt; yield return null; } var T=pod.Cialo.GlobalTransform.Orthonormalized(); wymPoza=true; Postac.Poza=PozaCz.Stoi; patrzNa=T*new Vector3(-.8f,.75f,0); foreach(var c in new[]{T*St1,(T*new Vector3(.46f,0,0)) with{Y=0}}){ var e=ZStopien(c); while(e.MoveNext()) yield return null; } podY=0; pod=null; Postac.Poz=Postac.Poz with{Y=0}; wymPoza=false; }
	/// Zadanie, ktore w razie potrzeby zaczyna sie wejsciem na podest i konczy zejsciem
	protected IEnumerator ZPodestem(Vector3 p,IEnumerator z){ if(p.Y>ZaWysoko&&PodestDo(p) is Rzecz x){ var e=ZWejdz(x,p); while(e.MoveNext()) yield return null; } else if(p.Y>ZaWysoko+.12f){ Powiedz("za_wysoko"); yield break; } while(z.MoveNext()) yield return null; if(NaPodescie){ var e=ZZejdz(); while(e.MoveNext()) yield return null; } }
}
