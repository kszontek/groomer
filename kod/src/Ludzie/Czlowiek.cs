// Czlowiek: siatki ze szkieletem, animacja proceduralna. Rachunki w ukladzie lokalnym jak w Blenderze (przod +X, lewo +Y, gora +Z); wezel Skel obraca go do ukladu Godota.
using Godot; using System; using System.Collections.Generic; using System.Linq; using System.Runtime.CompilerServices; using System.Threading.Tasks;
namespace Groomer;
static class RejestrC { [ModuleInitializer] internal static void R()=>Fabryka.Czlowiek=async (r,id)=>new Czlowiek(r,await CzDane.Wczytaj(id)); }
public sealed partial class Czlowiek:ICzlowiek {
	// ---- wezly
	readonly CzDane D; readonly Skeleton3D sk; readonly List<(MeshInstance3D m,CzSiatka s,Dictionary<string,int> mo)> sia=new(); readonly List<(MultiMeshInstance3D o,MultiMeshInstance3D c,ShaderMaterial mo,ShaderMaterial mc,CzWlos w)> wl=new(); readonly List<ShaderMaterial> bujane=new();
	public Node3D Wezel{get;} public string Id=>D.Id; bool widac=true,glowa=true;
	public bool Widac{ get=>widac; set{ widac=value; Wezel.Visible=value; } }
	/// Zdarzenie postawienia stopy (miejsce w swiecie, sila 0..1) dla dzwiekow krokow.
	public Action<Vector3,float> NaKrok;
	// ---- stan zadany
	Vector3 poz; float obr,obrC; public Vector3 Poz{ get=>G(poz); set=>poz=Z(value); } public float Obr{ get=>obr; set{ obr=value; obrC=value; } } public float ObrC{ get=>obrC; set=>obrC=value; }
	public PozaCz Poza{get;set;} public float WysSiedziska{get;set;}=.45f; public Vector3? Patrz{get;set;} public bool Mowi{get;set;} public float Usmiech{get;set;} public float Wysilek{get;set;}
	static Vector3 Z(Vector3 g)=>new(g.X,-g.Z,g.Y); static Vector3 G(Vector3 z)=>new(z.X,z.Z,-z.Y);
	static readonly Vector3 OX=new(1,0,0),OY=new(0,1,0),OZ=new(0,0,1);
	// ---- szkielet
	readonly int nb; readonly Quaternion[] q,BQ; readonly Vector3[] t,BP; readonly float H,Zh; int I(string n)=>D.Ki[n]; readonly int iPel,iS1,iS2,iS3,iNeck,iHead,iOkoL,iOkoP;
	sealed class Noga { public Vector3 A,B,Da,Db,W,S0; public float a,b,Yaw0,Kat,K0,T=1,H,Pi,F0; public bool Lot,Tr,Jest; public int U,C,F,Bl; }
	sealed class Ramie { public float z,a,b,dl; public Vector3 Da,Db,H0,F,K,N,KcOs; public int Cl,Up,Lo,Ha,Ba,Sk; public int[][] Pal; public Vector3[] PalOs; public int[] Kc; public Noga N_; public Strona S;
		public Transform3D? Cel; public int Zr; public float Bl=1,BlC=.3f,Aw,Ch=.3f,ChC=.3f,Sw; public Vector3 cP,cPol,sP,sPol; public Quaternion cQ=Quaternion.Identity,sQ=Quaternion.Identity; public Vector3 mP; public Basis mB; public float Gr=0; }
	readonly Ramie[] R=new Ramie[2]; // 0 = prawa, 1 = lewa (jak Strona)
	static readonly string[] PAL={"index","middle","ring","pinky"};
	internal Czlowiek(Node rodzic,CzDane d){
		D=d; ps=PostawaOd(d.Id); nb=d.P0.Length; q=new Quaternion[nb]; BQ=new Quaternion[nb]; t=new Vector3[nb]; BP=new Vector3[nb]; Array.Fill(q,Quaternion.Identity); Array.Fill(BQ,Quaternion.Identity); iPel=I("pelvis"); iS1=I("spine_01"); iS2=I("spine_02"); iS3=I("spine_03"); iNeck=I("neck_01"); iHead=I("head"); iOkoL=I("oko_l"); iOkoP=I("oko_r"); H=d.P0[iHead].Z/1.537f; Zh=d.P0[I("thigh_l")].Z;
		Wezel=new Node3D{Name="Czlowiek_"+d.Id}; sk=new Skeleton3D{Name="Szkielet",Transform=new Transform3D(new Basis(OX,new Vector3(0,0,-1),OY),new Vector3(0,-d.Podeszwa,0))}; Wezel.AddChild(sk); for(int i=0;i<nb;i++) sk.AddBone(d.Kn[i]); for(int i=0;i<nb;i++) if(d.Rod[i]>=0) sk.SetBoneParent(i,d.Rod[i]); for(int i=0;i<nb;i++){ sk.SetBoneRest(i,new Transform3D(Basis.Identity,d.Off[i])); sk.SetBonePosePosition(i,d.Off[i]); }
		foreach(var s in d.S){ var mat=(ShaderMaterial)s.Mat.Duplicate(); var m=new MeshInstance3D{Name=s.N,Mesh=s.Siatka,Skin=d.Skora,MaterialOverride=mat,CustomAabb=new Aabb(new Vector3(-1.3f,-1.3f,-.3f),new Vector3(2.6f,2.6f,2.6f))}; if(s.M=="puch"){ m.VisibilityRangeEnd=3.2f; m.CastShadow=GeometryInstance3D.ShadowCastingSetting.Off; } sk.AddChild(m); m.Skeleton=new NodePath(".."); if(s.M is "brwi" or "rzesy" or "zeby" or "oko" or "rzesa" or "brew" or "lza") m.CastShadow=GeometryInstance3D.ShadowCastingSetting.Off; Dictionary<string,int> mo=null; if(s.Morfy!=null){ mo=new(); for(int i=0;i<s.Morfy.Length;i++) mo[s.Morfy[i]]=i; } sia.Add((m,s,mo)); if(s.M=="fartuch"){ fartM.Add(mat); mat.SetShaderParameter("zderz_nog",s.N=="kieszenie"?1.004f:1f); } if(s.M is "fartuch" or "tasma"||s.M.StartsWith("ubr_")) bujane.Add(mat); }
		foreach(var w in d.W){ var a=d.MatWlosow(w,false); var b=d.MatWlosow(w,true); var o=new MultiMeshInstance3D{Multimesh=w.Mm,MaterialOverride=a,CastShadow=GeometryInstance3D.ShadowCastingSetting.Off}; var c=new MultiMeshInstance3D{Multimesh=w.Cien,MaterialOverride=b,CastShadow=GeometryInstance3D.ShadowCastingSetting.ShadowsOnly}; Wezel.AddChild(o); Wezel.AddChild(c); wl.Add((o,c,a,b,w)); if(w.Obrys!=null){ var a2=d.MatWlosow(w,false,true); var o2=new MultiMeshInstance3D{Multimesh=w.Obrys,MaterialOverride=a2,CastShadow=GeometryInstance3D.ShadowCastingSetting.Off}; Wezel.AddChild(o2); wl.Add((o2,null,a2,a2,w)); } }
		foreach(var (s,z,i) in new[]{("r",-1f,0),("l",1f,1)}) R[i]=Rig(s,z,(Strona)i); rodzic.AddChild(Wezel); reset=true; cz=K.Losuj(0,20); Krok(1e-3); reset=true; }
	Ramie Rig(string e,float z,Strona st){ Vector3 p(string n)=>D.P0[I(n+"_"+e)]; Vector3 S=p("upperarm"),E=p("lowerarm"),Ha=p("hand"),mid=p("middle_01"),ix=p("index_01"),pk=p("pinky_01"); var f=(mid-Ha).Normalized(); var k=(ix-pk).Normalized(); var n=(k.Cross(f)*z).Normalized(); var kk=f.Cross(n); k=(kk*(k.Dot(kk)>0?1:-1)).Normalized(); var da=E-S; var db=Ha-E;
		var a=new Ramie{S=st,z=z,a=da.Length(),b=db.Length(),Da=da.Normalized(),Db=db.Normalized(),F=f,K=k,N=n,dl=(mid-Ha).Length(),Cl=I("clavicle_"+e),Up=I("upperarm_"+e),Lo=I("lowerarm_"+e),Ha=I("hand_"+e),Ba=I("bark0_"+e),Sk=I("skret_"+e)}; a.H0=a.Da.Cross(a.Db).Normalized(); a.Pal=PAL.Select(x=>new[]{1,2,3}.Select(i=>I(x+"_0"+i+"_"+e)).ToArray()).ToArray(); a.PalOs=a.Pal.Select(b=>(D.P0[b[2]]-D.P0[b[0]]).Normalized().Cross(-n).Normalized()).ToArray();
		a.Kc=new[]{1,2,3}.Select(i=>I("thumb_0"+i+"_"+e)).ToArray(); var t0=D.P0[a.Kc[0]]; var td=(D.P0[a.Kc[2]]-t0).Normalized(); var ce=(ix+f*.012f-n*.034f-k*.012f-t0).Normalized(); a.KcOs=td.Cross(ce).Normalized();
		Vector3 U=p("thigh"),Kn=p("calf"),A=p("foot"),B=p("ball"); a.N_=new Noga{U=I("thigh_"+e),C=I("calf_"+e),F=I("foot_"+e),Bl=I("ball_"+e),A=A,B=B-A,a=(Kn-U).Length(),b=(A-Kn).Length(),Da=(Kn-U).Normalized(),Db=(A-Kn).Normalized(),Yaw0=MathF.Atan2(B.Y-A.Y,B.X-A.X)}; return a; }
	public void Usun(){ if(GodotObject.IsInstanceValid(Wezel)) Wezel.QueueFree(); }
	/// Dalej od kamery rysuje sie mniej wlosow (shader odpowiednio je pogrubia, prog ten sam co w wlosy*.gdshader)
	void LiczbaWlosow(Projection mg){ var vp=Wezel.GetViewport(); var k=vp?.GetCamera3D(); if(k==null) return; var c=mg*new Vector4(D.WlC.X,D.WlC.Y,D.WlC.Z,1); float od=k.GlobalPosition.DistanceTo(new(c.X,c.Y,c.Z)),px=od*2*MathF.Tan(Mathf.DegToRad(k.Fov)*.5f)/Math.Max(200,vp.GetVisibleRect().Size.Y*vp.Scaling3DScale);
		foreach(var x in wl){ bool al=x.c==null||x.w.Alfa; float ge=x.c!=null?x.w.Gest:x.w.Typ==""?x.w.GestO:1; float kr=Math.Clamp(x.w.Gr*(al?3f:2.2f)/px*1.15f,(al?.12f:.14f)*ge,ge); var m=x.o.Multimesh; int n=(int)(m.InstanceCount*kr); m.VisibleInstanceCount=n; } }
	public void Glowa(bool w){ glowa=w; foreach(var x in sia) if(x.s.Glowa) x.m.Layers=w?1u:4u; foreach(var x in wl) x.o.Layers=w?1u:4u; }
	public void Reka(Strona s,Transform3D? c)=>R[(int)s].Cel=c; public void Zacisk(Strona s,float z)=>R[(int)s].ChC=K.Ogr(z,0,1);
	/// Promien trzymanego uchwytu (m); 0 = dlon zamyka sie wedlug samego Zacisk.
	public void Grubosc(Strona s,float r)=>R[(int)s].Gr=r;
	public Transform3D Dlon(Strona s){ var a=R[(int)s]; var b=a.mB; return new Transform3D(new Basis(G(Obrw(b.Column0)),G(Obrw(b.Column2)),-G(Obrw(b.Column1))),G(NaSw(a.mP))); }
	/// Punkt w ukladzie kosci (np. miejsce na smycz, identyfikator).
	public Transform3D Kosc(string n){ int i=I(n); var b=new Basis(BQ[i]); return new Transform3D(new Basis(G(Obrw(b.Column0)),G(Obrw(b.Column2)),-G(Obrw(b.Column1))),G(NaSw(BP[i]))); }
	public Vector3 Oko{ get{ var o=(D.Oczy[0]+D.Oczy[1])*.5f; return G(NaSw(BP[iHead]+BQ[iHead]*(o-D.P0[iHead]))); } }
	float co=1,sn=0; Vector3 Obrw(Vector3 v)=>new(v.X*co-v.Y*sn,v.X*sn+v.Y*co,v.Z); Vector3 NaSw(Vector3 v)=>Obrw(v)+poz+new Vector3(0,0,-D.Podeszwa); Vector3 DoL(Vector3 w){ w-=poz; return new Vector3(w.X*co+w.Y*sn,-w.X*sn+w.Y*co,w.Z+D.Podeszwa); } Vector3 KierL(Vector3 w)=>new(w.X*co+w.Y*sn,-w.X*sn+w.Y*co,w.Z);
	// ---- pomocnicze
	static float Gl(float a,float b,float x)=>K.Gl(a,b,x); static float Og(float x,float a,float b)=>K.Ogr(x,a,b); static Quaternion Os(Vector3 o,float k)=>new(o,k); static float Mx(float a,float b)=>MathF.Max(a,b); static float Mn(float a,float b)=>MathF.Min(a,b); static float Mix(float a,float b,float t)=>a+(b-a)*t; static float Sin(float x)=>MathF.Sin(x); static float Cos(float x)=>MathF.Cos(x);
	static Quaternion E(float x,float y,float z)=>Os(OZ,z)*Os(OY,y)*Os(OX,x); static Vector3 KatyZ(Quaternion k)=>new Basis(k).GetEuler(EulerOrder.Zyx);
	static Basis Baza(Vector3 x,Vector3 h){ var a=x.Normalized(); var b=(h-a*h.Dot(a)).Normalized(); return new Basis(a,b,a.Cross(b)); }
	static Quaternion Obrot(Vector3 x0,Vector3 h0,Vector3 x1,Vector3 h1)=>(Baza(x1,h1)*Baza(x0,h0).Transposed()).Orthonormalized().GetRotationQuaternion();
	int Fk(int i){ int r=D.Rod[i]; if(r<0){ BP[i]=D.Off[i]+t[i]; BQ[i]=q[i]; } else { BP[i]=BQ[r]*(D.Off[i]+t[i])+BP[r]; BQ[i]=(BQ[r]*q[i]).Normalized(); } return i; }
	void Sw(int i,Quaternion Q){ q[i]=(BQ[D.Rod[i]].Inverse()*Q).Normalized(); Fk(i); }
	static (Vector3 A,Vector3 B,Vector3 h,Vector3 K) Ik(Vector3 S,Vector3 T,float a,float b,Vector3 pole){ var u=T-S; float d=Og(u.Length(),MathF.Abs(a-b)+.02f,(a+b)*.9985f); u=u.Normalized(); var p=(pole-u*pole.Dot(u)).Normalized(); float x=(a*a-b*b+d*d)/(2*d),y=MathF.Sqrt(Mx(0,a*a-x*x)); var E_=S+u*x+p*y; var K_=S+u*d; return ((E_-S).Normalized(),(K_-E_).Normalized(),p.Cross(u),K_); }
	static float Skret(Quaternion re,Vector3 os)=>K.Zaw(2*MathF.Atan2(re.X*os.X+re.Y*os.Y+re.Z*os.Z,re.W));
	Vector3 Off(Ramie a,float c)=>a.F*(a.dl*(.92f-.12f*c))-a.N*(.020f+.014f*c);
	// ---- stan animacji
	float goS,pochG; // siegniecie w gore 0..1 i pochylenie bez skokow
	bool reset; float cz,g,faz,sia_,ku_,po_,bg,poch,skr,przys,wsp,gY,gP,mr=2,ust,usm,eY,eP,dzS,sak,sx,sy,wy,obP,oddf,mrT=-1; bool idz; Vector3 vel,osP=new(1e9f,0,0); Vector3 bP,bV,hP,hV,hO,mO; bool bInit;
	public float Predkosc=>vel.Length();
	public void Krok(double dt_){
		float dt=(float)Math.Min(dt_,.1); if(dt<=0) dt=1e-4f; cz+=dt; float ts=cz; float ku(float k)=>1-MathF.Exp(-dt*k); Ramie P_=R[0],L_=R[1];
		float ob=K.Zaw(obrC-obr)*ku(9); obr+=ob; co=Cos(obr); sn=Sin(obr);
		bool skok=reset||poz.DistanceTo(osP)>.7f; if(skok){ osP=poz; vel=default; } var vv=(poz-osP)/dt; vv.Z=0; osP=poz; vel=vel.Lerp(vv,ku(14)); float sp=vel.Length();
		g+=(Gl(.06f,.55f,sp)-g)*ku(8); bg+=(Gl(1.95f,2.7f,sp)-bg)*ku(6); wy+=(Og(Wysilek,0,1)-wy)*ku(4);
		void st(ref float x,bool c,float k){ x=skok&&reset?(c?1:0):Mathf.MoveToward(x,c?1:0,dt*k); } st(ref sia_,Poza==PozaCz.Siedzi,1.15f); st(ref ku_,Poza==PozaCz.Kuca&&sp<.25f,1.35f); st(ref po_,Poza==PozaCz.Pochylona,1.9f);
		float si=Gl(0,1,sia_),kc=Gl(0,1,ku_),pc=Gl(0,1,po_),wst=Sin(sia_*MathF.PI),stoi=(1-si)*(1-kc);
		// ---- stopy zakotwiczone w swiecie (poz.Z = podloga)
		float sz=.088f*H*Mix(ps.Stopy,1,.5f*bg),fr=Mix(Mn(.60f+.36f*sp,1.30f)*(1+.12f*wy),1.34f+.05f*Mx(0,sp-2.5f),bg),Tc=1/fr,DU=Mix(.62f,.36f,bg),f0=faz; bool ch=sp>.08f&&si<.3f; if(ch&&!idz){ float za(Ramie a)=>(a.N_.W-poz).Dot(vel); faz=za(L_)<za(P_)?.72f:.22f; } idz=ch; if(ch) faz=(faz+dt*fr)%1; float cyk(Ramie a)=>(faz+(a.z>0?0:.5f))%1; float st_=Sin(ts*.31f)+.4f*Sin(ts*.73f+1);
		foreach(var a in R){ var n=a.N_; bool le=a.z>0; Vector3 home(float x,float y)=>poz+Obrw(new Vector3(x,y*a.z,0)); float kC=obr+a.z*(.13f+.05f*si); float dx=le?.03f+.27f*kc:-.02f-.43f*kc; var dom=home(Mix(.02f+dx,.40f-.02f*(le?0:1),si),Mix(sz+.03f*(1-g)*(le?1:.6f)+.02f*wy+.03f*pc,sz+.03f,si)); if(skok||!n.Jest){ n.Jest=true; n.W=dom; n.Kat=kC; n.T=1; n.Pi=0; n.Lot=false; }
			if(ch){ float f=cyk(a); n.Tr=true; if(f>=DU){ if(!n.Lot){ n.Lot=true; n.F0=Mn(f,.9f); n.S0=n.W; n.K0=n.Kat; } float x=Og((f-n.F0)/(1-n.F0),0,1),e=Gl(0,1,x); var cel=home(.0f,sz*Mix(1,.6f,bg))+vel*(Tc*((1-f)+DU*Mix(.5f,.40f,bg))); n.W=n.S0.Lerp(cel,e); n.Kat=n.K0+K.Zaw(kC-n.K0)*e; n.H=Sin(x*MathF.PI)*(Mix(.035f+.035f*Mn(sp,1.6f),.20f,bg))*(1-.35f*x); float px=x<.5f?-.74f*Cos(x*MathF.PI):.30f*Gl(.5f,1,x); float pb=x<.65f?-1.15f*(1-Gl(.35f,.65f,x)):.12f*Gl(.65f,1,x); n.Pi=Mix(px,pb,bg)*g; }
				else { if(n.Lot){ NaKrok?.Invoke(G(n.W),Og(.35f+sp*.25f,0,1)); } n.Lot=false; n.H=0; float x=f/DU; n.Pi=Mix(.30f*(1-Gl(0,.18f,x))-.74f*Gl(.52f,1,x),.12f*(1-Gl(0,.15f,x))-1.0f*Gl(.45f,1,x),bg)*g; } n.T=1; }
			else { n.Lot=false; float piC=!le?-1.22f*kc:-.05f*kc; piC-=wsp*.74f*(1-kc)+przys*.0f; if(n.T>=1){ float od=n.W.DistanceTo(dom),dk=K.Zaw(kC-n.Kat); var dr=R[le?0:1].N_; if((od>.10f||MathF.Abs(dk)>.42f||(n.Tr&&od>.035f))&&dr.T>=.72f){ n.T=0; n.S0=n.W; n.K0=n.Kat; n.Tr=false; } n.H*=1-ku(12); n.Pi+=(piC-n.Pi)*ku(kc>.01f?5:9); }
				if(n.T<1){ n.T=Mn(1,n.T+dt/.38f); float e=Gl(0,1,n.T); n.W=n.S0.Lerp(dom,e); n.Kat=n.K0+K.Zaw(kC-n.K0)*e; n.H=Sin(n.T*MathF.PI)*.035f; n.Pi+=(-.25f*Sin(n.T*MathF.PI)+piC*e-n.Pi)*ku(18); if(n.T>=1) NaKrok?.Invoke(G(n.W),.25f); } } n.W.Z=poz.Z; }
		// ---- tulow
		float fl=faz*MathF.Tau; oddf+=dt*(1.55f+1.5f*wy+1.2f*bg); float od_=Sin(oddf)*(1+1.6f*wy+bg),mw=Mowi?1:0,prz=(st_*.016f+(D.Id.Sum(x=>(int)x)%2==0?1:-1)*.012f*(ps.Noga-.5f))*(1-g)*stoi*(1-wy); var a0=DoL(L_.N_.W); var b0=DoL(P_.N_.W); float mx=0,my=0; { float w=(1-g)*(1-si); mx=((a0.X+b0.X)/2-.01f)*w*Mix(.8f,.75f,kc); my=(a0.Y+b0.Y)/2*w*.8f; }
		float yl=K.Zaw((K.Zaw(L_.N_.Kat-obr-.13f)+K.Zaw(P_.N_.Kat-obr+.13f))*.5f)*(1-g)*.55f; obP+=(Og(yl,-.6f,.6f)-obP)*ku(10); // miednica zostaje za stopami przy skrecie w miejscu
		// siegniecie: pochylenie, skret, przysiad, palce stop
		float br=0,skC=0,wys=0,nis=0; int nk=0; foreach(var a in R) if(a.Cel is Transform3D c0){ var c=DoL(Z(c0.Origin)); var S=BP[a.Up]; float d=c.DistanceTo(S); br=nk==0?d-(a.a+a.b+.05f)*.97f:Mx(br,d-(a.a+a.b+.05f)*.97f); skC+=(MathF.Atan2(c.Y,Mx(.12f,c.X))-a.z*.28f)*Og(d/.6f,0,1)*.42f; wys=Mx(wys,c.Z-S.Z); nis=Mn(nis,c.Z-S.Z); nk++; }
		float lim=Mix(Mix(Mix(.50f,.62f,si),1.0f,kc),1.45f,pc)*(1-.7f*wy*(1-pc)*(1-kc)); goS+=(Gl(.08f,.36f,wys)-goS)*ku(5); float bazP=pc*.55f+kc*.12f; if(nk>0){ poch+=(br>0?br*Mix(7,4,goS):br<-.01f?br*5:0)*dt*(pc>.3f?1.4f:1); przys+=(br>0&&nis<-.35f&&poch>lim*.7f?br*6:br<-.02f?br*3:0)*dt; wsp+=((br>-.01f?goS:br<-.06f?0:wsp)-wsp)*ku(4); } else { poch+=(bazP-poch)*ku(3.5f); przys-=przys*ku(3.5f); wsp-=wsp*ku(4); } poch=Og(poch,pc*.25f,Mix(lim,.26f,goS)); przys=Og(przys,0,Mix(.10f,.42f,Mx(pc,kc*.3f)))*(1-si); skr+=(Og(skC,-.75f,.75f)-skr)*ku(4); pochG+=(poch-pochG)*ku(16); float po=pochG,duz=Gl(.35f,1.2f,po);
		float zS=WysSiedziska+.090f*H-Zh-D.Podeszwa*0; var P=new Vector3(mx+.02f*g+.03f*bg-(po*(.05f+.13f*duz)+.035f*wy)*(1-si)*(1-.6f*kc),my+Sin(fl)*Mix(.018f,.008f,bg)*g+prz,Mix(-Cos(fl*2)*.013f,-Cos(fl*2-2.1f)*.032f-.035f,bg)*g-.012f*g-po*.02f*(1-kc)-przys-.012f*wy+wsp*.068f); P.Z=Mix(P.Z,.445f*H-Zh,kc*(1-si)); P.Z=Mix(P.Z,zS,si); P.X=Mix(P.X,.02f,si); float pr=-.10f*si+.42f*wst*(Poza==PozaCz.Siedzi?1:.9f);
		float wo=wy*(1-si)*(1-.6f*kc),lean=.03f*g+.10f*bg-.09f*wo; t[iPel]=P;
		q[iPel]=E(Sin(fl)*.035f*ps.Biodra*g*(1-bg*.4f)+prz*1.4f,lean+pr+po*(.32f+.22f*duz)*(1-si)+.10f*kc,-Cos(fl)*Mix(.07f,.10f,bg)*g+skr*.12f+obP); q[iS1]=E(-prz*1.2f-Sin(fl)*.02f*g,.02f+po*.22f+pr*-.3f-.05f*wo,Cos(fl)*Mix(.05f,.09f,bg)*g+skr*.25f-obP*.4f); q[iS2]=E(-prz*.6f,.012f+ps.Garb*.45f*(1-pc)+po*.22f+od_*.006f-.04f*wo,Cos(fl)*Mix(.05f,.09f,bg)*g+skr*.32f-obP*.35f); q[iS3]=E(-prz*.4f,-.01f+ps.Garb*.65f*(1-pc)+po*.16f*(1-.5f*duz)-od_*.010f+.02f*wo,Cos(fl)*Mix(.04f,.07f,bg)*g+skr*.31f-obP*.25f+mw*Sin(ts*1.7f)*.02f);
		int[] tul={iPel,iS1,iS2,iS3}; Fk(0); foreach(int i in tul) Fk(i);
		// ---- nogi
		float dz=0; Span<Vector3> stp=stackalloc Vector3[2]; Span<Quaternion> QF=stackalloc Quaternion[2],cY=stackalloc Quaternion[2]; Span<float> pis=stackalloc float[2];
		for(int s=0;s<2;s++){ var a=R[s]; var n=a.N_; var w=DoL(n.W); w.Z=0; float pi=n.Pi*(1-si); var y=Os(OZ,n.Kat-obr-n.Yaw0); var Q=y*Os(new Vector3(-Sin(n.Yaw0),Cos(n.Yaw0),0),-pi); var pl=pi<0?n.B:new Vector3(-.045f*Cos(n.Yaw0),-.045f*Sin(n.Yaw0),-n.A.Z); var x=new Vector3(w.X,w.Y,n.A.Z+n.H)+y*pl-Q*pl; Fk(n.U); var S=BP[n.U]; float L=(n.a+n.b)*.9965f,hx=x.X-S.X,hy=x.Y-S.Y,mz=MathF.Sqrt(Mx(.01f,L*L-hx*hx-hy*hy)); dz=Mn(dz,mz-(S.Z-x.Z)); stp[s]=x; QF[s]=Q; cY[s]=y; pis[s]=pi; }
		dzS+=(dz-dzS)*ku(dz<dzS?40:22); if(reset) dzS=dz; if(dz<0||dzS<0){ t[iPel].Z+=Mx(Mn(dz,dzS)*(1-si),-.22f); foreach(int i in tul) Fk(i); }
		for(int s=0;s<2;s++){ var a=R[s]; var n=a.N_; Fk(n.U); var S=BP[n.U]; var kp=Os(OZ,(n.Kat-obr)*.5f)*new Vector3(1,a.z*(.10f+.12f*si+.10f*pc+.3f*przys),0)+OZ*(.35f*si)-OZ*(a.z<0?kc*1.6f:-kc*.3f); var r=Ik(S,stp[s],n.a,n.b,kp); Sw(n.U,Obrot(n.Da,OY,r.A,r.h)); Sw(n.C,Obrot(n.Db,OY,r.B,r.h)); Sw(n.F,QF[s]); Sw(n.Bl,pis[s]<0?cY[s].Slerp(QF[s],.12f):QF[s]); }
		if(D.Fartuch){ float kat(Noga n){ var d=BQ[iPel].Inverse()*(BQ[n.U]*n.Da); return MathF.Atan2(d.X,Mx(.02f,-d.Z)+(d.Z>0?0:0))-MathF.Atan2(n.Da.X,-n.Da.Z); } var kf=new Vector2(kat(P_.N_),kat(L_.N_)); for(int s=0;s<2;s++){ float wl_=s==0?kf.X:kf.Y,dr=s==0?kf.Y:kf.X; var e=s==0?"r":"l"; float c=Mx(Mx(wl_,.84f*dr),-.02f); c+=.10f*Gl(.05f,.35f,c)*(1-Gl(.9f,1.3f,c)); fK[s]=reset?c:Mx(c,fK[s]-dt*3.2f); int u=I("fart_"+e),dd=I("fartd_"+e); q[u]=Os(OY,-fK[s]).Slerp(q[R[s].N_.U],Gl(.7f,1.2f,wl_)*Gl(-.05f,.25f,wl_-.84f*dr)*.85f); Fk(u); q[dd]=Os(OY,Og(fK[s]*.92f+KatyZ(BQ[iPel]).Y*-.5f,0,1.7f)); Fk(dd); } }
		Glowa_(dt,ts,mw,ku); 
		for(int s=0;s<2;s++) Reka_(R[s],dt,ts,fl,sp,si,kc,pc,mw,od_,ku);
		// ---- zapis
		Wezel.Transform=new Transform3D(new Basis(Vector3.Up,obr),G(poz)); for(int i=0;i<nb;i++){ sk.SetBonePoseRotation(i,q[i]); } sk.SetBonePosePosition(iPel,D.Off[iPel]+t[iPel]);
		Bujanie(dt); reset=false; }
	readonly float[] fK=new float[2]; readonly List<ShaderMaterial> fartM=new(); readonly Vector4[] nogiU=new Vector4[6];
	/// Postawa osoby: garb, uniesienie barkow, wysuniecie barkow, glowa w przod, rozstaw stop, odwiedzenie rak, kolysanie bioder, przechyl na jedna noge
	readonly record struct Postawa(float Garb,float Barki,float Przod,float Szyja,float Stopy,float Rece,float Biodra,float Noga);
	static Postawa PostawaOd(string id)=>id switch{ "groomer"=>new(.02f,.01f,0,.03f,1,.0f,1.1f,.9f), "k1"=>new(-.03f,-.02f,-.04f,0,.85f,-.01f,1.35f,1.3f), "k2"=>new(.05f,.0f,.04f,.05f,1.05f,.02f,1.1f,.6f), "k3"=>new(-.05f,-.03f,-.06f,-.02f,.95f,.01f,1.2f,1.1f), "k4"=>new(.17f,.03f,.12f,.14f,.95f,.0f,.7f,.4f), "k5"=>new(.04f,.05f,.08f,.05f,.75f,-.02f,.9f,1.2f), "k6"=>new(-.04f,-.04f,-.05f,0,1.1f,.01f,1.2f,1.4f), "k7"=>new(.02f,.0f,-.02f,.02f,1.35f,.022f,.45f,.8f), "k8"=>new(.12f,.02f,.08f,.11f,1.2f,.03f,.5f,.6f), "a1"=>new(-.02f,-.03f,-.03f,0,.9f,.0f,1.2f,1.2f), "a2"=>new(.07f,.03f,.05f,.06f,1.05f,.03f,1.0f,.5f), "a3"=>new(-.04f,-.05f,-.06f,-.01f,1.15f,.015f,1.1f,1.0f), "kurier"=>new(.03f,.01f,.02f,.03f,1.25f,.04f,.5f,1.0f), "robotnik"=>new(.09f,.04f,.07f,.07f,1.45f,.06f,.4f,.7f), _=>new(0,0,0,0,1,0,1,1) };
	Postawa ps;
	public float KameraDo=0;
	void Glowa_(float dt,float ts,float mw,Func<float,float> ku){
		q[iNeck]=Quaternion.Identity; Fk(iNeck); float yw=Sin(ts*.23f)*.12f+Sin(ts*.11f+3)*.14f,pt=.03f; Vector3? c_=Patrz is Vector3 pz?DoL(Z(pz)):null; bool reka=false; if(c_==null) foreach(var a in R) if(a.Cel is Transform3D x&&c_==null){ c_=DoL(Z(x.Origin)); reka=true; } var Hp=BP[iNeck]; if(c_ is Vector3 c1){ var c=c1-Hp; c.Z-=.16f*H; yw=MathF.Atan2(c.Y,c.X); pt=-MathF.Atan2(c.Z,MathF.Sqrt(c.X*c.X+c.Y*c.Y)); if(MathF.Abs(yw)>2.5f) yw=MathF.Sign(yw)*.5f; }
		float hy=Og(yw,-1.2f,1.2f),hp=Og(pt,-.55f,1.0f); gY+=(hy*.86f-gY)*ku(4.2f); gP+=(hp*.82f-gP)*ku(4.2f); if(reset){ gY=hy*.86f; gP=hp*.82f; } var tb=KatyZ(BQ[iS3]); float ny=Og(gY-tb.Z,-1.25f,1.25f),np=Og(gP-tb.Y,-1.1f,.8f),kiw=mw*(Sin(ts*2.9f)*.022f+Sin(ts*5.3f)*.012f+Mx(0,Sin(ts*.9f))*Sin(ts*7)*.02f);
		q[iNeck]=E(-tb.X*.4f,np*.42f+ps.Szyja+ps.Garb*.35f,ny*.42f); Fk(iNeck); float gx=Sin(ts*.37f)*.03f+mw*Sin(ts*1.9f)*.03f-ny*.06f; Sw(iHead,E(gx,tb.Y+np+kiw,tb.Z+ny));
		sak-=dt; if(sak<0){ sak=K.Losuj(.35f,1.9f); if(Patrz!=null&&!reka&&K.Losuj(0,1)<.75f){ int w=K.Los.Next(3); sx=(w-1)*.030f; sy=w==1?.045f:0; } else { sx=K.Losuj(-.05f,.05f)*(Patrz==null?2.2f:1); sy=K.Losuj(-.03f,.03f); } } float gy=tb.Z+ny,gp=tb.Y+np; eY+=(Og(yw-gy,-.55f,.55f)+sx-eY)*ku(32); eP+=(Og(pt-gp,-.35f,.40f)+sy-eP)*ku(32); q[iOkoL]=E(0,eP,eY-.012f); q[iOkoP]=E(0,eP,eY+.012f); Fk(iOkoL); Fk(iOkoP);
		Mimika(dt,ts,mw,gp,ku); }
	readonly Dictionary<string,float> mor=new(); void M(string n,float v){ v=Og(v,0,1.2f); mor[n]=v; foreach(var x in sia) if(x.mo!=null&&x.mo.TryGetValue(n,out int i)) x.m.SetBlendShapeValue(i,v); }
	float vA,vO,vE,vM,brw,syl,sT; int sN;
	void Mimika(float dt,float ts,float mw,float gp,Func<float,float> ku){
		mr-=dt; if(mr<0){ mr=K.Los.Next(6)==0?.28f:K.Losuj(1.8f,5.2f); mrT=0; } float mg=0; if(mrT>=0){ mrT+=dt; mg=mrT<.07f?Gl(0,.07f,mrT):1-Gl(.09f,.22f,mrT); if(mrT>.22f) mrT=-1; }
		// mowa: losowe sylaby (A/O/E/M) z pauzami miedzy frazami
		syl-=dt; if(syl<0){ syl=K.Losuj(.09f,.19f); sN--; if(sN<-K.Losuj(2,6)) sN=K.Los.Next(5,16); bool m=mw>0&&sN>0; int w=K.Los.Next(5); float s=K.Losuj(.55f,1); vA=m?(w==0||w==1?s*.62f:w==2?.22f:w==3?.28f:0):0; vO=m&&w==2?s*.75f:0; vE=m&&w==3?s*.6f:0; vM=m&&w==4?.5f:0; brw=m&&K.Losuj(0,1)<.18f?K.Losuj(.3f,.8f):K.Losuj(0,1)<.3f?0:brw; if(mw==0) brw=0; }
		void d(ref float x,float c,float k)=>x+=(c-x)*ku(k); d(ref cA,vA,20); d(ref cO,vO,16); d(ref cE,vE,16); d(ref cM,vM,22); d(ref cB,brw,5); { float u0=Og(Usmiech,-1,1); u0+=.20f*Og(1-MathF.Abs(u0)*1.3f,0,1)*Gl(-.35f,-.05f,u0); usm+=(u0-usm)*ku(4.5f); } float ra=Mx(0,usm),zl=Mx(0,-usm),mig=1+.10f*Sin(ts*.7f)+.06f*Sin(ts*1.9f);
		M("mrugnij",mg+Gl(.20f,.75f,gp+eP)*.42f*(1-mg)); M("usta",cA+ra*Gl(.55f,1,ra)*.10f+.02f*wy); M("usmiech",ra*mig*(1-.35f*cO)); M("smutek",zl*Gl(0,.45f,zl)*(1-Gl(.5f,1,zl)*.85f)); M("zlosc",Gl(.35f,1,zl)*mig+wy*.18f); M("brwi",cB*.6f+ra*.12f); M("oo",cO); M("ee",cE); M("wargi",cM+Gl(.6f,1,zl)*.35f*(1-mw)); M("poliki",ra*.7f+wy*.25f); }
	float cA,cO,cE,cM,cB;
	void Reka_(Ramie a,float dt,float ts,float fl,float sp,float si,float kc,float pc,float mw,float od_,Func<float,float> ku){
		float z=a.z; var cT=a.Cel is Transform3D x0_?(Vector3?)DoL(Z(x0_.Origin)):null; int zr=cT!=null?1:GestAkt(a)?2:0; float awC=zr>0?1:0; a.Aw+=(awC-a.Aw)*ku(6); float w=Gl(0,1,a.Aw); a.Ch+=((zr==1?a.ChC:zr==2?gCh:Mix(.26f,.45f,bg))-a.Ch)*ku(12); float c=a.Ch;
		Vector3 gX=default,gZ=default; if(zr==2){ var gt=GestCel(a,ts); cT=gt.p; gX=gt.x; gZ=gt.z; }
		var S0=BP[a.Up]; float cu=(-.11f+ps.Barki)*(1-w)-.05f*wy,cf=ps.Przod*(1-w); if(cT is Vector3 e0){ var e=e0-S0; cu=Og((e.Z+.10f)*.7f,-.05f,.48f)*w+(-.11f+ps.Barki)*(1-w)-.04f*wy; cf=Og(e.X*.42f-.02f,-.05f,.32f)*w+ps.Przod*(1-w); }
		q[a.Cl]=E(z*(cu+.012f*od_),0,-z*cf); Fk(a.Cl); Fk(a.Up); var S=BP[a.Up]; var TQ=BQ[iS3]; var pw=Os(OZ,skr*.7f)*new Vector3(-1,z*.42f,-.12f);
		// reka swobodna
		float hu=Sin(fl+(z>0?MathF.PI:0))*.17f*g*Mn(1.2f,sp+.2f),dlr=a.a+a.b; var wis=new Vector3(.045f+hu,z*(.088f+.02f*g+ps.Rece),-dlr*(.965f-.03f*g-.075f*MathF.Abs(hu))); wis=wis.Lerp(new Vector3(.17f+hu*.62f,z*.01f,-.215f+hu*.42f),bg);
		if(pc>.01f||poch>.3f) wis+=new Vector3(.06f*Mx(pc,poch),0,0); wis=wis.Lerp(new Vector3(.31f,-z*.03f,-.40f),Mx(si,kc*.9f)); if(mw>0&&zr==0&&sp<.4f){ float m=(z<0?Gl(.0f,.7f,Sin(ts*.8f)):Gl(.35f,.95f,Sin(ts*.53f+2)))*(1-.45f*si); wis=wis.Lerp(new Vector3(.25f+.04f*Sin(ts*2.3f+z),z*(.06f+.05f*Sin(ts*1.9f)),-.25f+.05f*Sin(ts*3.1f+z*2)),m*.85f); } wis=Os(OZ,skr*.7f)*wis+S;
		var fr0=Ik(S,wis,a.a,a.b,pw); var QL0=Obrot(a.Db,a.H0,fr0.B,fr0.h); Quaternion QH=QL0*Os(a.Db,-z*Mix(.35f,.9f,bg))*Os(a.K,.12f*z); if(mw>0&&zr==0) QH=QH*Os(a.Db,z*.5f*Gl(-.35f,-.2f,(wis-S).Z)); Vector3 cel=wis,pole=pw.Normalized(); var X0=(a.F*Cos(c*1.05f)+a.K*Sin(c*1.05f)).Normalized(); var off=Off(a,c);
		if(cT is Vector3 T0){ Vector3 X,Zg; if(zr==1){ var b=((Transform3D)a.Cel).Basis.Orthonormalized(); X=KierL(Z(b.X)); Zg=KierL(Z(b.Y)); } else { X=gX.Normalized(); Zg=gZ; } Zg-=X*Zg.Dot(X); Zg=Zg.Normalized(); QH=Obrot(X0,a.N,X,Zg); var pb=new Vector3(-.30f,z*.62f,-.78f).Normalized();
			(float an,float bn,float k,Vector3 B) nl=default; for(int it=0;it<2;it++){ var na=T0-QH*off; float best=1e9f; var os=(na-S).Normalized(); for(int i=-5;i<=5;i++){ float an=i*.20f; var r=Ik(S,na,a.a,a.b,Os(os,an)*pb); var QL=Obrot(a.Db,a.H0,r.B,r.h); float tn=Skret(QL.Inverse()*QH,a.Db)+z*.10f,bn=(QH*a.F).AngleTo(r.B); var El=S+r.A*a.a; float wT=Mx(0,.155f*H+.02f-z*(El.Y-BP[iS2].Y)); float k=tn*tn+bn*bn*.3f+an*an*.55f+(an-a.Sw)*(an-a.Sw)*.6f+wT*wT*60; if(k<best){ best=k; nl=(an,bn,k,r.B); } } if(it==0&&nl.bn>1.05f) QH=QH.Slerp(Obrot(a.F,a.N,nl.B,QH*a.N),Og((nl.bn-1.05f)/nl.bn,0,.8f)); }
			a.Sw+=(nl.an-a.Sw)*ku(10); if(reset) a.Sw=nl.an; cel=T0-QH*off; pole=Os((cel-S).Normalized(),a.Sw)*pb; }
		// przejscie miedzy zrodlami ruchu (luzna / chwyt / gest) od zapamietanej pozy
		if(zr!=a.Zr){ a.Zr=zr; a.sP=a.cP; a.sQ=a.cQ; a.sPol=a.cPol; a.Bl=0; a.BlC=Og(.28f+.42f*a.sP.DistanceTo(cel),.3f,.75f); } if(reset) a.Bl=1; if(a.Bl<1){ a.Bl=Mn(1,a.Bl+dt/a.BlC); float u=Gl(0,1,a.Bl); var m=a.sP.Lerp(cel,u); m+=new Vector3(.05f,z*.03f,0)*Sin(u*MathF.PI); cel=m; QH=a.sQ.Slerp(QH,u); pole=a.sPol.Lerp(pole,u).Normalized(); }
		a.cP=cel; a.cQ=QH.Normalized(); a.cPol=pole; QH=a.cQ; var r_=Ik(S,cel,a.a,a.b,pole); var QA=Obrot(a.Da,a.H0,r_.A,r_.h); var QL_=Obrot(a.Db,a.H0,r_.B,r_.h); Sw(a.Up,QA); Sw(a.Ba,BQ[a.Cl]*new Quaternion(a.Da,(BQ[a.Cl].Inverse()*r_.A).Normalized())); Sw(a.Lo,QL_); float tw=Skret(QL_.Inverse()*QH,a.Db); q[a.Sk]=Os(a.Db,tw*.88f); Fk(a.Sk); Sw(a.Ha,QH);
		// palce: k = zgiecie kolejnych stawow; przy znanym promieniu uchwytu palce oplataja walec
		float lz=.10f+.03f*Sin(ts*.9f+z); for(int p=0;p<4;p++){ float pl=zr==1?Gl(0,.12f,c):1,k0=.10f*pl+.05f*(1-pl)+.98f*c,k1=.10f*pl+1.18f*c,k2=.06f*pl+.72f*c,dr=p*.05f*(1-c)+lz*(1-w)*.8f; if(a.Gr>0&&zr==1){ float gg=Og((.034f-a.Gr)/.030f,0,1); k0=Mix(.55f,1.05f,gg); k1=Mix(.60f,1.45f,gg); k2=Mix(.40f,.95f,gg); k0=Mix(.15f,k0,Gl(0,.5f,c)); k1=Mix(.15f,k1,Gl(0,.5f,c)); k2=Mix(.1f,k2,Gl(0,.5f,c)); dr=0; } var B=a.Pal[p]; for(int i=0;i<3;i++) q[B[i]]=Os(a.PalOs[p],(i==0?k0-.05f:i==1?k1:k2)*(1+p*.05f*c)+dr); q[B[0]]=Os(a.N,-z*(1.4f-p)*.05f*(1-c))*q[B[0]]; }
		q[a.Kc[0]]=Os(a.KcOs,.10f+.45f*c); q[a.Kc[1]]=Os(a.KcOs,.08f+.30f*c); q[a.Kc[2]]=Os(a.KcOs,.05f+.55f*c);
		var X_=QH*X0; var Z_=QH*a.N; a.mB=new Basis(X_,Z_.Cross(X_),Z_); a.mP=BP[a.Ha]+QH*off; }
	// ---- drobne gesty (gdy rece wolne i postac stoi)
	int gest; float gT,gDl,gNast=6,gCh=.3f; Strona gS; 
	/// Zagraj gest: 1 poprawienie wlosow, 2 rece splecione, 3 dlon na biodrze, 4 machanie, 5 skrzyzowane rece, 6 dlon przy brodzie.
	public void Gest(int n,Strona s=Strona.Prawa,float czas=2.4f){ gest=n; gT=0; gDl=czas; gS=s; }
	bool GestAkt(Ramie a)=>gest>0&&(gest is 2 or 5||a.S==gS)&&Poza!=PozaCz.Kuca&&g<.35f;
	(Vector3 p,Vector3 x,Vector3 z) GestCel(Ramie a,float ts){ float z=a.z; var Q=BQ[iS3]; var C=BP[iS3]; Vector3 L(float x,float y,float h)=>C+Q*(new Vector3(x,y,h)*H); var He=BP[iHead]; var HQ=BQ[iHead]; float m=Sin(gT*5); gCh=.3f; switch(gest){
		case 1: gCh=.25f; { float u=Gl(.3f,gDl-.3f,gT); return (He+HQ*(new Vector3(.075f-.085f*u,z*(.105f+.006f*u),.075f-.03f*u)*H),HQ*new Vector3(-.75f,-z*.1f,.6f),HQ*new Vector3(.25f,z*1f,.15f)); }
		case 2: gCh=.45f; return (L(.215f,z*.022f,-.20f)-Q*new Vector3(z>0?.018f:0,0,0),Q*new Vector3(.45f,-z*.9f,-.15f),Q*new Vector3(.9f,z*.45f,.25f));
		case 3: gCh=.35f; return (BP[iPel]+BQ[iPel]*(new Vector3(.055f,z*.170f,.085f)*H),BQ[iPel]*new Vector3(.75f,-z*.35f,-.55f),BQ[iPel]*new Vector3(.25f,z*1f,.35f));
		case 4: gCh=.05f; return (L(.24f,z*(.27f+.05f*Sin(gT*9)),.22f),new Vector3(0,z*.25f*Sin(gT*9),1),new Vector3(-1,0,.1f));
		case 5: gCh=.35f; return z>0?(L(.175f,-.115f,-.035f),Q*new Vector3(.15f,-1,.25f),Q*new Vector3(.95f,.2f,.15f)):(L(.150f,.105f,-.085f),Q*new Vector3(.1f,1,.10f),Q*new Vector3(.95f,-.1f,.25f));
		default: gCh=.55f; return (He+HQ*(new Vector3(.145f,z*.018f,-.055f)*H),HQ*new Vector3(-.15f,-z*.35f,.9f),HQ*new Vector3(.8f,z*.45f,0)); } }
	void Gesty(float dt){ if(gest>0){ gT+=dt; if(gT>gDl||R.Any(a=>a.Cel!=null)||Predkosc>.3f) gest=0; return; } gNast-=dt; if(gNast<0){ gNast=K.Losuj(5,14); if(R.All(a=>a.Cel==null)&&Predkosc<.05f&&Poza==PozaCz.Stoi&&AutoGesty){ int n=Usmiech<-.4f?K.Wyb(new[]{3,5,5}):K.Wyb(new[]{1,2,2,3,6}); Gest(n,K.Los.Next(2)==0?Strona.Prawa:Strona.Lewa,n is 2 or 5?K.Losuj(4,9):n==3?K.Losuj(3,7):K.Losuj(1.8f,2.8f)); } } }
	public bool AutoGesty{get;set;}=true;
	// ---- bujanie wlosow i tkanin: sprezyna wzgledem ruchu glowy / miednicy
	void Bujanie(float dt){ Gesty(dt); var gl=NaSw(BP[iHead]+BQ[iHead]*new Vector3(-.03f,0,-.02f)); var mi=NaSw(BP[iPel]+BQ[iPel]*new Vector3(.1f,0,-.3f)); if(reset||!bInit){ bInit=true; hO=gl; mO=mi; hP=bP=default; hV=bV=default; } void spr(ref Vector3 p,ref Vector3 v,Vector3 d,float k,float t,float mx){ if(d.Length()>.4f) d=default; p-=d*.85f; int n=Math.Max(1,(int)MathF.Ceiling(dt/.008f)); float h=dt/n; for(int i=0;i<n;i++){ v+=(-p*k-v*t)*h; p+=v*h; } p=p.LimitLength(mx); } spr(ref hP,ref hV,gl-hO,95,8.5f,.07f); spr(ref bP,ref bV,mi-mO,70,8,.07f); hO=gl; mO=mi;
		var W=new Transform3D(new Basis(Vector3.Up,obr),G(poz))*sk.Transform; Transform3D b(int i)=>W*new Transform3D(new Basis(BQ[i]),BP[i])*new Transform3D(Basis.Identity,-D.P0[i]); var mg=new Projection(b(iHead)); var mt=new Projection(b(iS3)); var bh=G(hP); bh.Y*=.35f; LiczbaWlosow(mg); foreach(var x in wl) foreach(var m in new[]{x.mo,x.mc}){ m.SetShaderParameter("mg",mg); m.SetShaderParameter("mt",mt); m.SetShaderParameter("buj",bh); }
		if(fartM.Count>0){ var r=D.PromNog; for(int s=0;s<2;s++){ var n=R[s].N_; Vector4 v(int i,float w){ var p=BP[i]; return new(p.X,p.Y,p.Z,w); } nogiU[s*3]=v(n.U,r.X); nogiU[s*3+1]=v(n.C,r.Y); nogiU[s*3+2]=v(n.F,r.Z); } foreach(var m in fartM) m.SetShaderParameter("nogi",nogiU); }
		var bt=G(bP); bt.Y*=.2f; foreach(var m in bujane) m.SetShaderParameter("buj",bt);
		// pacha: cien wypieczony przy opuszczonej rece znika po jej podniesieniu
		for(int i=0;i<2;i++){ var a=R[i]; var u=(sk.GetBoneGlobalPose(a.Lo).Origin-sk.GetBoneGlobalPose(a.Up).Origin).Normalized(); float w=Gl(-.80f,-.05f,u.Z); if(MathF.Abs(w-pachaW[i])<.01f) continue; pachaW[i]=w; var o=sk.GetBoneGlobalRest(a.Up).Origin; foreach(var m in bujane) m.SetShaderParameter(i==0?"pacha0":"pacha1",new Vector4(o.X,o.Y*.93f,o.Z-.075f,w)); } }
	readonly float[] pachaW={-1,-1};
}
