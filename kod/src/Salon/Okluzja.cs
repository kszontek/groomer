// Miekki cien otoczenia od ruchomych cial: kapsuly (zwierzeta, ludzie, rzeczy) w siatce komorek -> shadery stat i rzecz (okluzja.gdshaderinc)
using Godot; using System; using System.Collections.Generic;
namespace Groomer;
public partial class Salon{
	public const int OkN=512,OkX=60,OkZ=51,OkW=4,OkM=6; const float OkK=.25f; static readonly Vector3 OkMin=new(-6.3f,0,-5.65f); static readonly float[] OkP={.42f,.80f,1.25f}; // granice pieter
	struct Kaps{ public Vector3 A,B; public float R,Z; public bool Zywa; }
	static Image okI,okS; static ImageTexture okTI,okTS; static readonly byte[] okBI=new byte[OkN*2*16],okBS=new byte[OkX*OkM*OkZ*OkW*8];
	readonly List<Kaps> okL=new(),okObce=new(); readonly byte[] okIle=new byte[OkX*OkZ*OkW],okIleR=new byte[OkX*OkZ*OkW],okBSR=new byte[OkX*OkM*OkZ*OkW*8]; readonly List<Kaps> okR=new(); bool okZmiana=true; static readonly List<ShaderMaterial> okMat=new(); /* do pomiarow */ internal static void OkMoc(float m){ foreach(var x in okMat) x.SetShaderParameter("okl_moc",m); } readonly List<ICzlowiek> okLudzie=new(); IRzeczy okRz; readonly Dictionary<IRzecz,(Transform3D t,Kaps k,bool jest,bool rusza)> okRzecz=new(); int okKl; public int OkluderyIle=>okL.Count+okR.Count; public int OkluderyMax=>System.Linq.Enumerable.Max(okIle); public double OkluderyMs{get;private set;}
	static bool okPodp; static Salon okJa;
	/// Wlasny okluder na te klatke (kula albo kapsula, swiat, metry). Wolac co klatke; zwierzeta, ludzie i rzeczy podpinaja sie same.
	public void Okluder(Vector3 srodek,float r)=>Okluder(srodek,srodek,r);
	public void Okluder(Vector3 a,Vector3 b,float r)=>okObce.Add(new Kaps{A=a,B=b,R=r,Z=MathF.Min(6*r,1.1f),Zywa=true});
	internal static void OkTekstury(ShaderMaterial m){
		if(okI==null){ for(int i=0;i<okBS.Length;i+=2) BitConverter.TryWriteBytes(okBS.AsSpan(i),(Half)(-1)); okI=Image.CreateFromData(OkN,2,false,Image.Format.Rgbaf,okBI); okTI=ImageTexture.CreateFromImage(okI); okS=Image.CreateFromData(OkX*OkM,OkZ*OkW,false,Image.Format.Rgbah,okBS); okTS=ImageTexture.CreateFromImage(okS); }
		okMat.Add(m); m.SetShaderParameter("okl",okTI); m.SetShaderParameter("okl_s",okTS); m.SetShaderParameter("okl_moc",Fa("okl",2f)); m.SetShaderParameter("kol",Fa("kol",.6f)); m.SetShaderParameter("kol_od",Fa("kolod",.7f)); m.SetShaderParameter("okl_ost",Fa("oklO",1.7f)); }
	void PodepnijOkludery(){ okJa=this; if(okPodp) return; okPodp=true;
		if(Fabryka.Czlowiek!=null){ var f=Fabryka.Czlowiek; Fabryka.Czlowiek=async (n,id)=>{ var c=await f(n,id); if(c!=null) okJa?.okLudzie.Add(c); return c; }; }
		if(Fabryka.Rzeczy!=null){ var f=Fabryka.Rzeczy; Fabryka.Rzeczy=async (n,s)=>{ var r=await f(n,s); if(okJa!=null) okJa.okRz=r; return r; }; } }
	static bool Zyje(Node3D n)=>n!=null&&IsInstanceValid(n)&&!n.IsQueuedForDeletion()&&n.IsInsideTree()&&n.IsVisibleInTree();
	// zwierze tylko przez IZwierze (bez kosci): chwyty = spod klatki i zadu, Pazury = lapy, Obroza + Uszy = szyja i glowa, strefa "ogon"
	sealed class ZwOkl{ public string[] L; public Vector3[] R,W; public float Szer; public Vector3 Poz; public float Obr; public int Nr; } readonly Dictionary<IZwierze,ZwOkl> okZw=new();
	void Zw(IZwierze z){ if(!okZw.TryGetValue(z,out var o)){ var g=z.Pazury(); var n=new List<string>(); var r=new List<Vector3>(); if(g!=null) foreach(var x in System.Linq.Enumerable.GroupBy(g,q=>q.lapa)){ var c=Vector3.Zero; int k=0; foreach(var q in x){ c+=q.rest; k++; } n.Add(x.Key); r.Add(c/k); }
			if(z.Strefy!=null) foreach(var q in z.Strefy) if(q.Nazwa=="ogon"){ n.Add("ogon"); r.Add(q.C); } okZw[z]=o=new ZwOkl{L=n.ToArray(),R=r.ToArray(),W=new Vector3[r.Count],Szer=MathF.Min(z.Wymiar.Size.Z,z.Wymiar.Size.X),Nr=okZw.Count}; o.Poz=Vector3.One*1e6f; }
		var t=z.Wezel.GlobalTransform; bool ruch=o.Poz.DistanceSquaredTo(z.Poz)>1e-7f||MathF.Abs(o.Obr-z.Obr)>1e-4f; if(ruch||(okKl+o.Nr*2)%10==0){ var iv=t.AffineInverse(); for(int i=0;i<o.R.Length;i++) o.W[i]=iv*z.Swiat(o.R[i]); o.Poz=z.Poz; o.Obr=z.Obr; } // Swiat() liczy skore, wiec stojace zwierze co 10 klatek
		void D(Vector3 a,Vector3 b,float r)=>okL.Add(new Kaps{A=a,B=b,R=r,Z=MathF.Min(6*r,1.1f),Zywa=true});
		var (kl,zd)=z.PunktyChwytu(); var os=(kl-zd).Normalized(); var gora=(Vector3.Up-os*os.Y); gora=gora.LengthSquared()>.05f?gora.Normalized():Vector3.Up; float w=o.Szer*.5f,tu=w*Fa("okT",.80f),l=w*Fa("okL",.30f); var k1=kl+gora*tu*.9f; var z1=zd+gora*tu*.9f; D(z1,k1,tu);
		var sz=z.Obroza.Origin; var (u1,u2)=z.Uszy(); D(sz,(u1+u2)/2,tu*.62f);
		for(int i=0;i<o.R.Length;i++){ var p=t*o.W[i]; if(o.L[i]=="ogon"){ D(zd+gora*tu,p,l*.7f); continue; } bool przod=p.DistanceSquaredTo(kl)<p.DistanceSquaredTo(zd); if(o.L[i].StartsWith("palp")) przod=true; else if(o.L[i].StartsWith("palt")) przod=false; var c=przod?k1:z1; var bok=(p-c)-os*(p-c).Dot(os); bok.Y=0; if(bok.LengthSquared()>tu*tu*.4f) bok=bok.Normalized()*tu*.63f;
			var st=p with{Y=p.Y+l*.55f}; var tyl=c-p; tyl.Y=0; if(tyl.Length()>l*1.6f) tyl=tyl.Normalized()*l*1.6f; D(st,st+tyl,l); D(st+tyl*.6f,c+bok-gora*tu*.3f,l*(przod?1:1.35f)); } }
	void Cz(Czlowiek c){ void D(string a,string b,float r,float ku=0){ var p=c.Kosc(a).Origin; var q=c.Kosc(b).Origin; if(ku!=0) q+=(q-p).Normalized()*ku; okL.Add(new Kaps{A=p,B=q,R=r,Z=MathF.Min(6*r,1.1f),Zywa=true}); }
		D("pelvis","spine_03",.135f); D("spine_03","neck_01",.14f); D("neck_01","head",.09f,.05f);
		foreach(var s in new[]{"_l","_r"}){ D("thigh"+s,"calf"+s,.078f); D("calf"+s,"foot"+s,.055f); var a=c.Kosc("foot"+s).Origin; var b=c.Kosc("ball"+s).Origin; var k=(b-a) with{Y=0}; k=k.Normalized(); float y=b.Y+.03f; okL.Add(new Kaps{A=(a-k*.035f) with{Y=MathF.Min(a.Y,y)},B=b+k*.045f+new Vector3(0,y-b.Y,0),R=.056f,Z=.42f,Zywa=true}); D("upperarm"+s,"lowerarm"+s,.045f); D("lowerarm"+s,"hand"+s,.036f,.06f); } }
	static Kaps ZRamy(Aabb r,Transform3D t){ var s=r.Size; int d=s.X>=s.Y?(s.X>=s.Z?0:2):(s.Y>=s.Z?1:2); float a=d==0?s.Y:s.X,b=d==2?s.Y:s.Z,ra=MathF.Max(.006f,MathF.Min(a,b)*.38f+MathF.Max(a,b)*.12f); if(s[d]>7*ra) ra=MathF.Min(a,b)*.22f; ra=Math.Clamp(ra,.006f,.24f); float pol=MathF.Max(0,s[d]/2-ra); var o=Vector3.Zero; o[d]=pol; var c=r.GetCenter(); return new Kaps{A=t*(c-o),B=t*(c+o),R=ra,Z=MathF.Min(4.5f*ra,.6f)}; }
	void RzeczyOkl(){ var l=okRz?.Lista??Array.Empty<IRzecz>(); for(int i=0;i<l.Count;i++) if(l[i] is Rzecz x){ bool ma=okRzecz.TryGetValue(x,out var e); if(ma&&!e.rusza&&(i+okKl)%16!=0) continue;
			if(!IsInstanceValid(x.Cialo)) continue; var t=x.Cialo.GlobalTransform; bool jest=x.Slot<0&&!x.Trzymana&&x.Ram.Size.Length()>.07f&&x.Cialo.IsVisibleInTree(),rusza=ma&&!t.IsEqualApprox(e.t); if(!ma||rusza||jest!=e.jest) okZmiana=true; okRzecz[x]=(t,jest?ZRamy(x.Ram,t):default,jest,rusza); }
		if(!okZmiana) return; okZmiana=false; okR.Clear(); foreach(var k in okMeb) if(okR.Count<OkR) okR.Add(k); foreach(var e in okRzecz.Values) if(e.jest&&okR.Count<OkR) okR.Add(e.k); System.Runtime.InteropServices.MemoryMarshal.Cast<byte,Half>(okBSR.AsSpan()).Fill((Half)(-1)); Array.Clear(okIleR); Wpisz(okR,OkN-OkR,okBSR,okIleR,14); }
	const int OkR=320; // rzeczy zajmuja koniec tabeli, zywe poczatek
	void Wpisz(List<Kaps> l,int baza,byte[] bs,byte[] ile,int limit){ var S=System.Runtime.InteropServices.MemoryMarshal.Cast<byte,Half>(bs.AsSpan()); var I=System.Runtime.InteropServices.MemoryMarshal.Cast<byte,float>(okBI.AsSpan());
		for(int i=0;i<l.Count;i++){ var k=l[i]; int nr=baza+i,o=nr*4,p=(OkN+nr)*4; I[o]=k.A.X; I[o+1]=k.A.Y; I[o+2]=k.A.Z; I[o+3]=k.R; I[p]=k.B.X; I[p+1]=k.B.Y; I[p+2]=k.B.Z; I[p+3]=k.Zywa?k.Z:-k.Z;
			float ax=(k.A.X-OkMin.X)/OkK,az=(k.A.Z-OkMin.Z)/OkK,ux=(k.B.X-k.A.X)/OkK,uz=(k.B.Z-k.A.Z)/OkK,Z=k.Z/OkK,uu=ux*ux+uz*uz,g=(Z+.71f)*(Z+.71f),y0=MathF.Min(k.A.Y,k.B.Y)-k.Z,y1=MathF.Max(k.A.Y,k.B.Y)+k.Z; int x0=Math.Max(0,(int)MathF.Floor(MathF.Min(ax,ax+ux)-Z)),x1=Math.Min(OkX-1,(int)MathF.Floor(MathF.Max(ax,ax+ux)+Z)),z0=Math.Max(0,(int)MathF.Floor(MathF.Min(az,az+uz)-Z)),z1=Math.Min(OkZ-1,(int)MathF.Floor(MathF.Max(az,az+uz)+Z));
			for(int z=z0;z<=z1;z++) for(int x=x0;x<=x1;x++){ float dx=x+.5f-ax,dz=z+.5f-az,t=uu<1e-6f?0:Math.Clamp((dx*ux+dz*uz)/uu,0,1); dx-=ux*t; dz-=uz*t; if(dx*dx+dz*dz>g) continue;
				for(int w=0;w<OkW;w++){ if(w>0&&y1<OkP[w-1]||w<OkW-1&&y0>OkP[w]) continue; int q=(w*OkZ+z)*OkX+x; if(ile[q]<limit) S[q*OkM*4+ile[q]++]=(Half)nr; } } } }
	void KrokOkluzji(){ if(okI==null) return; ulong t0=Time.GetTicksUsec(); okKl++; okL.Clear(); okL.AddRange(okObce); okObce.Clear();
		foreach(var z in Zwierzyniec.L) if(Zyje(z?.Wezel)) Zw(z); if(okKl%300==0) foreach(var z in new List<IZwierze>(okZw.Keys)) if(!IsInstanceValid(z.Wezel)) okZw.Remove(z); okLudzie.RemoveAll(c=>!IsInstanceValid(c.Wezel)); foreach(var c in okLudzie) if(c is Czlowiek q&&Zyje(q.Wezel)) Cz(q); if(okL.Count>OkN-OkR) okL.RemoveRange(OkN-OkR,okL.Count-OkN+OkR);
		RzeczyOkl(); Buffer.BlockCopy(okBSR,0,okBS,0,okBS.Length); Buffer.BlockCopy(okIleR,0,okIle,0,okIle.Length); Wpisz(okL,0,okBS,okIle,OkM*4);
		okI.SetData(OkN,2,false,Image.Format.Rgbaf,okBI); okTI.Update(okI); okS.SetData(OkX*OkM,OkZ*OkW,false,Image.Format.Rgbah,okBS); okTS.Update(okS); OkluderyMs=(Time.GetTicksUsec()-t0)/1000.0; }
}
