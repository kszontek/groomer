# Część E (gra) – stan (aktualizacja 26.12, 18:40)
Testy (`source pod/bot.sh`): `dz <nazwa> bot=dzien|asyst szyb=16 ziarno=.. [gat= usl=a+b maxkl= dni= zam=t/szampon/premium*2+m/polka_mala eks=1]` w tle → `wy <nazwa>` skrót; `bash pod/mac.sh 1 doodle husky` macierz usług; zrzuty `ekr menu,rano,komp,... pre_`; portrety `bash proby/E/portrety.sh`; `bash pod/zab.sh` zabija tylko moje procesy.
## 1. Wyjątek przerywający bota – NAPRAWIONE, ODDANE
Przyczyna: bot szedł po zwierzaka, którego w tym czasie zabrał właściciel albo asystentka (usunięty węzeł). Teraz sprawdza przed każdym krokiem, czy zwierzak nadal jest. Drugi wyjątek: `S.Zapas["smakolyki"]` po przejściu na prawdziwe butelki. Dwóch kurierów naraz (karton zostawał na ulicy): blokada na czas wczytywania postaci.
## 2. Zaległości
- [x] KamPracy (kamera pracy z boku), HUD, godziny rezerwacji
- [x] kartka na drzwiach: ten sam stan z obu stron (GraPraca.DrugaKartka, gdy A nie ma pola kartka2)
- [x] dłoń w menu głaszcze psa po głowie
- [x] portrety 27 szt. z nowych modeli, z doświetleniem
- [x] asystentka: dni a1 i a2 bez błędów
- [x] strzyżenie, uszy, pazury na 16 gatunkach bez błędów (rasy bez strzyżenia zaliczają je od razu; długie krążenie ostrzem przy niedokończonej strefie ją wyrównuje); kąpiel sprawdzona wcześniej na 16
- [x] zamiatanie działa po strzyżeniu doodle, pudla, ragdolla
- [x] samouczek: kroki w0–w7 + rozpakowanie kartonu w wolnej chwili
- [x] zapis: pokój, meble, produkty, sierść i kolor ściany wracają po wczytaniu (bot dalej=1)
## 3. Zaopatrzenie
- [x] sklep z koszykiem, „W drodze”, kurier z podpisem, zużycie z butelek, brak sprzątania na noc, zapis mebli, pokoi, kartonów, przeniesienie starych zapisów (W=1), obowiązek „magazyn” asystentki (na atrapach kartonów; D ma w głównym projekcie tylko część swojej klasy Zaopatrzenie)
- [ ] prawdziwe kartony D, furgonetka A (IFurgonetka), postać `kurier` C
Uwagi dla innych: proby/E/uwagi_dla_A_i_D.md, proby/E/kartka_dla_A.md
## 5. Uwagi po oddaniu salonu (A) – ODDANE 19:20
- [x] kurier/karton: grunt z `Salon.WysUlicy`, karton powstaje w zamkniętej pace i kurier wynosi go rękami (Kurier.cs, ReceNpc.cs)
- [x] drugi stół i druga wanna: lista stanowisk (Stanowiska.cs), używają ich gracz i asystentka; `wanna2` czeka na drugi prysznic od D (`Rzeczy.DrugiPrysznic`)
- [x] „perfumy” u corgi: skończył się spray (0 ml), usługi nie dało się dokończyć. Teraz: usługa bez zapasu jest zablokowana przy przyjęciu („Zaproponuj bez…”), rozpoczętą da się skończyć, a gdy towaru nie ma nigdzie, spada z rachunku
- [ ] prawdziwe zaopatrzenie D jako domyślne (na razie `zaopD=1`)
## 6. Wersja na prawdziwych częściach (27.12, 13:05) – ODDANE
- [x] zaopatrzenie D jest domyślne (`zaopD=0` = stara atrapa do prób), `atrapy []` w wyniku bota; furgonetka A i postać `kurier` C podłączone; zapis przez ZapisD, zamówienie w trakcie dostawy też wraca z zapisu
- [x] meble składa się z paczki rękami (D: PlanujMebel/ZlozMebel); kurier stawia paczkę tam, gdzie da się ją od razu złożyć, z dala od przejść; w komputerze przycisk „Przestaw meble [U]”
- [x] wszyscy omijają kartony (Trasa.cs), obroty ludzi najwyżej ok. 6 rad/s, szturchnięty karton nie wystrzeliwuje
- [x] podpowiedzi samouczka idą za stanem (pies na rękach → „postaw go na stole”)
- [x] ulica (Ulica.cs): wyjście o każdej porze, miękka granica 16 m w bok i przy krawężniku, klient czeka spokojniej, pies na stole siada; `bot=spacer` 0 błędów w 1. i 3. osobie
- [x] przy zamówieniu wybór „Do środka / Przed salon” (`przed=1` w bocie)
- [x] 13:25 oddane: ulica do z=±24 (zasięg spaceru 22 m), duża paczka w Punkt("paczka_duza"), usunięty wyciek w Okna.cs
- [x] 27.12 oddane (2): prawdziwe zamiatanie asystentki i bota (Sprzatanie_.cs: miotła + szufelka → kosz → worek → kontener → nowy worek), czystość liczona osobno z podłogi i z blatów (Gra.KrokCzysto, NaBlacie, Zwierzak.Zastal) i wpływa na ocenę oraz opinie, podpowiedzi c_blat/c_podloga/c_zmiataj/c_wysyp, teksty czysto_zle/czysto_dobrze/czeka_sam (agy, przejrzane), strefa „klatka” u doodle'a kończy się za pierwszym razem (Pielegnacja.CelStrefy)
- [ ] czeka na D: zgarnianie z blatu dłonią (asystentka i gracz), ciężka paczka z chodnika, woda do drugiej wanny – prośby w proby/E/uwagi_dla_A_i_D.md punkty 6–11
- [x] 27.12 oddane (3) JĘZYK: domyślny jest polski. Angielski wziął się z ustawień gracza (`%APPDATA%/Groomer/ustawienia.json`, zapis z 26.12 21:49 w menu ustawień, w trakcie prawdziwej gry; testy nigdy tam nie pisały, tylko go czytały). Teraz uruchomienie z argumentami w ogóle nie czyta ustawień gracza (zawsze domyślne, po polsku; angielski: `jezyk=en`), zapisy testów idą do `user://testy/`. Pliku gracza nie ruszałem: ma w nim „en”, więc jego gra otworzy się po angielsku, dopóki nie kliknie „Polski”; przełącznik Polski/English jest teraz w menu głównym. Jego `zapis.json` (26.12 21:50, dzień 4) nietknięty.
- [x] 27.12 oddane (4): samouczek zawsze wynika ze stanu (Gra.KrokTeraz/TekstKroku: na stole mówi, co i czym teraz zrobić), sprawdzony logiem `ucz=1` na strzyżeniu i kąpieli; kamera pracy omija słupek stołu, także dokupionego (KamPracy.KpSlupek/KpZasl), a gdy słupek wejdzie w kadr, objeżdża łukiem za plecami; zgarnianie blatu dłonią (D) w samouczku, w ocenie czystości, u asystentki i w bocie; przewrócony kosz: podpowiedź, asystentka go stawia; ciężkie paczki „przed salon” kurier wnosi do środka, póki D nie zrobi noszenia z chodnika (`ciezkie=1` włącza wariant na dworze)
- [x] 27.12 oddane (5): kamera/podpowiedzi jak wyżej + kosz na śmieci nie przewraca się i nie wypada za ścianę, kartony wypychane ze złożonego mebla zsuwają się zamiast przeskakiwać (Zaopatrzenie.Spokojnie), nowy stół staje tylko tam, gdzie da się podejść z obu stron, sierść w niedostępnej szparze nie liczy się do oceny ani podpowiedzi. Bot po 3 dni z zapisem i wczytaniem w nowym procesie, 0 błędów: asyst a2 (regal_mag + magazynek + szampony), dzien (kanapa „przed salon”), dzien (stol2 + magazynek + szampony: dni 1–2)
- [x] 27.12 oddane (6) CIĘŻKA PACZKA I DRUGA WANNA: duża paczka przed salonem zostaje na chodniku; gracz pcha ją sam, na platformie albo niesie z asystentką („Pomóż mi nieść”; `Gracz.PomocPaczki`, `Asystentka.Pomagaj` oddaje ruch, gdy `PomocZajeta`). Drzwi stoją otwarte przy pchaniu i gdy paczka leży w progu. Wanna jest stanowiskiem dopiero po podłączeniu wody (Stanowiska.KrokWody), słuchawkę bierze się z właściwej wanny (`ZnajdzN`), miejsce szukane od zaworów. Podpowiedzi c_kartUlA/B/C, c_woda2. Bot: BotPaczka.cs, `razem=1`, `w2=1` (woli drugą wannę), `pok=lazienka`
- wyniki: wb (asystentka, wanna z chodnika we dwoje, magazynek) 3 dni z wczytaniem w nowym procesie, 0 błędów; wa (gracz, wanna) dni 1–2, 0 błędów, po wczytaniu 2 kąpiele w drugiej wannie; wc (stol2, regal_mag, magazynek) dni 1–2, 0 błędów
- suszenie: średnio 10 s, najwyżej 23 s czasu gry na 74 kąpielach (cała kąpiel ok. 80 s), nie jest za wolne; mops nie zmieścił się w limicie 75 s
- [x] 27.12 oddane (7): asystentka i gracz spłukują sierść z wanny (`Asystentka.Splukuj`, obowiązek „splucz” od razu po kąpieli; bot `klakiW=40`: pierwsza wanna 40 → 1, druga 40 → 0), asystentka podłącza wodę dokupionej wanny (`PodlaczW`, bot `wodaA=1`), koszyk nie przyjmuje drugiej wanny bez dobudowanej myjni (`BezPokoju`; sklep już wcześniej pokazywał „Najpierw: Druga myjnia”), podpowiedzi c_splucz/c_splucz2, bot nie zgłasza „zamiatanie nic nie dalo” przy pustej podłodze
- UWAGA koordynator: PRZED NASTĘPNYM EXE trzeba nałożyć łatkę proby/E/latka_D_niesienie.patch (jedyny plik: src/Rzeczy/GraczZwierz.cs, gotowy leży w D:/gra/groomer_prace/E/src/Rzeczy/GraczZwierz.cs). Bez niej gracz z małym psem na rękach potrafi utknąć przy obu wannach: zwierzak mieści się w niecce, a ścianka wanny nie puszcza. Po łatce groomerka po podniesieniu robi krok do tyłu, od zwierzaka (`wyj`, `ZaScianka`, `Wstecz`, `wychodzi`). `oddaj E` tej łatki nie przenosi, `wez E` by ją nadpisało
- [x] 27.12 oddane (8): bot rozpoznaje karton zabrany przez asystentkę (fałszywe „karton nie zlozyl sie”), dokładniejszy opis przy niedomiecionym blacie, usunięty zdublowany tekst w Teksty.cs i Komputer.cs
- suszenie mopsa: 9–17 s czasu gry (szyb=4, 6 i 10), nie jest za wolne
