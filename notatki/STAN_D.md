# Część D – stan prac (26.12.2026, wieczór)
Testy: `source proby/D/test.sh` → `hl …` (bez okna) lub `graD … foto=x klatki=999999 w=1344 h=756` (zrzuty do pod/).
`run` = weź/odłóż każdą rzecz (6 procesów); `proba=ProbaGracz sc=chod|wez|pas|zwierz|smycz|praca|klaki|czastki|wszystko`; `proba=ProbaZaop sc=polki|karton|sprzatanie|worek|podest|mop [kam=1 ang= odl= wys= cel=] [os=1] [dbg=1]` (mierzy skoki na klatkę); `proba=ProbaZasieg` = tabela zasięgu dłoni (poza × wysokość × odległość).
## Zrobione (zadanie „nic się nie teleportuje”)
1. Kosmetyki: 24 produkty + ostrze, nóż, mop (blender/prod.py, etykiety.py → `bash blender/prod.sh`), Produkt.cs, Zaopatrzenie.cs, stawianie dłonią w slot z obrysem miejsca. ODDANE.
2. Sięganie: Wykonawca.Zas/Stanowisko/Zblizenie/Dosiegnij – miejsce i poza dobierane ze zmierzonego zasięgu, rzecz rusza dopiero po dotknięciu dłonią (błąd 0–4 cm); gdy się nie da: „nie sięgam”, nic nie leci. ODDANE.
3. Karton (Karton.cs, Czynnosci.cs): niesienie, cięcie nożem, klapy, wyjmowanie po sztuce, składanie, pojemnik na papier. Najwięcej 5,3 cm/klatkę (3 m/s – szybki ruch ręki), bez skoków. ODDANE.
4. Sprzątanie (Klaki.cs, Smietnik.cs, Sprzatanie.cs): miotła → szufelka → kosz → worek → kontener → nowy worek, mop. Próba 70/70 kłaków, najwięcej ok. 7 cm/klatkę (miotła), zrzuty z obu kamer obejrzane. ODDANE.
5. Podest (Podest.cs, model podest w prod.py): gdy stoi pod półką, postać sama wchodzi, bierze/odkłada rzeczy z 1,9–2,35 m (błąd 1–3 cm, odłożenie 0 cm) i schodzi. Bez podestu podpowiedź „za_wysoko”. ODDANE.
## W toku
6a. Tryb urządzania (Suwanie.cs, GraczUrzadz.cs, DzwD.cs): klawisz U albo Zaop.TrybUrzadzania; E łapie/stawia, kółko obraca. Ciężkie się pcha (prędkość i rozruch od masy, dźwięk), lekkie i niskie niesie, ścienne zdejmuje i wiesza, dywan ciągnie. Próba `sc=meble rz=typ,typ [px= py=] [dbg=1]`: 24 meble, dłonie na meblu (śr. 0–5 cm), mebel ≤ 3 cm/klatkę. ODDANE.
6b. Paczka z meblem (Zestaw.cs, Skladanie.cs, tryb planu w GraczUrzadz.cs): prawdziwa siatka mebla dzielona na 2–8 części, plan z obrysem przy paczce, trzymane E = wyjmowanie i wstawianie części rękami, puszczenie = przerwa, ponowne E = dalej; dywan rozwijany z rulonu. Próba `bash proby/D/paczki.sh "typ,typ" "typ pauza=1"` (też `nies=1`): 24 typy złożone, 8–25 s, część ≤ 7,5 cm/klatkę, dłoń–część zwykle 0–6 cm (najgorzej 14–20 cm przez moment: kanapa, ekspres, stol2). W 1. osobie wzrok idzie za dłońmi (okoCel). ODDANE.
7. Zapis (ZapisD.cs): produkty (półka, podłoga, pas, karton), kartony w każdym stanie, meble złożone do połowy, dywan rozwinięty do połowy, kosz, worki, kłaki. Kolejność wczytania: meble (A) → Zaop.Wczytaj → IRzeczy.Wczytaj. Domyślnie pomija kartony w rękach kuriera i w furgonetce (`Zaop.Pomin`). Próba `sc=zapis`: 0 różnic, składanie da się dokończyć po wczytaniu. Rzut: było 64 cm/klatkę przy zamachu, jest 4,3. ODDANE.
Pomocnik niepotrzebny: E ma `ReceNpc : Wykonawca` (asystentka, kurier).
Dalej: próba całego obiegu w jednym ciągu (sc=obieg), STEROWANIE.md.
## 27.12 – zgłoszenia po graniu w wersję wczesną
A. MYCIE / trzęsienie ekranu. Przyczyny: (1) poza zależała od zasięgu ręki bez histerezy: schylenie samo znosiło warunek schylenia i tak w kółko; (2) kamera 1. osoby wisiała na kości głowy; (3) w Czlowiek.cs (C) `gora=wys>.22` ucina pochylenie z 0,5 do 0,26 rad w jednej klatce (u mnie obejście: dłoń przy pracy najwyżej 19,5 cm nad barkiem; C powinno to wygładzić). Teraz przy stole i wannie postać zawsze stoi prosto, poza zmienia się tylko przy zwierzaku na podłodze (najwcześniej co 1 s, szeroka histereza), oko ma martwą strefę i sprężynę krytycznie tłumioną, 3. osoba tak samo, tułów nie goni każdego ruchu celownika, dłoń ma rozpęd i hamowanie. Próba `bash proby/D/drgania.sh "wanna 8 husky 1" …` (tryb 1 = 1. osoba, 3 = 3. osoba, p = kamera pracy), po 60 s, 15 zestawów: zmiany pozy 0,03–3,35/s → 0; kamera przy nieruchomej myszy (przyspieszenie max): tryb 1: 7–68 → 3–7 m/s², tryb 3: 0–90 → 1–5; tryb p wzrósł z 0–1 do 2–5, bo groomerka sama podchodzi. Zostało: raz (owczarek, tryb p) pojedyncze szarpnięcie głowy 10 cm/klatkę, w powtórce nie wystąpiło. ODDANE.
B. Postawa przy strzyżeniu: prosta (głowa ≥ 1,41 m, pochył ≤ 30°), ostrze śr. 1–4 cm od celownika po dojściu na miejsce (nożyczki było 9–12 cm: nadgarstek nie sięgał zadanego obrotu, teraz obrót narzędzia dobierany do nadgarstka), druga dłoń trzyma zwierzaka. `bash proby/D/strefy.sh husky fretka -- nz=3 ile=8 czek=3.6`. ODDANE.
C. Uwagi A: krawężnik (WysUlicy, kamera płynnie 0,7 cm/klatkę, kolizja nie zahacza), jasne tworzywo w słońcu przygaszone, naklejki pojemników nie świecą, pojemniki odsunięte od witryny (stały w ścianie). ODDANE.
`run`: 133/183 (przedtem 135; te same rodzaje odmów: za wysoko albo celownik trafia w sąsiednią rzecz).
## Nieosiągalne rzeczy (nie latają, postać odmawia)
butla_07–09 i pudlowka_01 za wanną (0,95 m w głąb).
Pułapki: ROUGHNESS < 0.11 = czarne piksele; kopie .cs poza src trafiają do kompilacji; Dlon/Reka: +X palce, +Y grzbiet, kciuk prawej = −Z; Python: $PYV plik.py (nie `python -`).

