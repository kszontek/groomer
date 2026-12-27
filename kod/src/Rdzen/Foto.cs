// Autoload testowy. Argumenty po "--": foto=C:/x.png [klatki=60] [w=1344 h=756] [czekaj=1 -> czeka na Foto.Gotowe()] ; dowolne inne klucz=wartosc: Foto.Arg("klucz")
using Godot; using System.Collections.Generic; using System.Linq;
namespace Groomer;
public partial class Foto:Node {
	public static readonly Dictionary<string,string> A=new(); static bool gotowe,wez; int n; double t; int m; static string plik; static int seria;
	public static Foto Ja; public static string Arg(string k,string dom=null)=>A.TryGetValue(k,out var v)?v:dom; public static bool Test=>A.Count>0;
	public static void Gotowe()=>gotowe=true;
	/// Zrzut w trakcie dzialania (nie konczy programu); await Foto.Ja.Zrzut("C:/x.png")
	public async System.Threading.Tasks.Task Zrzut(string p){ await ToSignal(RenderingServer.Singleton,RenderingServer.SignalName.FramePostDraw); GetViewport().GetTexture().GetImage().SavePng(p); GD.Print("ZRZUT ",p); }
	public override void _EnterTree(){ Ja=this; ProcessMode=ProcessModeEnum.Always; foreach(var a in OS.GetCmdlineUserArgs()){ int i=a.IndexOf('='); if(i>0) A[a[..i]]=a[(i+1)..]; else A[a]="1"; } if(A.ContainsKey("w")) { var s=new Vector2I(int.Parse(A["w"]),int.Parse(A["h"])); GetWindow().Size=s; } if(A.ContainsKey("foto")){ DisplayServer.WindowSetVsyncMode(DisplayServer.VSyncMode.Disabled); GetWindow().Unfocusable=true; } }
	public override async void _Process(double dt){ if(!A.TryGetValue("foto",out var p)||wez) return; n++; if(A.ContainsKey("czekaj")&&!gotowe&&n<6000){ return; } m++; if(m>20) t+=dt; if(m<int.Parse(Arg("klatki","60"))) return; wez=true; GD.Print($"FPS {(m-20)/System.Math.Max(t,1e-4):0.0}  ms {t*1000/System.Math.Max(1,m-20):0.00}  GPU {RenderingServer.ViewportGetMeasuredRenderTimeGpu(GetViewport().GetViewportRid()):0.00} ms"); await Zrzut(p); GetTree().Quit(); }
	public override void _Ready(){ RenderingServer.ViewportSetMeasureRenderTime(GetViewport().GetViewportRid(),true); }
}
