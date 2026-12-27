# GROOMER / Godot 4.8 C# – podział pracy
Cel i wymagania: PROMPT.md. Interfejsy: src/Rdzen/Kontrakt.cs. Stara wersja (źródło kodu, danych i generatorów): D:\gra\groomer (web/src/*.js, blender/*.py) – TYLKO DO ODCZYTU; potrzebne skrypty kopiuj do swojego `D:\gra\groomer_prace\<X>\blender\` i tam zmieniaj (wspólny magazyn gotowych skryptów: D:\gra\groomer_godot\blender\<X>\).
**Praca w kopii:** `bash /d/gra/groomer_godot/narz/kopia.sh nowa X`, potem pracuj w D:\gra\groomer_prace\X; `wez X` pobiera cudze oddane części, `oddaj X` oddaje swoje (oddawaj wcześnie i często). Nie edytuj cudzych katalogów ani src/Rdzen; brak czegoś w rdzeniu – zrób u siebie i opisz w raporcie.
| Część | katalogi (src / shadery / dane / proby) |
|---|---|
| A salon | Salon / salon / salon / A |
| B zwierzęta | Zwierz / zwierz / zwierz / B |
| C ludzie | Ludzie / ludzie / ludzie / C |
| D rzeczy, gracz | Rzeczy / rzeczy / rzeczy / D |
| E gra | Gra / gra / gra / E |
**Uruchamianie:** `source narz/env.sh; bud; gra proba=<KlasaNode> foto=$KAT/pod/x.png klatki=60 [w= h=] [czekaj=1]` (import_ po dodaniu nowych plików graficznych/shaderów). Klasa próbna dziedziczy po Node3D i leży w proby/X. Pliki .bin/.json/.webp czytaj przez FileAccess (dane/* trafia do EXE), tekstury można też ładować Image.LoadWebpFromBuffer z mipmapami + kompresją.
**Rejestracja:** `static class RejestrX{ [ModuleInitializer] internal static void R()=>Fabryka.Salon=...; }`.
**Światło:** słońce = jedno DirectionalLight3D z cieniami (część A, warstwa wszystko); światło pośrednie: statyczne – lightmapa bez bezpośredniego słońca wpisana w IRRADIANCE; ruchome – `#include "res://shadery/rdzen/sonda.gdshaderinc"` i `IRRADIANCE=vec4(sonda(...),1.)`; odbicia – ReflectionProbe (A) + SSR. Ekspozycja, tonemapping (AgX), środowisko: A; WorldEnvironment tylko w A.
**Jednostki:** 1 = 1 m, Y w górę, przód postaci/zwierząt/narzędzi = +X, grzbiet +Y.
**Wydajność:** cel całości 1440p 60 kl./s na RTX 4070 (budżet GPU: salon z cieniami i lustrem 5 ms, zwierzęta 5, ludzie 3). Teraz pracuje kilka procesów na jednej karcie – pomiary powtarzaj.
**Komendy:** dziel na równoległe kawałki, każda ma się kończyć w ok. minutę.
