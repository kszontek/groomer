// Prawdziwe lustro: kamera w odbitym oku, bliska plaszczyzna = tafla, kadr przyciety do widocznego fragmentu (ostrosc jak na ekranie)
using Godot; using System; using System.Collections.Generic;
namespace Groomer;
public partial class Salon{
	SubViewport lv; Camera3D lk; ShaderMaterial lm; MeshInstance3D lt; static readonly Vector3 LA=new(1.0f,.95f,2.665f),LB=new(3.4f,2.15f,2.665f); int lpoz=-1; Image slad; ImageTexture sladT; public bool LustroWidac{get;private set;} public float LustroGpu=>(float)RenderingServer.ViewportGetMeasuredRenderTimeGpu(lv.GetViewportRid());
	void LustroUstaw(){
		lv=new SubViewport{Name="Lustro",Size=new(1024,512),UseHdr2D=true,Msaa3D=Viewport.Msaa.Msaa4X,RenderTargetUpdateMode=SubViewport.UpdateMode.Disabled,PositionalShadowAtlasSize=1024,HandleInputLocally=false,GuiDisableInput=true}; AddChild(lv); RenderingServer.ViewportSetMeasureRenderTime(lv.GetViewportRid(),true);
		var e=(Godot.Environment)we.Environment.Duplicate(); e.TonemapMode=Godot.Environment.ToneMapper.Linear; e.TonemapExposure=1; e.GlowEnabled=false; e.SsrEnabled=false; e.AdjustmentEnabled=false; e.VolumetricFogEnabled=false; e.SsilEnabled=false; elu=e;
		lk=new Camera3D{Name="Oko",Environment=e,CullMask=1|4,Current=true}; lv.AddChild(lk); lm=new ShaderMaterial{Shader=MatSalon.Sh("lustro")}; lm.SetShaderParameter("obraz",lv.GetTexture()); slad=Image.CreateEmpty(256,128,false,Image.Format.R8); sladT=ImageTexture.CreateFromImage(slad); lm.SetShaderParameter("slad",sladT);
		lt=new MeshInstance3D{Name="Tafla",Mesh=new QuadMesh{Size=new(2.4f,1.2f)},Position=(LA+LB)/2,RotationDegrees=new(0,180,0),MaterialOverride=lm,CastShadow=GeometryInstance3D.ShadowCastingSetting.Off,Layers=2}; AddChild(lt); ProcessPriority=1000;
	}
	Godot.Environment elu;
	void KrokLustra(){
		var c=GetViewport()?.GetCamera3D(); LustroWidac=false; if(c==null||c.Projection!=Camera3D.ProjectionType.Perspective){ lv.RenderTargetUpdateMode=SubViewport.UpdateMode.Disabled; return; }
		var o=c.GlobalPosition; float d=LA.Z-o.Z; var ek=GetViewport().GetVisibleRect().Size; if(d<.02f){ lv.RenderTargetUpdateMode=SubViewport.UpdateMode.Disabled; return; }
		// widoczny wielokat tafli: przyciecie plaszczyznami bryly widzenia
		var w=new List<Vector3>{new(LA.X,LA.Y,LA.Z),new(LB.X,LA.Y,LA.Z),new(LB.X,LB.Y,LA.Z),new(LA.X,LB.Y,LA.Z)}; foreach(Plane p in c.GetFrustum()){ var n=new List<Vector3>(); for(int i=0;i<w.Count;i++){ var a=w[i]; var b=w[(i+1)%w.Count]; float da=p.DistanceTo(a),db=p.DistanceTo(b); if(da<=0) n.Add(a); if(da<=0!=db<=0) n.Add(a.Lerp(b,da/(da-db))); } w=n; if(w.Count<3) break; }
		if(w.Count<3){ lv.RenderTargetUpdateMode=SubViewport.UpdateMode.Disabled; return; }
		float x0=9,x1=-9,y0=9,y1=-9,px=0; Vector2 e0=new(1e9f,1e9f),e1=-e0; foreach(var q in w){ x0=MathF.Min(x0,q.X); x1=MathF.Max(x1,q.X); y0=MathF.Min(y0,q.Y); y1=MathF.Max(y1,q.Y); var s=c.UnprojectPosition(q); e0=e0.Min(s); e1=e1.Max(s); }
		x0-=.01f; y0-=.01f; x1+=.01f; y1+=.01f; float W=x1-x0,H=y1-y0; if(W<2*H) W=2*H; else H=W/2; float cx=(x0+x1)/2,cy=(y0+y1)/2; x0=cx-W/2; y0=cy-H/2; var sk=(Vector2)GetWindow().Size/ek; px=MathF.Max((e1.X-e0.X)*sk.X,(e1.Y-e0.Y)*sk.Y*1.6f)*1.05f;
		int[] R={384,640,1024,1536,2048,2560}; int k=0; while(k<R.Length-1&&R[k]<px) k++; if(lpoz<0||k>lpoz||k<lpoz&&px<R[k]*.85f){ if(k!=lpoz){ lpoz=k; lv.Size=new(R[k],R[k]/2); } }
		LustroWidac=true; float bl=MathF.Max(d,.02f); lk.GlobalTransform=new(Basis.Identity,new(o.X,o.Y,LA.Z+d)); float sf=(bl+.002f)/bl; lk.SetFrustum(H*sf,new Vector2(cx-o.X,cy-o.Y)*sf,bl+.002f,bl+60); lv.RenderTargetUpdateMode=SubViewport.UpdateMode.Always; lm.SetShaderParameter("okno",new Vector4(x0,y0,W,H));
	}
	/// Przetarcie zaparowanego lustra (dlon, recznik)
	public void Przetrzyj(Vector3 p,float r){ int cx=(int)((p.X-LA.X)/2.4f*256),cy=(int)((p.Y-LA.Y)/1.2f*128),q=(int)(r/2.4f*256)+1; for(int y=cy-q;y<=cy+q;y++) for(int x=cx-q;x<=cx+q;x++) if(x>=0&&y>=0&&x<256&&y<128&&(x-cx)*(x-cx)+(y-cy)*(y-cy)<=q*q) slad.SetPixel(x,y,Colors.White); sladT.Update(slad); sladZ=true; }
}
