// Bryla gracza chodzi po ulicy: gdzie i na czym sie zatrzymuje, wysokosc gruntu pod stopami. Wynik: SPACER ... ; na koncu zle=<n>
using Godot; using System; using System.Collections.Generic;
namespace Groomer;
public partial class ProbaSpacer:Node3D{
	public override async void _Ready(){ var s=(Salon)await Fabryka.Salon(this); for(int i=0;i<10;i++) await ToSignal(GetTree(),SceneTree.SignalName.PhysicsFrame); int zle=0; var sp=GetWorld3D().DirectSpaceState;
		var c=new CharacterBody3D{CollisionLayer=Warstwa.Ludzie,CollisionMask=Warstwa.Swiat,MotionMode=CharacterBody3D.MotionModeEnum.Floating}; c.AddChild(new CollisionShape3D{Shape=new CapsuleShape3D{Radius=.172f,Height=1.45f},Position=new(0,.80f,0)}); AddChild(c);
		(Vector3 p,string na) Idz(Vector3 od,Vector3 k,float ile){ c.GlobalPosition=od; string na="-"; k=k.Normalized(); for(float d=0;d<ile;d+=.05f){ c.GlobalPosition=c.GlobalPosition with{Y=Salon.WysUlicy(c.GlobalPosition)}; var p0=c.GlobalPosition; var m=k*.05f; for(int j=0;j<4&&m.LengthSquared()>1e-9f;j++){ var h=c.MoveAndCollide(m,false,.002f); if(h==null) break; var n=h.GetNormal(); n.Y=0; na=((Node)h.GetCollider()).Name; if(n.LengthSquared()<.01f){ na+="(pion)"; break; } m=h.GetRemainder().Slide(n.Normalized()); m.Y=0; } if((c.GlobalPosition-p0).Length()<.004f) return (c.GlobalPosition,na); } return (c.GlobalPosition,"wolne"); }
		void P(string n,Vector3 od,Vector3 k,float ile,Func<Vector3,string,bool> ok){ var (p,na)=Idz(od,k,ile); bool o=ok(p,na); if(!o) zle++; GD.Print("SPACER ",o?"ok  ":"ZLE ",n," -> ",p.ToString("0.00")," ",na); }
		var dr=new Vector3(9.4f,0,1.65f);
		P("z salonu przez drzwi",new(7.2f,0,1.65f),Vector3.Right,2.2f,(p,n)=>p.X>9.2f||n.Contains("rzwi"));
		foreach(var z in new[]{1.65f,0,-2.2f,5,9,-12,16}) P($"w poprzek ulicy z={z}",new(9.5f,0,z),Vector3.Right,16,(p,n)=>p.X>18&&p.X<24||n.StartsWith("Auto"));
		foreach(var x in new[]{9.5f,10.4f,11.0f,13.4f,16.5f,21.8f}) foreach(var k in new[]{-1,1}) P($"wzdluz x={x} {(k<0?"-z":"+z")}",new(x,Salon.WysUlicy(new(x,0,0)),x>20?1:0),new(0,0,k),60,(p,n)=>n!="wolne"&&MathF.Abs(p.Z)<41);
		P("powrot w mur",new(11,0,-2),Vector3.Left,4,(p,n)=>p.X>8.9f&&p.X<9.3f); P("mur daleko",new(11,0,-16),Vector3.Left,4,(p,n)=>p.X>8.6f); P("mur daleko2",new(11,0,24),Vector3.Left,4,(p,n)=>p.X>8.6f); P("fasada naprzeciwko",new(22,0,3),Vector3.Right,5,(p,n)=>p.X<24.4f);
		{ var d=s.Punkt("paczka_duza"); foreach(var (n,od) in new[]{("ulicaL","drzwi"),("ulicaP","drzwi")}){ var a=s.Punkt(n).Origin; var b=new Vector3(9.25f,0,1.65f); float mi=9; for(float q=0;q<1;q+=.02f){ var l=d.AffineInverse()*a.Lerp(b,q); mi=MathF.Min(mi,new Vector2(MathF.Max(0,MathF.Abs(l.X)-.85f),MathF.Max(0,MathF.Abs(l.Z)-.5f)).Length()); } bool o=mi>.35f; if(!o) zle++; GD.Print("SPACER ",o?"ok  ":"ZLE ","paczka_duza a trasa z ",n," odstep ",mi.ToString("0.00")); }
			var h=sp.IntersectShape(new PhysicsShapeQueryParameters3D{Shape=new BoxShape3D{Size=new(1.7f,1,1f)},Transform=d.Translated(Vector3.Up*.6f),CollisionMask=Warstwa.Swiat}); if(h.Count>0) zle++; GD.Print("SPACER ",h.Count==0?"ok  ":"ZLE ","paczka_duza miejsce 1,7x1,0 wolne"); }
		// grunt kontra WysUlicy
		for(float x=9;x<24;x+=.05f){ var h=sp.IntersectRay(PhysicsRayQueryParameters3D.Create(new(x,1,0),new(x,-2,0),Warstwa.Swiat)); if(h.Count==0){ zle++; GD.Print("SPACER ZLE brak gruntu x=",x); break; } }
		GD.Print("SPACER KONIEC zle=",zle); Foto.Gotowe(); }
}