### 27.12 D. Sierść na blacie: zgarnianie dłonią, zmiotką i do szufelki (`src/Rzeczy/Zgarnianie.cs`) – ODDANE
- Gracz: celuje w blat, ladę albo wannę i trzyma E lub LPM bez narzędzia. Spokojny ruch kursora = dłoń idzie za nim; kursor stoi albo lata = dłoń sama robi pełne pociągnięcia w tym miejscu, aż za krawędź. Kłaki jadą przed dłonią, spadają fizycznie, zostają na podłodze (miotła, szufelka).
- Zmiotka do blatu wisi pod blatem przy stole (rodzaj „zmiotka", model od agy w blender/prod.py), jest szersza i sięga dalej. Szufelka w lewej ręce wędruje pod krawędź i łapie to, co spada.
- 3. osoba: postać sama robi krok albo obchodzi stół do reszty. 1. osoba: najwyżej 60 cm bez klawiszy ruchu, dalej podpowiedź „podejdź z innej strony".
- Asystentka: `Zgarnij(()=>dalej, null, wysokoscBlatu, punktBlatu)`; kończy się sama, gdy nic nie zostało.
- Test `bash proby/D/blat.sh "stol reka stoi" …`, 60 kłaków, próg końca 8%: stół dłoń 17–25 s, zmiotka 16–24 s, lada dłoń 18–21 s, zmiotka 11 s, szufelka łapie ok. 32–39 z 60. 1. osoba z jednej strony stołu zdejmuje 40–54 z 60.
- Znane: w wannie zostaje ok. 1/3 kłaków przy ścianie, bo ręka tam nie sięga (spłukać prysznicem). Czubek zmiotki w wannie wchodzi do 2,5 cm w dno.
- Shader klak.gdshader = poprawka B (jaśniejsze kłaki), moich zmian w nim nie było.

## 27.12 D. Druga wanna: paczka z ulicy, woda, drugi prysznic (porcja 1 punktu 3)
- Ciężką paczkę (ponad 26 kg) gracz pcha po podłodze już od ulicy: podpowiedź „Pchaj ciężką paczkę…", kółko obraca. Trasa ulica → drzwi salonu → druga myjnia: 78 kg, 74 s, dłonie najwyżej 6,3 cm od krawędzi, paczka nie skacze.
- `Rzeczy.DrugiPrysznic(IMebel)` gotowe dla E: zwraca słuchawkę tej wanny (id `sluchawka_<id mebla>`), działa tak samo jak pierwsza. Dopóki wanna nie jest podłączona, słuchawki nie da się wziąć (komunikat „Najpierw podłącz wodę…").
- `Wykonawca.PodlaczWode(przylacze)` (E przy wannie): ciepła i zimna do zaworów na ścianie, odpływ do kratki, ok. 17 s. `PodlaczWode(p,null,true)` odłącza (w trybie urządzania). Wanny z podłączonymi wężami nie można przesuwać. Za daleko od rur = komunikat.
- `Rzeczy.Przylacza[i].Podlaczona` mówi, czy wanna nadaje się do pracy. Stan wody jest w zapisie (`woda`).
- `Lina.Luk`: najmniejszy promień gięcia; luźny wąż leży łagodnym łukiem.
- Test: `proba=ProbaWanna sc=droga` i `sc=woda`.

## 27.12 D. Platforma na kółkach i cały ciąg drugiej wanny (porcja 2 punktu 3)
- `src/Rzeczy/Platforma.cs`, model „platforma" w prod.json/.bin. Stoi oparta o ścianę między krzesłami a końcem lady (4.92, 2.6). Bierze się ją jedną ręką za krawędź, wisi przy nodze.
- Z platformą w dłoni i ciężką paczką na oku: E „Podłóż platformę pod paczkę" (`Wykonawca.Podloz(karton)`): kładzie ją obok, wolną ręką unosi koniec paczki, wsuwa platformę, opuszcza. 8 s, dłonie najwyżej 6,5 cm od chwytów, nic nie skacze. Puste ręce i E na platformie: „Zsuń paczkę z platformy" (`ZPlatformy`), 7 s.
- Paczka na platformie jedzie 0,92 m/s: ulica → druga myjnia 21 s zamiast 74 s. Paczkę można otworzyć i rozpakować wprost na platformie. `Rzeczy.PodPaczka(paczka)`, `Rzeczy.NaPlatformie(platforma)`.
- Cały ciąg `proba=ProbaWanna sc=calosc`: otwarcie 12 s, składanie 33 s, woda 17 s, słuchawka w dłoni. `sc=plat [zd=1|odl=1|typ=stol2]`: podkładanie, zdejmowanie, odnoszenie, jazda.
- Przy składaniu postać obchodzi otwarte pudło (`Obejscie`), wcześniej przez nie przechodziła.
- Kamera 3. osoby w środku nie wyjeżdża nad lampy i sufit (najwyżej 2,52 m); wcześniej przy patrzeniu stromo w dół obraz robił się ciemny.

## 27.12 D. Ciężka paczka we dwoje (porcja 3 punktu 3)
- Gdy asystentka pomaga (`Gracz.Pomocnik`), a paczka waży ponad 26 kg: „Nieście razem…". Asystentka idzie do drugiego końca, obie osoby kucają, chwytają boki, podnoszą i niosą. Ulica → druga myjnia 29 s, dłonie asystentki najwyżej 8,4 cm od krawędzi, przy odkładaniu znów kucają. Na ulicy asystentka schodzi z krawężnika. Gdy przy którymś końcu nie ma miejsca, gracz pcha paczkę sam.
- WYŁĄCZONE, dopóki E nie zmieni pętli `Asystentka.Pomagaj`: `Gracz.PomocPaczki=true` przy starcie, a w pętli `if(g.G.PomocZajeta){ t=0; yield return true; continue; }` przed ruchem. Bez tego pętla E i moja przesuwałyby ją naraz.
- Test: `proba=ProbaWanna sc=droga pom=1 [kam=1 odl=2.6 ang=1.3]`.

## 27.12 D. Punkt 4: niesiony zwierzak, obieg, sterowanie
- Beżowy klocek pod postacią (g_niesie) to `AtrapaKarton` z części E, widoczny tylko przy zaopD=0. E ma już prawdziwe zaopatrzenie domyślnie, więc w grze go nie ma.
- Pies w ladzie: kolizja wyłączała się przy obrocie w miejscu i po podniesieniu ze stołu. Teraz obrót przy meblu jest ograniczany z wyprzedzeniem (postać cofa się do 0,5 m), a po zdjęciu ze stołu robi krok w tył. Test `proba=ProbaGracz sc=niespies g=<gatunek>`: husky, corgi, jamnik, ragdoll, doodle, królik, mops, owczarek: wejście najwyżej 2 cm przez jedną klatkę (wcześniej 11 cm przez cały czas), bez drgań obrotu.
- `proba=ProbaZaop sc=obieg`: wszystkie czynności „ok", 159 s, postać najwyżej 2,2 cm/klatkę.
- STEROWANIE.md uzupełnione (tabela dla gracza i nowe metody).

## 27.12 D. Platforma: glowa i kamera poza paczka
- Przy podkladaniu i zdejmowaniu glowa wchodzila w uniesiony koniec paczki (w 1. osobie widac bylo wnetrze kartonu). Teraz osoba staje dalej (`OdKonca=.49`), a deska wchodzi plycej (`Podkladanie.Wej=.05`, srodek ciezkosci paczki zawsze nad deska).
- `Wykonawca.sciana`: plaszczyzna konca paczki; `Gracz.Oko1` zatrzymuje kamere 1. osoby lagodnie ok. 13 cm przed nia.
- Pomiar (`ProbaWanna sc=plat zd=1`): oko 7 cm od paczki przy podkladaniu, 3-4 cm przy zdejmowaniu; 8,3-8,8 s i 7,4-8,0 s; dlonie do 6,7 cm (wanna2), 8,9 cm (kanapa). Zrzuty z obu kamer obejrzane.

## 27.12 D. Sierść w wannie: spłukiwanie do odpływu
- Słuchawka w dłoni + celownik na dnie wanny + LPM: ręka kieruje strumień tam, gdzie patrzysz, woda moczy kłaki i spycha je do kratki odpływu, tam wir je wciąga (`src/Rzeczy/Splukiwanie.cs`). Sięga też pod ścianę. Podpowiedź pojawia się sama, gdy w wannie leżą więcej niż 3 kłaki.
- Pierwsza wanna nie miała odpływu w modelu: dodałem stalową kratkę (węzeł „odplyw"). Kręgi i piana na wodzie idą teraz za strumieniem, a nie zawsze pod kranem.
- Asystentka: `Splucz(trwa, dnoWanny)`; `Rzeczy.Wanny()`, `KlakiO.WWannie(dno)`.
- Test `proba=ProbaBlat gdzie=wanna nar=splucz|spluczn [os=1|kam=1 ang=2.3]`: z 60 kłaków zostaje 0, 6-19 s gracz, 11-37 s asystentka, dłoń najwyżej 3,3 cm/klatkę. Zrzuty z obu kamer obejrzane. Druga wanna (wanna2) nie była w tej próbie.
- Poprawki po próbie z drugą wanną: (1) strumień przelatywał przez cienkie dno wanny i rozbryzgiwał się pod nią, teraz zatrzymuje się na dnie (dotyczy też mycia zwierząt); (2) mapa wysokości (`Kolumny`) nie zapominała podłogi po ustawieniu mebla, więc w dokupionej wannie i na nowych blatach kłaki spadały przez mebel; teraz czyści się po `IRozbudowa.Zmiana`; (3) ręka poprawia celowanie według miejsca, w które woda naprawdę pada.
- Druga wanna: `proba=ProbaWanna sc=calosc spl=1`: 40 kłaków -> 0 w 7,7 s. Pierwsza: 60 -> najwyżej 1-2, gracz 6-15 s, asystentka 8-31 s.
- `sc=obieg` po połączeniu z cudzymi zmianami: wszystkie czynności „ok", 159 s, postać najwyżej 2,2 cm/klatkę.
- Do A: przy ciepłej wodzie para nad wanną ma widoczne proste krawędzie (kwadraty) na tle blachy; to nie mgiełka D, wyłączenie mgły w `para.gdshader` nie pomogło.
