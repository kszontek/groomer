using Godot; namespace Groomer;
public partial class ProbaDzwiek:Node3D{ public override async void _Ready(){ Dzwiek.Ja.Start(); await ToSignal(GetTree(),"process_frame"); var t=Time.GetTicksMsec(); var k=Foto.Arg("kat"); System.IO.Directory.CreateDirectory(k); DzwiekW.ZapiszWszystkie(k); GD.Print("synteza ms ",Time.GetTicksMsec()-t); GetTree().Quit(); } }
