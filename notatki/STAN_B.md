# Część B – stan (26.12.2026)
## Gotowe i oddane
- src/Zwierz (Szkielet, DaneZw, Futro, Zwierze, Ruch), shadery/zwierz, dane/zwierz (16 gatunków, WSZYSTKIE z nowymi modelami), proby/B/ProbaZwierz.
- Pozy: stoi, siedzi, leży, na rękach, otrzepuje, chód/trucht (IK, stopy stoją w świecie). Obejrzane na wszystkich 16.
- Runda wg uwag koordynatora: husky (kufa, uszy, kryza, zawinięty ogon, maska, granice plam z włosów), ragdoll/mainecoon/brytyjczyk (większa okrągła głowa, policzki, kryza, uszy), doodle (krótsze miękkie fale, kremowy), corgi i owczarek (maska), fretka, jamnik; uszy stojące szersze, grubsze, z włosem na brzegu i w środku; ogony bez zgrubień; powieki w kolorze futra; niższe zęby.
- Białe punkty: MSAA ekstrapoluje varyingi poza trójkąt -> ujemny kolor -> pow/sqrt = NaN. Zabezpieczone wszystkie pow, sqrt, normalize. Serie 20 klatek (w połowie mokry): studio husky, pudel; salon husky, pudel, mops, ragdoll: 0 podejrzanych klatek.
## Pomiary (RTX 4070 współdzielona z innymi procesami, studio)
- 2560x1440 MSAA4x, zwierzę na cały kadr: razem 8,4 ms doodle, 6,6 ms mops; bez zwierzęcia 2,1-2,3 ms. Cień poniżej szumu pomiaru.
- 1920x1080 doodle: MSAA4x 5,6 / MSAA2x 4,4 / FXAA 3,5 / SMAA 3,5 / TAA 4,0 / FSR2 77% 3,4 ms.
- Kamera musi mieć maskę bez warstwy 3 (bit 4), lustro bez warstwy 2 (bit 2) - w Gracz.cs i Lustro.cs jest dobrze.
## Runda „wzor_doodle_obrot” (26.12.2026)
- Nowe futro: blender/futro.py układa kosmyki jako smugi wzdłuż pola czesania (fala S, podkosmyki, luźny puch) i wypieka AO na pasmo; gra i Cycles (blender/cyk.py) rysują te same pasma. Parametry: FUT_LOK / FUT_SR / FUT_KR w rasy.py. WSZYSTKIE 16 gatunków w nowym formacie (pk, ls, ao4); stare dane nie działają z nowym shaderem.
- Doodle: nowa anatomia siadu. Porównanie: `obr doodle` -> pod/obr.jpg, `$C blender/glowy.py` -> pod/gl.jpg, `$C blender/barwy.py` (jasność i kolor obok wzoru), `cyk doodle 0123 32` -> pod/cyk.jpg.
- Eksport siadu dla strzyzenie_doodle: `obr doodle` i potem `$C blender/baza_wzor.py` -> baza/pies_wzor.json/.bin.
- 2560x1440, studio, cały kadr z tłem: doodle 7,6 ms, husky 8,0, mops 5,8 (GPU współdzielone). Seria 20 klatek doodle: 0 podejrzanych.
- `nice -n 15` to na Windows klasa idle: przy obciążeniu generowanie trwa 7 min zamiast 1. `gen` ma nice 5 i pisze „BRAK ZAPISU”, gdy Blender padł.
## Runda 26.12 wieczorem
- NAJWAŻNIEJSZE: wszystkie pasma są dla silnika tylnymi ścianami, więc przy cull_disabled NORMAL był odwrócony i futro 16 gatunków było oświetlone na odwrót (płasko, jasne okruchy skóry). futro.gdshader: `FRONT_FACING?NORMAL:-NORMAL`. Jasność, połysk i barwy dobrane od nowa (slon, kg = wykładnik albedo).
- samoc (granica cienia z normalnej) USUNIĘTE: przepuszczało słońce przez dach salonu. Było w wersji oddanej o 18:08.
- doodle: dłuższa kufa, uszy na wysokości oka, rude wokół pyska, włosy nad szparą pyska krótkie, ogon jak kita, nos ciemniejszy bez rysowanych kresek, język bez kropek cienia (skora.gdshader: cien).
- pies_wzor.json/.bin odświeżone z tego modelu (18:32); wczytanie w Blenderze sprawdzone: 0 NaN, zgodny format. Cycles (pod/cyk.jpg) odświeżony 18:58, zgodny z grą.
- gen: najwyżej 5 naraz (JG=5); przy 6 zabrakło pamięci i buldog się nie zapisał.
- Gatunki poprawione względem portretów: królik, świnka, chomik, fretka, szynszyla (krótsze pyszczki, uszy, barwy, maska fretki), Maine Coon (pręgi), ragdoll, pudel (zamknięty pysk), mops, buldog, brytyjczyk. Arkusze: `bash blender/wszystkie.sh wz1 gatunki...`.
- Wydajność: pasma ułożone wg widoczności (blender/kolej.py, wywoływane też w zwierz.py), rysowane jest 32/44/62% listy (Futro.Pelne=.44), pasma poza kadrem odpadają na wejściu vertex shadera, light() bez acos, przycięte krótkie włosy szersze. Zbliżenie pyska 2560x1440 MSAA4x netto (tło 1,65 ms): doodle 5,8, husky 5,8, pudel 6,2 ms (było ok. 11).
- Pomiar: `bash pod/bench.sh rundy "nazwa|dobry|argumenty"` bierze minimum z przeplatanych rund, bo przy zajętej karcie wyniki się podwajają.
## Do zrobienia
- zamknięta powieka: szary krążek bez włosków (widać przy mrugnięciu u królika, świnki, husky).
- siatka kropek w cieniu ucha mopsa w pełnym słońcu (szum miękkiego cienia silnika).
- kufa pudla gładka, ubogie pędzle na uszach Maine Coona.
## Robocze
- `source narz/env.sh; source blender/r.sh`; `r nazwa gat=mops widok=pysk poza=Siedzi`; `mac "gatunki" "arg1;arg2" kol`; `prz gatunek` (z portretem); `gen gatunek...`; `$C blender/nan.py wzorzec`. Dodatkowe arg proby: salon=1, seria=20, zmoc=1, bez=kam|lus|cien|cale, drugi=5, aa=m2|m1|s1|s2|taa|fsr2.
- Salon 2560x1440 doodle na cały kadr: 17,3 ms przy soft_shadow_filter_quality=4, 9,9 ms przy 2 (wygląd ten sam); sam salon 5,0 -> 3,5 ms. ZALECENIE dla koordynatora: w project.godot directional_shadow/soft_shadow_filter_quality=2. Pysk z bliska 10,8, mops 7,2 (quality 2). FSR2 77%: 5,5 ms.
- LOD futra: pełna liczba pasm dopiero przy zbliżeniu (Futro.Lod, stała 2.0); Futro.Jakosc 1 / .6 / .35 jako ustawienie jakości.
## Zostało (drobne)
- jasna obwódka wokół łap na blacie (SSR z części A), powieki to gładka skóra bez włosków, wąsy kotów proste, ucho_* bez osobnych pędzelków u Maine Coona.
## 27.12 – barwa w salonie i nowy doodle
- PRZYCZYNA rudego psa w grze: mnożnik `barwa` tylko dla doodla (Zwierze.cs) + okluzja ao^3,3; w studiu maskowało je słońce, w salonie pies stoi w świetle sondy. Mnożnik usunięty, `aop` 1.35, nowe parametry futra w rasy.py: `szar` (nasycenie), `jas`, `nasyc`, `aom`. BARWĘ DOBIERAĆ W SALONIE: `mac doodle "salon=1 widok=sal poza=Siedzi" 1; $C pod/ms.py pod/m0_doodle.png` (pomiar obok wzoru z grafiki).
- `PROJECTION_MATRIX[1][1]` jest ujemne w Vulkanie -> abs() w futro.gdshader (minimalna grubość i odrzucanie podpikselowych pasm wcześniej nie działały).
- Doodle: krótsze loki 3D, uszy, opadająca kufa, język na żuchwie, ciemne wargi, dno pyska (`szp`), oczy pod brwią, puszysty ogon.
- Powieki: 850 włosków + rzęsy na kości pow_* (zwierz.py), `pow_kat` .90; próba: `mruz=0..1`.
- Kopie .cs w pod/ psują kompilację (csproj zbiera wszystko) -> trzymać jako .cs.txt.
- Domyślne barwy futra (Futro.cs): `szar` .84, `jas` 1.35 (mnoży tylko światło rozproszone, słońce bez zmian), `aop` 1.35; doodle .93/1.5, pudel jas .95 – dobrane w salonie z prawdziwymi lightmapami (po `wez` brak importu .exr: skopiować .godot/imported/*.exr-* z projektu głównego, bo import trwa kilka minut).
- Styk z podłożem: src/Zwierz/Styk.cs + shadery/zwierz/styk.gdshader (kule z kości, analityczna okluzja, tylko gdy tuż pod zwierzęciem jest powierzchnia; `bezstyku=1` wyłącza).
- `Futro.Koniec()` zwalnia zasoby karty; wywołanie w Main._ExitTree dopisuje koordynator.
- Małe gatunki: siad liczony tak, by przednie łapy sięgały blatu, palce dociśnięte (Ruch.cs Palce); próba `dol=1` wypisuje wysokość łap nad blatem w mm.
- Ogon: `roz` = 0.2 i `wir` = 0 na ogonie, dlatego nie skręca się w linę.
- Wydajność 27.12 (karta wolna, 2560x1440 MSAA4x, minimum z 3 rund, tło 1,04 ms): pysk doodle 3,55, pudel 3,64, husky 3,62; cały doodle 3,10 ms.
- Sprawdzone w salonie: 16 gatunków suche/mokre/piana/krótkie/zamknięte oczy; NaN 161 klatek, 0 podejrzanych. pies_wzor odświeżony 27.12 13:13.
### Zostało po 27.12
- Pędzelki na uszach Maine Coona nadal słabo widoczne (ucho_pedz 3.4 nie wystarcza). Górna krawędź kufy doodla i zawinięte loki uszu są prostsze niż we wzorze. Siatka kropek w miękkim cieniu w ostrym słońcu (szum silnika). Dane husky/corgi/jamnik/fretka/brytyjczyk mają ogony sprzed zmiany `roz` (wyglądają dobrze).
## 27.12 13:30
- `Kolor(i)` zwraca barwę WIDOCZNĄ na zwierzaku (szar, jas), kłaki biorą ją wprost. Zmieniony też shadery/rzeczy/klak.gdshader (część D!): jaśniejsze AO, mnożnik 1.45. D musi przejąć tę wersję, inaczej jego dostawa ją cofnie.
- Szara „płytka” w przymkniętym oku = odbicie blatu w dolnej połowie gałki; oko.gdshader: SPECULAR maleje ku dołowi. Styk: moc .62, promień x.78.
- Próba w prawdziwej grze: `T=80 gra ekran=strzyz foto=$KAT/pod/x.png czekaj=1 pre=pod/e_ w=1600 h=900 zapis=bproba` -> pod/e_strzyz.png.
## 27.12 13:40
- Głowy kotów (kufa węższa i dłuższa, `usta`, większe skośne oczy, jaśniejsze małżowiny `ucho_krycie`), pędzelki Maine Coona (`ucho_pedz`, włos na czubku stoi w górę i jest ciemny), „M” i jasna kufa Maine Coona, szynszyla (uszy, białe poduszki wąsów, jaśniejsza sierść), brytyjczyk jaśniejszy.
- Doodle: łagodne przejście barwy na pysku, uszy ciemniejsze z dłuższą falą (`roz_u`, `am_u`, `lam_u`).
- UWAGA: `lat.zapis()` nadpisuje rasy.py; zmiany funkcji wzorów barw robić PO nim.
- NaN 221 klatek 0 podejrzanych, wal.py 16 OK. pies_wzor odświeżony.
