// Splukiwanie siersci z wanny: strumien ze sluchawki moczy klaki i spycha je po dnie do odplywu, gdzie wir je wciaga
using Godot; using System; using System.Collections; using System.Collections.Generic; using System.Linq;
namespace Groomer;
public sealed partial class Klaki{
	public int Splukane{get;private set;}
	/// Strumien trafia w dno wanny w p, u = kierunek wody, odp = odplyw
	public void Splucz(Vector3 p,Vector3 u,Vector3 odp){ foreach(var k in l){ if(k.zn>0||k.sz>=0||!k.lezy&&k.mok<=0||MathF.Abs(k.p.Y-p.Y)>.30f) continue; var d=(k.p-p) with{Y=0}; float r=d.Length(); if(r>.17f) continue; float w=1-r/.17f; if(k.mok<=0){ Zdejmij(k); k.lezy=true; k.kup=false; } k.mok=MathF.Min(1,k.mok+.12f+w*.2f); k.odp=odp; k.pv+=(d/MathF.Max(r,.02f)*.35f+(u with{Y=0})*.5f+((odp-k.p) with{Y=0}).Normalized()*.45f)*(w*.30f); } }
	/// true = klak wpadl do odplywu
	bool KrokSpl(Kl k,float dt){ if(k.spl>0){ /*wir nad kratka*/ k.spl+=dt; float t=k.spl/.9f,a=7f*dt*(1+t*2); var c=k.p-k.odp; c.Y=0; c=c.Rotated(Vector3.Up,a)*MathF.Exp(-dt*3.4f); k.p=(k.odp+c) with{Y=k.odp.Y+.006f-.018f*t*t}; k.q=(new Quaternion(Vector3.Up,a)*k.q).Normalized(); k.sc=MathF.Min(k.sc,1-.8f*t); if(t<1) return false; Splukane++; return true; }
		/*cienka warstwa wody splywa ze spadkiem dna*/ var o=(k.odp-k.p) with{Y=0}; float od=o.Length(); if(od<.045f){ k.spl=dt; return false; } k.pv+=o/od*(.55f*k.mok*dt); k.pv*=MathF.Exp(-dt*(1.1f+3.5f*(1-k.mok))); float v=k.pv.Length(); if(v>.75f) k.pv*=.75f/v; var np=k.p+k.pv*dt; float y0=k.p.Y; float z=kol.Pod(np with{Y=y0+.05f});
		if(z<y0-.10f||kol.Pelne(np with{Y=y0+.07f})||z>y0+.045f){ /*burta: slizga sie wzdluz niej*/ var A=k.p+new Vector3(k.pv.X*dt,0,0); var B=k.p+new Vector3(0,0,k.pv.Z*dt); bool Ok(Vector3 q){ float g=kol.Pod(q with{Y=y0+.05f}); return g>y0-.10f&&g<=y0+.045f&&!kol.Pelne(q with{Y=y0+.07f}); } if(Ok(A)){ np=A; k.pv.Z*=.2f; } else if(Ok(B)){ np=B; k.pv.X*=.2f; } else { np=k.p; k.pv=o/od*.1f; if(!Ok(k.p)) np=k.p+o/od*(.12f*dt); } z=kol.Pod(np with{Y=y0+.05f}); }
		k.p=np with{Y=K.Ku(y0,z+.004f,9,dt)}; k.cz=k.p.Y; k.pl=.15f; if(v>.02f) k.q=(new Quaternion(Vector3.Up,K.Ogr(v*2.2f*dt,0,.1f)*(k.f>3.14f?1:-1))*k.q).Normalized(); k.mok-=dt*.22f; if(k.mok<=0){ k.mok=0; k.pv=default; k.cq=k.q; k.kl=Kom(k.p,z); siat[k.kl]=siat.GetValueOrDefault(k.kl)+1; k.cz=z+.004f; } return false; }
	/// Klaki w wannie nad dnem (polozenia)
	public List<Vector3> WWannie(Vector3 dno,float rx=.80f)=>l.Where(k=>k.zn<=0&&k.sz<0&&(k.lezy||k.mok>0)&&MathF.Abs(k.p.Y-dno.Y)<.16f&&new Vector2(k.p.X-dno.X,k.p.Z-dno.Z).Length()<rx).Select(k=>k.p).ToList();
}
public sealed partial class Rzeczy{
	/// Wanny: srodek dna, odplyw, os dluzsza (salon + dokupione z podlaczona woda)
	public IEnumerable<(Transform3D dno,Vector3 odp)> Wanny(){ var w=S.Punkt("wanna"); yield return (w,Odp(w)); foreach(var p in przyl) if(p.Podlaczona&&p.M is MebelA m){ var T=m.Punkt("wanna"); yield return (T,m.Punkt("odplyw").Origin); } }
	/// Wanna z salonu nie ma odplywu w modelu: stalowa kratka w dnie, blizej jej konca
	Vector3 OdplywSalonu(Transform3D w){ var o=w.Origin-w.Basis.X.Normalized()*.46f; o.Y=Kol.Pod(o with{Y=w.Origin.Y+.10f}); var N=new Node3D{Name="odplyw",Position=o}; Wezel.AddChild(N); var st=new StandardMaterial3D{AlbedoColor=new Color(.80f,.80f,.79f),Metallic=.45f,MetallicSpecular=.8f,Roughness=.30f}; var cz=new StandardMaterial3D{AlbedoColor=new Color(.012f,.012f,.013f),Roughness=.55f};
		void D(Mesh m,Material t,Vector3 p,float ob=0){ N.AddChild(new MeshInstance3D{Mesh=m,MaterialOverride=t,Position=p,Rotation=new(0,ob,0),CastShadow=GeometryInstance3D.ShadowCastingSetting.Off}); } D(new CylinderMesh{TopRadius=.0375f,BottomRadius=.0375f,Height=.0006f,RadialSegments=40},cz,new(0,.0007f,0)); D(new TorusMesh{InnerRadius=.0355f,OuterRadius=.0455f,Rings=48,RingSegments=12},st,new(0,.0002f,0)); foreach(float r in new[]{.0105f,.0195f,.0285f}) D(new TorusMesh{InnerRadius=r-.0016f,OuterRadius=r+.0016f,Rings=36,RingSegments=8},st,new(0,.0016f,0)); for(int i=0;i<3;i++) D(new BoxMesh{Size=new(.074f,.0022f,.0030f)},st,new(0,.0015f,0),i*MathF.PI/3); D(new CylinderMesh{TopRadius=.0048f,BottomRadius=.0056f,Height=.0030f,RadialSegments=18},st,new(0,.0022f,0)); return o; }
	Vector3? odp0; Vector3 Odp(Transform3D w)=>odp0??=OdplywSalonu(w); ShaderMaterial tafM; bool tafSz; Vector2 tafP,tafK;
	/// Kregi na wodzie w wannie (czesc A) sa tam, gdzie pada strumien ze sluchawki, a nie zawsze pod kranem
	internal void KrokTafli(float dt){ if(!tafSz){ tafSz=true; if(S is Salon sa) foreach(var c in sa.FindChildren("*","MeshInstance3D",true,false)) if(c is MeshInstance3D{MaterialOverride:ShaderMaterial m}&&m.Shader?.ResourcePath.EndsWith("tafla.gdshader")==true){ tafM=m; tafK=tafP=m.GetShaderParameter("pada").AsVector2(); break; } } if(tafM==null) return; var cel=tafP; if(WodaO.Leci){ if(OdplywPod(WodaO.Trafia)!=null) cel=new(WodaO.Trafia.X,WodaO.Trafia.Z); } else if(S is Salon{StrumienKranu:true}&&S.Woda) cel=tafK; if(cel.DistanceSquaredTo(tafP)<1e-7f) return; tafP=tafP.Lerp(cel,1-MathF.Exp(-dt*9)); tafM.SetShaderParameter("pada",tafP); }
	internal void Odplywy(){ foreach(var _ in Wanny()){} }
	/// Odplyw wanny, nad ktorej dnem jest p; null = to nie wanna
	public Vector3? OdplywPod(Vector3 p){ foreach(var (d,o) in Wanny()){ var q=(p-d.Origin); if(MathF.Abs(q.Y)<.25f&&MathF.Abs(q.Dot(d.Basis.X.Normalized()))<.72f&&MathF.Abs(q.Dot(d.Basis.Z.Normalized()))<.42f) return o; } return null; }
}
public abstract partial class Wykonawca{
	protected Vector3? splCel; protected Vector3 splP; protected bool splW,splLeci; protected virtual Vector3? CelSplukania()=>null;
	/// Splukuje siersc z wanny trzymana sluchawka, od najdalszych klakow ku odplywowi (asystentka; gracz robi to celownikiem). Konczy sie samo, gdy czysto
	public bool Splucz(Func<bool> trwa,Vector3 przy){ if(zad!=null||r[0]?.Narz!=Narz.Prysznic||Niesie!=null||Rz.OdplywPod(przy) is not Vector3 od) return false; Zacznij(ZSplucz(trwa??(()=>true),przy,od)); limZad=60; return true; }
	IEnumerator ZSplucz(Func<bool> trwa,Vector3 dno,Vector3 od){ var x=r[0]; Vector3 c=od; c.Y=dno.Y; var v=Vector3.Zero; float t=0,pusto=0,faz=0; while(trwa()&&r[0]==x&&t<45){ t+=dt; faz+=dt; var g=Rz.KlakiO.WWannie(dno); if(g.Count==0){ if((pusto+=dt)>.7f) break; } else pusto=0; Vector3 cel=c; if(g.Count>0){ float b=-1; foreach(var q in g){ float o=q.DistanceTo(od)-q.DistanceTo(c)*.35f+1; if(o>b){ b=o; cel=q; } } var od2=(cel-od) with{Y=0}; var za=cel+od2.Normalized()*.05f; if(Rz.Kol.Pod(za with{Y=dno.Y+.06f})>dno.Y-.05f&&!Rz.Kol.Pelne(za with{Y=dno.Y+.07f})) cel=za; /*za klakiem: woda pcha go do odplywu*/ }
			cel.Y=dno.Y; v=K.Ku(v,(cel-c)*3.2f,8,dt); if(v.Length()>.6f) v=v.Normalized()*.6f; c+=v*dt; splCel=c; splLeci=t>.5f&&pusto<.4f; S.Woda=splLeci; if(splLeci) Fabryka.Dzwiek?.Petla("woda",.6f,c); yield return null; } KonSpl(); }
	void KonSpl(){ splCel=null; if(splLeci){ splLeci=false; S.Woda=false; } }
}
public sealed partial class Gracz{
	protected override Vector3? CelSplukania()=>!Zablokowany&&CelZw==null&&Niesie==null&&PunktSwiata is Vector3 p&&(p-Postac.Poz with{Y=p.Y}).Length()<1.75f&&Rz.OdplywPod(p)!=null?p:null;
	float tSpl=1,tSplO; void PodpowiedzSpl(){ if((tSpl-=dt)>0) return; tSpl=.5f; tSplO-=.5f; if(tSplO>0||rz(0)?.Narz!=Narz.Prysznic||zad!=null||Uzywa||CelZw!=null) return; foreach(var (d,_) in Rz.Wanny()) if(d.Origin.DistanceTo(Postac.Poz)<1.8f&&Rz.KlakiO.WWannie(d.Origin).Count>3&&!Zwierzyniec.L.Any(z=>z.Widac&&z.Poz.DistanceTo(d.Origin)<.6f)){ tSplO=60; Powiedz("pod_spl"); } }
}
