# GROOMER (Godot 4.8 C#) – stan całości, 26.12.2026 00:48 (przerwane, bo użytkownik wyłączał komputer)
Wersja do grania: D:\gra\Groomer_wczesna\GROOMER.exe (nie nadpisywać). Eksport roboczy: D:\gra\Groomer_EXE (`source narz/env.sh; import_; "$G" --headless --path "$KAT" --export-release Windows ../Groomer_EXE/GROOMER.exe`).
Kopie części: D:\gra\groomer_prace\A..E (STAN.md w każdej), oddawanie `narz/kopia.sh oddaj X`.
- **A salon**: podstawa oddana. NIEODDANE, w połowie: cień otoczenia pod obiektami (src/Salon/Okluzja.cs, shadery/salon/okluzja.gdshaderinc, stat/rzecz.gdshader; ostatni krok: zmiana nazwy zmiennej `E`, bo to stała wbudowana shaderów), usunięcie jasnej obwódki SSR wokół łap (porównanie pod/ssr.jpg), przygaszenie okna i podłogi przy klatkach.
- **B zwierzęta**: gotowe, 16 gatunków. Najsłabszy Maine Coon.
- **C ludzie**: komplet 12 oddany 00:25. NIEODDANE: latki18 (długie włosy nie na twarz i bez strąków, broda, linia włosów, skóra); regeneracja przerwana, więc puścić `blender/wszyscy.sh` od nowa i obejrzeć przed oddaniem.
- **D rzeczy i gracz**: gotowe. 37 rzeczy leży za daleko dla dłoni (dolatują).
- **E gra**: pełny dzień oddany. NIEODDANE, w toku: KamPracy.cs (kamera pracy pokazująca pysk), poprawki HUD/okien, teksty z agy do sprawdzenia. Do zrobienia: uszy owczarka zbyt wolno (wszystkie usługi × 16 gatunków), zamiatanie bez efektu w bocie (doodle, ragdoll), kartka od środka CLOSED przy otwartym salonie, godziny rezerwacji 00:00, portrety a2/a3 i zwierząt z nowych modeli, dłoń groomerki w menu, asystentka przez cały dzień na prawdziwych częściach, zapis, wprowadzenie.
- **Całość**: potem scalić, zrobić EXE, test dwóch pełnych dni w EXE, płynność w 1440p, porównanie z wzor.png.
Zasady: pliki czytane w grze przez FileAccess (dane/gra, dane/rzeczy: ttf, woff2, webp, png) muszą mieć w .import `importer="keep"`, inaczej znikają z EXE. NullReference w Futro.Zaloz tylko w --headless (nieszkodliwe). soft_shadow_filter_quality=2. Procesy przez nice (użytkownik gra w CS2).

# 26.12.2026 ok. 11:10
- **Skrypt Blendera gotowy**: D:\gra\strzyzenie_doodle\strzyzenie_doodle.py (sprawdzony w 5.3.1 i 4.5.18; mysz sprawdzona symulacją w 5.3.1). Pies to stara siatka pies_charlie; część B ma dostarczyć baza/pies_wzor.json/.bin z anatomią wg wzor_doodle_obrot.png, wtedy zmienić BAZA.
- **A oddane**: cień pod obiektami, obwódka SSR, przygaszone okno. Do scalenia w EXE.
- **Nowy zakres**: ROZBUDOWA.md + src/Rdzen/Rozbudowa.cs (zamawianie kosmetyków, kurier, kartony, magazynek, meble, pokoje, prawdziwe sprzątanie, bez teleportów). A: pokoje i meble; D: kartony, butelki, szufelka, urządzanie; E: sklep, kurier, zapis; C: po włosach postacie kurier i robotnik.

## 27.12.2026 ok. 14:00: WERSJA DO GRANIA wydana (D:/gra/Groomer_wczesna; poprzednia: D:/gra/Groomer_stara_26_12)
- EXE sprawdzony: 2 pelne dni (gracz, asystentka), dzien z zamowieniem i polka, 6 zestawow gatunek x usluga, zapis gracza z 26.12 (kopia) wczytany, 1440p 90-187 kl/s przy pracujacych agentach.
- Eksport TYLKO przez `source narz/env.sh; eksport` (zachowaj() ustawia importer=keep w dane/rzeczy i dane/gra; InvariantGlobalization=false w csproj).
- Testy serii na EXE: D:/gra/agy_prace/test_exe/test_exe.py.
- W toku: D ciezka paczka + woda do wanna2; E reszta listy. Kapiel mopsa: suszenie dlugie (limit czasu testu), do sprawdzenia.

## 27.12.2026 ok. 20:20: WYDANIE v0.1 (D:/gra/Groomer_wczesna; poprzednia: D:/gra/Groomer_stara_27_12)
- Weszlo: druga wanna w grze, pomoc asystentki, para, rekawiczki, skora i wlosy w sloncu, latka niesienia (GraczZwierz.cs). Eksport: D:/gra/groomer_prace/exe_v01.
- Poprawione przy testach: asystentka zabierala zwierzaka, po ktorego siegal gracz (skok 1,2 m) -> GraczBierze w Przekaz.cs; ObjectDisposed, gdy zwierzak wyszedl w trakcie pracy -> UsunZw zwalnia asystentke. Pliki Gra/ i Rzeczy/GraczZwierz.cs w glownym sa NOWSZE niz w kopiach D i E: najpierw `wez`.
- Testy: 8 dni z druga wanna 0 bledow (przed dwiema ostatnimi poprawkami), po nich 4 dni 0 bledow, dzien z rozpakowanego ZIP 0 bledow, 1440p mediana 124 kl/s (min ok. 85, RTX 4070).
- Zostalo: bot gracza myli sie, gdy zamiata razem z asystentka (jedna miotla); dlon przy skladaniu wanny 40 cm obok; duzy karton w ciasnym miejscu; komunikat przy pchaniu bokiem; plamki cienia na fartuchu; kreski na swetrze k5.
- GitHub: kszontek/groomer (prywatne), pliki wydania w D:/gra/wydanie_github.
