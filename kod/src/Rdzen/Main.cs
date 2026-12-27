using Godot; using System; using System.Linq;
namespace Groomer;
/// Punkt startu. proba=<Klasa> uruchamia wezel probny (klasa w proby/ lub src), inaczej start gry (czesc E: klasa Gra).
public partial class Main:Node3D{
	public override void _Ready(){ var n=Foto.Arg("proba","Gra"); var t=typeof(Main).Assembly.GetTypes().FirstOrDefault(x=>x.Name==n&&x.IsSubclassOf(typeof(Node))); if(t==null){ GD.PushError("Brak klasy "+n); GetTree().Quit(1); return; } AddChild((Node)Activator.CreateInstance(t)); }
	public override void _ExitTree()=>Futro.Koniec();
}
