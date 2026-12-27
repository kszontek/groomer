// Podglad rzeczy ruchomych w miejscach domowych; x,y,z,kat,poch,pole
using Godot; using System; using System.Linq; namespace Groomer;
public partial class ProbaRzeczy:Node3D{ public override void _Ready(){ var d=new Dane("res://dane/salon/ruchome"); var sw=System.Diagnostics.Stopwatch.StartNew(); int n=0; foreach(var r in d.J.GetProperty("rzeczy").EnumerateArray()){ var w=MatSalon.Wyglad(d,r); w.Transform=MatSalon.Tr(r.GetProperty("dom")); AddChild(w); n++; } GD.Print("RZECZY ",n," ",sw.ElapsedMilliseconds," ms");
	float F(string k,float dm)=>float.Parse(Foto.Arg(k,dm.ToString(System.Globalization.CultureInfo.InvariantCulture)),System.Globalization.CultureInfo.InvariantCulture);
	AddChild(new DirectionalLight3D{RotationDegrees=new(-45,30,0),ShadowEnabled=true}); AddChild(new WorldEnvironment{Environment=new Godot.Environment{BackgroundMode=Godot.Environment.BGMode.Color,BackgroundColor=new(.5f,.5f,.5f),AmbientLightSource=Godot.Environment.AmbientSource.Color,AmbientLightColor=new(.6f,.6f,.6f)}});
	AddChild(new Camera3D{Position=K.V(F("x",0),F("y",0),F("z",2.05f)),RotationDegrees=new(F("poch",-21.6f),F("kat",43.4f)-90,0),Fov=F("pole",52.6f),Near=.02f,Current=true}); } }
