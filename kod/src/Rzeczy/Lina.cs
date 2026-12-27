// Kabel, waz, smycz: Verlet na 60 Hz + rura liczona w shaderze (punkty w teksturze). Spi, gdy nic sie nie rusza.
using Godot; using System; using System.Runtime.InteropServices;
namespace Groomer;
public sealed class Lina{
	public readonly MeshInstance3D W; public readonly int N; public readonly float Dl; readonly float s,r; readonly Vector3[] p,o; readonly float[] buf; readonly ImageTexture tx; Image im; readonly ShaderMaterial mt; readonly Kolumny kol; float cz; int cisza; bool zyje; Vector3 ha,hb;
	public float Sztywnosc=.10f, Tarcie=.55f, Naprezenie; public int Luk; /*>0: najmniejszy promien giecia mierzony na tylu ogniwach, luz uklada sie w lagodny luk zamiast w zygzak*/ Vector3 da,db; public Vector3[] P=>p;
	/// sprezyna>0: kabel spiralny o tym promieniu zwojow; zebra: zeberka weza
	public Lina(Node rodzic,Kolumny k,float dl,float promien,Vector3 kolor,float ro=.5f,float me=0,float sprezyna=0,float zebra=0,float odst=.05f,bool plaska=false){ kol=k; Dl=dl; r=promien; N=Math.Max(6,(int)MathF.Round(dl/odst)); s=dl/N; p=new Vector3[N+1]; o=new Vector3[N+1]; buf=new float[(N+1)*4]; 
		int pier=sprezyna>0?N*28:N*(zebra>0?5:3),S=sprezyna>0?5:zebra>0?12:8; var V=new Vector3[(pier+1)*S]; var U=new Vector2[V.Length]; var ix=new int[pier*S*6]; int q=0; for(int i=0;i<=pier;i++) for(int j=0;j<S;j++){ U[i*S+j]=new((float)i/pier,(float)j/S); V[i*S+j]=new(i*.001f,j*.001f,0); if(i<pier){ int a=i*S+j,b=i*S+(j+1)%S; ix[q++]=a; ix[q++]=a+S; ix[q++]=b; ix[q++]=b; ix[q++]=a+S; ix[q++]=b+S; } }
		var ar=new Godot.Collections.Array(); ar.Resize((int)Mesh.ArrayType.Max); ar[(int)Mesh.ArrayType.Vertex]=V; ar[(int)Mesh.ArrayType.TexUV]=U; ar[(int)Mesh.ArrayType.Index]=ix; var m=new ArrayMesh(); m.AddSurfaceFromArrays(Mesh.PrimitiveType.Triangles,ar); m.CustomAabb=new Aabb(new Vector3(-3,-1,-8),new Vector3(16,5,14));
		im=Image.CreateEmpty(N+1,1,false,Image.Format.Rgbaf); tx=ImageTexture.CreateFromImage(im); mt=new ShaderMaterial{Shader=Materialy.Sh("lina")}; mt.SetShaderParameter("pkt",tx); mt.SetShaderParameter("ile",N); mt.SetShaderParameter("r",r); mt.SetShaderParameter("kol",kolor); mt.SetShaderParameter("ro",ro); mt.SetShaderParameter("me",me); mt.SetShaderParameter("spr",sprezyna); mt.SetShaderParameter("zwoje",dl/ .0105f*(sprezyna>0?.55f:0)); mt.SetShaderParameter("zeb",zebra>0?dl/zebra:0f); mt.SetShaderParameter("plaska",plaska?1f:0f); W=new MeshInstance3D{Mesh=m,MaterialOverride=mt,TopLevel=true}; rodzic.AddChild(W); }
	public bool Widac{ get=>W.Visible; set{ if(W.Visible==value) return; W.Visible=value; if(!value) zyje=false; } }
	public void Start(Vector3 a,Vector3 b){ float d=a.DistanceTo(b),zw=MathF.Sqrt(MathF.Max(0,Dl*Dl-d*d))*.5f; for(int i=0;i<=N;i++){ float t=(float)i/N; var v=a.Lerp(b,t)+Vector3.Down*zw*4*t*(1-t)*.6f; v.Y=MathF.Max(v.Y,r); p[i]=o[i]=v; } ha=a; hb=b; zyje=true; cisza=0; }
	/// a,b = konce; ka,kb = kierunki wyjscia (dlugosc 0 = wolny)
	public void Krok(double dt,Vector3 a,Vector3 b,Vector3 ka=default,Vector3 kb=default){ if(!Widac) return; if(!zyje||a.DistanceTo(ha)>1.5f||b.DistanceTo(hb)>1.5f){ Start(a,b); for(int i=0;i<40;i++) Sym(a,b,ka,kb); Wyslij(); }
		bool ruch=a.DistanceSquaredTo(ha)>1e-9f||b.DistanceSquaredTo(hb)>1e-9f; if(ruch) cisza=0; else if(cisza>40) return; cz+=(float)dt; int m=Math.Min(3,(int)(cz*60)); if(m<=0) return; cz=m==3?0:cz-m/60f; var a0=ha; var b0=hb; for(int i=1;i<=m;i++){ float t=(float)i/m; Sym(a0.Lerp(a,t),b0.Lerp(b,t),ka,kb); } ha=a; hb=b; float e=0; for(int i=0;i<=N;i++) e=MathF.Max(e,p[i].DistanceSquaredTo(o[i])); cisza=e<4e-7f?cisza+1:0; Wyslij(); }
	void Sym(Vector3 a,Vector3 b,Vector3 ka,Vector3 kb){ const float g=9.8f/3600; for(int i=1;i<N;i++){ var v=p[i]-o[i]; bool lezy=kontakt!=null&&kontakt[i]; v*=lezy?Tarcie:.968f; float l=v.Length(); if(l>.09f) v*=.09f/l; o[i]=p[i]; p[i]+=v; p[i].Y-=g; }
		void U(int i,Vector3 x){ p[i]=x; o[i]=x; } U(0,a); U(N,b); if(ka!=default) U(1,a+ka*s); if(kb!=default) U(N-1,b+kb*s); int i0=ka!=default?1:0,i1=kb!=default?N-1:N; kontakt??=new bool[N+1];
		for(int q=0;q<20;q++){ for(int c=0;c<N;c++){ int i=(q&1)==0?c:N-1-c; var d=p[i+1]-p[i]; float l=d.Length(); if(l<1e-7f) continue; float w0=i<=i0?0:1,w1=i+1>=i1?0:1,w=w0+w1; if(w==0) continue; d*=(l-s)/l/w; p[i]+=d*w0; p[i+1]-=d*w1; }
			if(q%3==0&&Sztywnosc>0) for(int i=i0+1;i<i1;i++) p[i]+=((p[i-1]+p[i+1])*.5f-p[i])*Sztywnosc;
			if(Luk>0) for(int k=Luk;k>1;k/=2){ float mn=k*s*(k>4?.90f:k>2?.95f:.985f); for(int i=0;i+k<=N;i++){ var d=p[i+k]-p[i]; float l=d.Length(); if(l>=mn||l<1e-6f) continue; float w0=i<=i0?0:1,w1=i+k>=i1?0:1,w=w0+w1; if(w==0) continue; d*=(mn-l)/l/w*.5f; p[i]-=d*w0; p[i+k]+=d*w1; } }
			if(q%5==4) for(int i=i0+1;i<i1;i++) kontakt[i]=kol!=null&&kol.Wypchnij(ref p[i],o[i],r+.001f); }
		float dl=0; for(int i=0;i<N;i++) dl+=p[i].DistanceTo(p[i+1]); Naprezenie=dl/Dl; }
	bool[] kontakt;
	void Wyslij(){ for(int i=0;i<=N;i++){ buf[i*4]=p[i].X; buf[i*4+1]=p[i].Y; buf[i*4+2]=p[i].Z; buf[i*4+3]=1; } im=Image.CreateFromData(N+1,1,false,Image.Format.Rgbaf,MemoryMarshal.AsBytes(buf.AsSpan())); tx.Update(im); }
}
