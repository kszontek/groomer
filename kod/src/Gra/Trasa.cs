// Droga po salonie z omijaniem kartonow: siatka salonu zna sciany i meble, a paczki (nawet 1,6 m) dochodza tutaj
using Godot; using System; using System.Collections.Generic; using System.Linq;
namespace Groomer;
public partial class Gra{
	const float OBOK=.27f;
	static bool Tnie(Transform3D iv,Vector2 h,Vector3 a,Vector3 b){ var p=iv*a; var d=iv*b-p; float t0=0,t1=1; for(int k=0;k<2;k++){ float o=k==0?p.X:p.Z,u=k==0?d.X:d.Z,w=k==0?h.X:h.Y; if(MathF.Abs(u)<1e-5f){ if(MathF.Abs(o)>=w) return false; continue; } float s=(-w-o)/u,e=(w-o)/u; if(s>e)(s,e)=(e,s); t0=MathF.Max(t0,s); t1=MathF.Min(t1,e); } return t0<t1-1e-4f; }
	public List<Vector3> Trasa(Vector3 od,Vector3 dokad)=>Omin(Sal.Droga(od,dokad),od with{Y=0});
	/// Punkty pierwszy = od; odcinki przechodzace przez karton dostaja obejscie po jego rogach
	List<Vector3> Omin(List<Vector3> l,Vector3 od){ if(ZaopP==null||l.Count==0) return l; List<(Transform3D T,Transform3D iv,Vector2 h)> ob=null; foreach(Karton k in ZaopP.Kartony){ if(k.Trzymana||k.Zlozony||k.Cialo.GlobalPosition.Y>1||NaZewn(k.Cialo.GlobalPosition)) continue; var x=k.Cialo.GlobalBasis.X with{Y=0}; if(x.LengthSquared()<.2f) continue; var T=new Transform3D(new Basis(Vector3.Up,K.Kat(x)),k.Cialo.GlobalPosition with{Y=0}); (ob??=new()).Add((T,T.AffineInverse(),new Vector2(k.W.X/2+OBOK,k.W.Z/2+OBOK))); } if(ob==null) return l;
		bool Wol(Vector3 a,Vector3 b,int bez){ for(int i=0;i<ob.Count;i++){ if(i==bez) continue; var (_,iv,h)=ob[i]; if(Tnie(iv,h,a,b)&&!W(i,a)&&!W(i,b)) return false; } return true; } bool W(int i,Vector3 p){ var q=ob[i].iv*p; return MathF.Abs(q.X)<ob[i].h.X&&MathF.Abs(q.Z)<ob[i].h.Y; }
		var w=new List<Vector3>(l); if(Plas(w[0],od)>.05f) w.Insert(0,od); int ile=0; for(int s=0;s+1<w.Count&&ile<8;s++){ var a=w[s] with{Y=0}; var b=w[s+1] with{Y=0}; int kt=-1; float bk=1e9f; for(int i=0;i<ob.Count;i++) if(Tnie(ob[i].iv,ob[i].h,a,b)&&!W(i,b)&&!W(i,a)){ float d=Plas(ob[i].T.Origin,a); if(d<bk){ bk=d; kt=i; } } if(kt<0) continue; var (T,ivk,hk)=ob[kt]; var r=new Vector3[4]; for(int i=0;i<4;i++) r[i]=T*new Vector3((i is 0 or 1?1:-1)*(hk.X+.03f),0,(i is 0 or 3?1:-1)*(hk.Y+.03f)); bool Sw(Vector3 p)=>Sal.Wolne(p,.19f);
			List<Vector3> n=null; float nk=1e9f; void Pr(params int[] c){ var p=a; float d=0; foreach(int i in c){ if(!Sw(r[i])||Tnie(ivk,hk,p,r[i])||!Wol(p,r[i],kt)) return; d+=Plas(p,r[i]); p=r[i]; } if(Tnie(ivk,hk,p,b)) return; d+=Plas(p,b); if(d<nk){ nk=d; n=c.Select(i=>r[i]).ToList(); } }
			for(int i=0;i<4;i++){ Pr(i); foreach(int z in new[]{1,3}){ Pr(i,(i+z)%4); Pr(i,(i+z)%4,(i+2)%4); } } if(n!=null){ w.InsertRange(s+1,n); ile++; s+=n.Count-1; } } return w; }
}
