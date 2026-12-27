using Godot; namespace Groomer;
public partial class ProbaPusta:Node3D{ public override void _Ready(){ AddChild(new MeshInstance3D{Mesh=new SphereMesh()}); AddChild(new DirectionalLight3D{RotationDegrees=new(-45,30,0)}); var c=new Camera3D{Position=new(0,0,3)}; AddChild(c); } }
