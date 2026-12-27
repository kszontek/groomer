# Gracz i rzeczy – jak używać (dla części E)
Kolejność w klatce: `gracz.Krok(dt)` (sam woła `Postac.Krok`), zwierzęta i ludzie `.Krok`, na końcu `rzeczy.Krok(dt)`. Zwierzęta z `Fabryka.Zwierze` gracz widzi sam (`Zwierzyniec.L`); inne: `Zwierzyniec.Dodaj(z)`.
Akcje (InputMap, rejestrowane jeśli brak; `Wcisnij(nazwa,true/false)`): przod tyl lewo prawo bieg kucnij widok(V) akcja(E) odloz(G: trzymanie = podgląd, puszczenie = odłóż/odwieś) rzut(B, albo G+LPM) uzyj(LPM) cel(PPM) precyzja(Shift) obroc(R+mysz lub kółko) smycz(F) druga(Z) urzadz(U) pas1..pas7. Klawisze w gotowej grze ustala `Gra.Dom` (część E); `Gracz.KL` to tylko domyślne dla prób.
Dodatkowe metody klasy `Gracz`: WezRzecz(Rzecz,Strona?), OdlozTu(IRzecz,Transform3D), Odwies(IRzecz), RzucTeraz(v), Zuzyj(IRzecz), Zajety, ZaDaleko, CelZw (zwierzak pod celownikiem), Spojrz(p), ZaCiezki(z), Pomocnik / NiesDwoje(z,osoba), zdarzenia Podniesiony, Postawiony, PomocWolna, MiejsceZw, Zmeczenie, CzubekMiotly, Zamiata; statyczne Czulosc, OdwrocY, Pole.
`Podnies/Postaw/Smycz` to czynności w czasie (dojście, schylenie, chwyt) – koniec: `!Zajety` lub zdarzenie. Niesienie do klatki: `Postaw(Punkt("klatkaN"))` samo otwiera i zamyka drzwiczki. `WymusCel`: ułamek ekranu 0..1 lub piksele.
Napisy: `TxD.Pl`, `TxD.Nazwa`. Cząstki: piana woda mgla blysk serce banka lapa (ślad; v = kierunek) zel.

## Woda, kłaki, cząstki (etap 3–4)
- Prysznic: `S.Woda=true` + słuchawka w dłoni + `Wlacz(true)` → strugi, rozbryzg, `S.Mokro`. Gdy ktoś trzyma słuchawkę, D ustawia `Salon.StrumienKranu=false`.
- Spray, pompka szamponu i suszarka robią własną mgiełkę / żel / podmuch. `Czastki("krople"|"mgla")` wołane przy czubku włączonego narzędzia (<10 cm) są pomijane, żeby nie dublować.
- Typy `Czastki`: piana, krople (=woda), mgla, blysk, serce, banka, zel.
- `Zamiec(p,r)`: kłaki zbierają się w kupkę jadącą za miotłą i zostają na podłodze, dopóki ktoś nie zbierze ich na szufelkę i nie wysypie do kosza; r>10 czyści wszystko od razu. `KlakiIle` nie liczy zamiecionych.
- Mokre zwierzę (kanał „mokre” w X) samo kapie i zostawia ślady łap na podłodze.
- Przy suszarce, sprayu i prysznicu gracz robi mały krok w tył, jeśli stoi za blisko i nie trzyma klawisza ruchu.

## Dla gracza: co i czym (27.12)
| Co | Jak |
|---|---|
| Wziąć, użyć, porozmawiać | E |
| Odłożyć w wybranym miejscu / na swoje miejsce | przytrzymaj G (podgląd), puść |
| Praca narzędziem na zwierzaku | LPM; postać sama podchodzi i dobiera postawę, kółko przybliża kamerę |
| Obrót odkładanej rzeczy, paczki, mebla | kółko myszy |
| Sierść z blatu dłonią | puste ręce, patrz na blat, przytrzymaj E |
| Sierść z blatu zmiotką | weź zmiotkę wiszącą przy stole, dalej tak samo; szufelka w lewej ręce łapie to, co spada |
| Sierść z wanny | słuchawka w dłoni, patrz na dno wanny, przytrzymaj LPM: woda spycha sierść do odpływu |
| Sierść z podłogi | miotła na kupkę, potem szufelka i kosz |
| Karton | E bierze, przytrzymane E rozcina taśmę; pusty: przytrzymane E składa na płasko |
| Ciężka paczka (ponad 26 kg) | E łapie i pcha po podłodze, W/S/A/D jedzie, kółko obraca, E stawia |
| Ta sama paczka szybciej | platforma na kółkach stoi przy końcu lady: weź ją, spójrz na paczkę, E „Podłóż platformę"; zdjęcie: puste ręce, spójrz na platformę, E |
| Ta sama paczka we dwoje | poproś asystentkę o pomoc, potem E na paczce (po włączeniu przez E `Gracz.PomocPaczki`) |
| Mebel z paczki | po otwarciu E „Złóż", obrys idzie za wzrokiem, kółko obraca, E zaczyna składać (trzymaj), G rezygnuje |
| Przestawianie mebli | U włącza tryb urządzania, E łapie mebel, kółko obraca, E stawia, U kończy |
| Druga wanna: woda | E przy wannie „Podłącz wodę i odpływ"; przed przesunięciem w trybie urządzania „Odłącz" |
| Zwierzak na ręce / smycz | E / F |

## Nowe metody (27.12)
- `Podloz(karton)`, `ZPlatformy(karton)`, `Rzeczy.PodPaczka(karton)`, `Rzeczy.NaPlatformie(platforma)`.
- `PodlaczWode(przylacze, trwa, odlacz)`, `Rzeczy.DrugiPrysznic(mebel)`, `Rzeczy.Przylacza[i].Podlaczona`.
- `Zgarnij(trwa, null, wysokosc, punkt)` – sierść z blatu, także dla asystentki.
- `Gracz.PomocPaczki` (static), `Gracz.PomocZajeta`: gdy prawda, pętla asystentki nie może jej przesuwać.
- Niesiony zwierzak ma własną kolizję: zatrzymuje się na meblach, obrót przy meblu cofa postać o krok. `Gracz.WejscieZw` = głębokość wejścia w mebel (do prób).
- `Splucz(trwa, dnoWanny)`: asystentka ze słuchawką w prawej dłoni spłukuje sierść z wanny do odpływu, sama kończy, gdy czysto (`S.Woda` ustawia sama). `Rzeczy.Wanny()` = dna i odpływy (druga wanna dopiero po podłączeniu wody), `Rzeczy.KlakiO.WWannie(dno).Count` = ile sierści leży w wannie.
