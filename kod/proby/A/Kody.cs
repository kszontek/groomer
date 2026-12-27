using Godot; using System; namespace Groomer;
public partial class ProbaSalon{ partial void Kod(string k){ 
	if(k.Contains("kula")){ var ch=MatSalon.Rzecz("chrom",default); var st=MatSalon.Rzecz("stal",default); foreach(var (x,y,q) in new[]{(1.0f,2.6f,ch),(4.4f,2.6f,ch),(2.2f,3.0f,st)}) AddChild(new MeshInstance3D{Mesh=new SphereMesh{Radius=.3f,Height=.6f},Position=K.V(x,y,1.2),MaterialOverride=q}); }
	if(k.Contains("kulb")){ foreach(var (x,y,m) in new[]{(1.2f,3.2f,0f),(5.4f,1.6f,0f),(3.0f,2.4f,.35f)}) AddChild(new MeshInstance3D{Mesh=new SphereMesh{Radius=.4f,Height=.8f},Position=K.V(x,y,1.3),MaterialOverride=new StandardMaterial3D{Metallic=1,Roughness=m,AlbedoColor=Colors.White}}); }
	if(k.Contains("woda")){ s.Woda=true; s.Temperatura=.9f; for(int i=0;i<14;i++) s.Mokro(K.V(1.0+K.Los.NextDouble()*1.8,3.4+K.Los.NextDouble()*1.2,0),.05f+.25f*(float)K.Los.NextDouble(),1); }
	if(k.Contains("para")) s.Para(1); 
	if(k.Contains("ludzik")){ var b=new MeshInstance3D{Mesh=new CapsuleMesh{Radius=.22f,Height=1.7f},Position=K.V(1.4,-1.7,.85),MaterialOverride=MatSalon.Rzecz("pl_czerwien",default)}; AddChild(b); var tw=CreateTween().SetLoops(); tw.TweenProperty(b,"position:x",2.8f,1); tw.TweenProperty(b,"position:x",1.4f,1); }
} }
