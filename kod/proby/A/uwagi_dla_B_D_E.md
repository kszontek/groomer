# Uwagi z części A dla B, D i E

## B: niezwolnione zasoby karty przy wyjściu (sprawdzone: po łatce 0 wycieków RID)
`src/Zwierz/Futro.cs`: `prog` i `potok` są statyczne i nigdy niezwalniane, a bufory, tekstury i zestaw każdego zwierzaka zwalnia tylko `Usun()`, której nikt nie woła przy wyjściu.
Dopisać na końcu konstruktora `zywe.Add(this);`, w `Usun()` po `zyje=false;` wpis `zywe.Remove(this);` oraz:
```csharp
static readonly System.Collections.Generic.List<Futro> zywe=new();
public static void Koniec(){ foreach(var f in zywe.ToArray()) f.Usun(); bloki.Clear(); RenderingServer.CallOnRenderThread(Callable.From(()=>{ if(!gotowy) return; gotowy=false; RD.FreeRid(potok); RD.FreeRid(prog); })); }
```
`src/Rdzen/Main.cs`: `public override void _ExitTree()=>Futro.Koniec();`

## D
1. `src/Rzeczy/Gracz.cs`, `Ruch()`: `np.Y=0;` zamienić na `np.Y=Salon.WysUlicy(np);`, inaczej gracz unosi się 14 cm nad jezdnią. Nie sprawdzone w grze.
2. `shadery/rzeczy/rzecz.gdshader` i `rzecz2.gdshader`, ostatni wiersz `fragment()` (sprawdzone: butelki w słońcu nie wypalają się):
```glsl
float bs=1.0/(1.0+1.8*max(0.0,dot(ALBEDO,vec3(0.3,0.6,0.1))-0.34)*(1.0-METALLIC)); ALBEDO*=bs; IRRADIANCE.rgb/=bs;
```
3. Białe naklejki na pojemnikach świecą na dworze.

## E
1. `src/Gra/Okna.cs:23`: `var guz=Ui.H(9)` nigdzie nie jest wstawiane (1 CanvasItem i 2 ObjectDB przy wyjściu). Usunąć tę zmienną; przy `porady` tak samo zostaje niewstawione `kl`.
2. Duża paczka przed drzwiami: `Sal.Punkt("paczka_duza")` (miejsce 1,7 x 1,0 m, dłuższy bok wzdłuż ulicy), człowiek staje w `paczka_duza_ja`.
3. Chodnik jest otwarty do z=±24 (zapory), jezdnia do z=±27.
