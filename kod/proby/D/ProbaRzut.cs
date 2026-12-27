using Godot; using System; using System.Collections.Generic; using System.Linq; using System.Threading.Tasks;
namespace Groomer;
/// Test rzucania i odkladania rzeczy: proba=ProbaRzut [n=6] [k=0] [rz=<id>]
public partial class ProbaRzut : Node3D {
	ISalon S; Rzeczy R; Gracz G; ICzlowiek P; bool ok; double czas;
	public override async void _Ready() {
		S = Fabryka.Salon != null && Foto.Arg("atrapa") == null ? await Fabryka.Salon(this) : new AtrapaSalonD(this, true);
		await Cz(3);
		R = (Rzeczy)await Fabryka.Rzeczy(this, S);
		P = await Fabryka.Czlowiek(this, "groomer");
		P.Poz = K.V(3, 2.6, 0); P.Obr = P.ObrC = 0;
		G = (Gracz)await Fabryka.Gracz(this, S, R, P);
		ok = true;
		await Cz(5);
		try { await Testuj(); } catch (Exception e) { GD.PushError(e.ToString()); }
		GetTree().Quit();
	}
	public override void _Process(double dt) {
		if (!ok) return;
		float st = 1 / 60f;
		czas += st;
		G.Krok(st);
		R.Krok(st);
		(S as AtrapaSalonD)?.Krok(st);
	}
	async Task Cz(int n) { for (int i = 0; i < n; i++) await ToSignal(GetTree(), SceneTree.SignalName.ProcessFrame); }
	async Task T(double s) { double e = czas + s; while (czas < e) await Cz(1); }
	async Task Wolny(double max = 20) {
		double e = czas + max;
		await Cz(2);
		while (G.Zajety && czas < e) await Cz(1);
		if (G.Zajety) GD.Print("!! zadanie nie skonczylo sie");
	}
	static bool Skonczony(Vector3 v) => float.IsFinite(v.X) && float.IsFinite(v.Y) && float.IsFinite(v.Z);
	/// Najnizszy punkt prawdziwych bryl kolizji (nie ramki)
	static float NajnizszyY(Rzecz x) {
		float m = float.PositiveInfinity;
		foreach (var c in x.Cialo.GetChildren().OfType<CollisionShape3D>()) { var t = c.GlobalTransform; foreach (var v in c.Shape is ConvexPolygonShape3D q ? q.Points : c.Shape.GetDebugMesh().GetFaces()) m = MathF.Min(m, (t * v).Y); }
		return m;
	}
	async Task Testuj() {
		int n = int.Parse(Foto.Arg("n", "6")), k = int.Parse(Foto.Arg("k", "0"));
		var l = R.Lista.Cast<Rzecz>().Where(x => x.Cialo.Visible && x.Slot < 0 && x.Id != "sluchawka").ToList();
		if (Foto.Arg("rz") is string fr) { l = l.Where(x => x.Id == fr).ToList(); n = 1; k = 0; }
		var pozGr = K.V(3, 2.6, 0);
		var cel = K.V(5.2, 2.8, .6);
		var kier = ((cel - pozGr) with { Y = 0 }).Normalized();
		int dobre = 0, wsz = 0;
		for (int i = k; i < l.Count; i += n) {
			var x = l[i];
			wsz++;
			var bl = new List<string>();
			var dom = x.Dom;
			// Ustaw gracza i przenies rzecz na podloge 0.5 m przed nim
			P.Poz = pozGr; G.Spojrz(cel); P.Obr = P.ObrC = G.Yaw;
			await T(.2);
			var B = x.Pion(P.Obr);
			var cc = B * x.Ram.GetCenter();
			var m = (P.Poz with { Y = 0 }) + kier * .5f;
			var Tt = new Transform3D(B, m + Vector3.Up * (x.Spod(B) + .004f) - new Vector3(cc.X, 0, cc.Z));
			x.Odloz(Tt);
			G.WezRzecz(x);
			await Wolny();
			if (!x.Trzymana || x.Kto != P) {
				GD.Print($"ZLE {x.Id}: nie wzieta");
				x.Odloz(dom);
				await T(.1);
				continue;
			}
			// Rzut i obserwacja lotu do zasniecia lub max 6 s
			var startP = x.Cialo.GlobalPosition;
			G.RzucTeraz(kier * 4f + Vector3.Up * 1.2f); { double e = czas + 1.5; while (x.Trzymana && czas < e) await Cz(1); }
			double t0 = czas, tKon = czas + 6.0;
			float maxV = 0;
			bool zleP = false, puszczona = true;
			int kl = 0;
			while (czas < tKon) {
				await Cz(1);
				kl++;
				if (kl == 2 && x.Trzymana) { puszczona = false; break; }
				var p = x.Cialo.GlobalPosition;
				var v = x.Cialo.LinearVelocity;
				if (!Skonczony(p) || !Skonczony(v)) { zleP = true; break; }
				maxV = MathF.Max(maxV, v.Length());
				if (czas - t0 > 0.1 && x.Cialo.Sleeping) break;
			}
			if (!puszczona) {
				bl.Add("nie puszczona");
			} else {
				var kon = x.Cialo.GlobalPosition;
				bool konOk = !zleP && Skonczony(kon);
				if (!konOk) {
					bl.Add("polozenie nieskonczone lub NaN");
				} else {
					if (kon.Y < -0.05f || kon.X < -2.4f || kon.X > 8.5f || kon.Z < -5.7f || kon.Z > 2.8f)
						bl.Add($"wypadla poza salon ({kon.X:0.00},{kon.Y:0.00},{kon.Z:0.00})");
					if (!x.Cialo.Sleeping)
						bl.Add($"nie zasnela w 6 s (v={x.Cialo.LinearVelocity.Length():0.00} m/s)");
					float dPoz = ((kon - startP) with { Y = 0 }).Length();
					if (x.Masa < 1.6f && dPoz < 0.3f)
						bl.Add($"droga pozioma {dPoz:0.00} m (masa {x.Masa:0.00} kg)");
					float spod = NajnizszyY(x);
					if (spod < -0.02f)
						bl.Add($"zapadla sie ({spod:0.000} m)");
				}
				if (maxV > 9f)
					bl.Add($"predkosc max {maxV:0.0} m/s");
				// Zawieszenie rzeczy z powrotem na miejsce
				if (konOk) {
					if (!x.Trzymana) { G.WezRzecz(x); await Wolny(); }
					if (x.Trzymana) { G.Odwies(x); await Wolny(); await T(.4); }
					if (!x.NaMiejscu || !x.Cialo.Freeze)
						bl.Add($"nie wrocilo ({(x.NaMiejscu ? "" : "poza domem ")}{(x.Cialo.Freeze ? "" : "niezamrozone ")}{x.Cialo.GlobalPosition.DistanceTo(dom.Origin) * 100:0} cm)");
				}
			}
			if (bl.Count == 0) dobre++;
			else GD.Print($"ZLE {x.Id}: {string.Join(", ", bl)}");
			x.Odloz(dom);
		}
		GD.Print($"WYNIK {dobre}/{wsz}");
	}
}
