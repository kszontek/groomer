// Wlasciwa gra (bot z zamowieniem) ogladana z ulicy: zrzuty kuriera przy furgonetce i pojemnikow. dokad=<katalog/przedrostek>
using Godot; using System; using System.Linq;
namespace Groomer;
public partial class ProbaKurier:Node3D{ Gra g; Camera3D k; int n=-1; EtapAuta ost; double t,pocz; bool zaj; static readonly (float x,float y,float z,float kat,float po,float pole)[] KA={(14.9f,3.4f,1.75f,-108,-9,66),(12.1f,2.2f,1.7f,-118,-9,72),(12.6f,-6.2f,1.65f,-143,-10,72)};
	public override void _Ready(){ ProcessPriority=1000; AddChild(g=new Gra()); k=new Camera3D{Near=.05f,Far=140,CullMask=0b1011}; AddChild(k); }
	void Ust(int i){ var q=KA[i]; k.Fov=q.pole*.62f; k.Position=K.V(q.x,q.y,q.z); k.RotationDegrees=new(q.po,q.kat-90,0); k.Current=true; }
	public override void _Process(double dt){ t+=dt; if(n<0&&Gra.Ja?.Sal is Salon s0&&s0.Auto!=ost) GD.Print("KURIER auto ",ost=s0.Auto," t ",t); if(Gra.Ja?.Sal is not Salon s||s.Fura==null) return; if(n<0){ if(s.Auto==EtapAuta.Jedzie&&s.Fura.GlobalPosition.Z>-14){ n=0; pocz=t; Engine.TimeScale=1; GD.Print("KURIER jedzie, skala czasu ",Engine.TimeScale); } else return; } Ust(n>=15?2:n<6?0:n%2);
		if(!zaj&&t-pocz>(n==0?0:1.6*Engine.TimeScale)) Rob(s); }
	async void Rob(Salon s){ zaj=true; for(int i=0;i<3;i++) await ToSignal(GetTree(),SceneTree.SignalName.ProcessFrame); await Foto.Ja.Zrzut(Foto.Arg("dokad","D:/gra/groomer_prace/A/pod/ku")+n+".png"); GD.Print("KURIER ",n," ",s.Auto," auto z ",s.Fura.GlobalPosition.Z.ToString("0.0")," kurier ",Gra.Ja.Kur?.Robi," ",Gra.Ja.Kur?.P.Poz.ToString("0.00")," widac ",Gra.Ja.Kur?.P.Widac); n++; pocz=t; zaj=false; if(n>15) GetTree().Quit(); }
}
