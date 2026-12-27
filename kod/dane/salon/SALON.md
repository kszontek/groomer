# ISalon – uwagi dla D i E (część A)
- `await Fabryka.Salon(rodzic)`; klasa `Salon` (src/Salon). Podgląd: `gra proba=ProbaSalon foto=... czekaj=1 [x y z kat poch pole] [godz=] [kup=a,b] [drzwi=1] [kl=1] [otw=1] [gora=1] [seria=wzor,lustro,okno,wanna,lada,drzwi,zaplecze,klatki,polki,podloga,mebel,ulica]`.
- Punkt(): dodatkowo `komputer_ja`, `kosz_ja`, `lustro_ja`, `klatka4,5(_ja)`, `prysznic` (wylot węża), `lampa`. `stol`, `wanna`, `klatkaN` = środek powierzchni, na której stoi zwierzę; `*_ja` = miejsce na stopy człowieka, +X w stronę przedmiotu. `drzwi` +X do środka; `lustro` środek tafli, +X od lustra; `komputer` środek ekranu, +X od ekranu.
- Krzesła klientów (`krzeslo0/1`): punkt na podłodze, przód +X, siedzisko `Salon.WysKrzesla`=0,455 m.
- KlatkaDrzwi(i,0..1), Drzwi 0..1: stan bieżący `DrzwiStan`, `KlatkaStan(i)`. Drzwi i drzwiczki to AnimatableBody3D (warstwa Swiat).
- Droga(): punkty y=0, omija też stojące na podłodze ciężkie (>2 kg) RigidBody z warstwy Rzeczy; cel może leżeć przy meblu. Drzwi traktowane jako przejście (otwórz je przed klientem).
- Kup: lampa_led, fotele, obrazy, klatki2 (Klatki=6), regal, rosliny.
- Woda i wilgoć: `Woda` (słuchawka) i `StrumienKranu` (kran), `Temperatura`; `Mokro(p,r,ile)` moczy podłogę lub blat, `MokroW(p)` zwraca 0..1, `Wytrzyj(p,r)` osusza (mop, ręcznik). `Para(ile)` dodaje parę, `ParaStan` = zaparowanie, `Przetrzyj(p,r)` ściera skroploną wodę z lustra. `Sluchawka` to węzeł prysznica: przestaw go do dłoni, strumień leci za nim.
- `Ekran` = SubViewport 1280×752; dodaj tam Control aplikacji komputera.
- Warstwy WIDOCZNOŚCI: 1 = wszystko i lustro, 2 = tylko kamera gry (nie w lustrze), 3 = tylko lustro. W widoku 1. osoby ciało gracza daj na warstwę 3, a dłonie na 2; kamera gry ma mieć CullMask bez warstwy 3 (np. `CullMask=0b011`).
- Rzeczy dynamiczne mają używać shadera `shadery/salon/rzecz.gdshader` albo dołączyć `wsp.gdshaderinc` (światło z sond SH); zwykły StandardMaterial3D dostanie tylko słońce i będzie ciemny w cieniu.
- `Godzina` 6..21; zmieniaj płynnie, sondy odbić odświeżają się co ok. 0,25 h.
- Miękki cień otoczenia (`Okluzja.cs`, `okluzja.gdshaderinc`): zwierzęta (przez IZwierze: PunktyChwytu, Pazury+Swiat, Obroza, Uszy, Wymiar, strefa `ogon`), ludzie i rzeczy z IRzeczy podpinają się same. Własny obiekt: co klatkę `salon.Okluder(srodek,r)` albo `salon.Okluder(a,b,r)` (kapsuła, metry, świat). Do strojenia: `okl=` siła, `oklO=` tłumienie odbić metalu, `kol=` kolano jasności przy oknie, `slonce=`, `alb=`/`ulj=` ulica. Próba: `proba=ProbaOkluzja seria=stol,podloga,lustro,klatka,polka,lada [mokro=1] [godz=] [por=1]`.
## Rozbudowa (IRozbudowa = `Rozbudowa.Pokoje(salon)`, klasa Salon)
- Układ mebla: początek = środek obrysu na podłodze (y=0, także meble ścienne), przód +X, szerokość wzdłuż Z. `Wymiar` = (szerokość, wysokość, głębokość).
- `Slot.Gdzie()` = środek dna rzeczy na półce, oś X do przodu mebla, Y w górę. `Miejsce` = (szer. , wys., głęb.) dostępnego miejsca. Transformacja jest żywa: rzecz w slocie ma jechać z meblem.
- `Przesun` można wołać co klatkę (tanio); trasy, sondy odbić i zdarzenie `Zmiana` liczą się 0,15 s po ostatnim ruchu. `Blad` ok. 1 ms.
- `Blad` zwraca: `kolizja` (mebel, wyposażenie, zwierzę), `sciana` (poza pokojem albo mebel ścienny nie na ścianie), `drzwi` (strefy wejścia, wanny, stołu, lady, klatek, drzwi), `przejscie` (odcina ważne miejsce lub obsługę mebla, 80 cm). Typowe użycie: `t=Przyciagnij(typ,t); b=Blad(typ,t,mebel); Obrys(typ,t,b==null)`.
- Na start stoi `polka_start` (mała półka, 6 slotów) na ścianie z lustrem obok lady.
- Próba: `proba=ProbaMebli m=typ:x:y:kat,... ob=typ:x:y:kat butle=1 test=1 wystawa=1 pok=magazynek` (współrzędne Blendera).

## Pokoje, kolory, typy mebli (punkty 2 i 3)
- `Budowa(id,p)`: `p` do 0,5 folia na nietkniętej ścianie, od 0,5 otwór za folią (w magazynku drzwi zostają zamknięte), 1 otwarte. Można cofnąć do 0 (wczytanie zapisu). Kolejność dowolna, `Wymaga` pilnuje sklep.
- Id pokoi: `salon`, `magazynek` (za szarymi drzwiami, 3,6×4,0 m), `lazienka` (3,6×4,0 m), `poczekalnia` (4,1×4,0 m, witryna na ulicę).
- Drzwi magazynku otwierają się same w stronę, w którą idzie człowiek albo kamera (`Salon.DrzwiMagazynku`, kąt w radianach).
- `Wyglad(pokoj, farba, podloga)`, null = bez zmian. Dozwolone id, nazwy i ceny: `Salon.Farby` (krem biel mieta blekit roz glina zielen grafit), `Salon.Podlogi` (gres deski deski_c lupek szach terakota mozaika beton). Odczyt: `Salon.WygladPokoju(id)`.
- Punkty mebli: `((MebelA)m).Punkt("blat")` daje układ w świecie. stol2: blat ja petla; wanna2: wanna ja prysznic odplyw; suszarka_st: wylot; klatka_d: boks0 boks1 ja; drapak: gora polka; kanapa i lawka: siad0 siad1; fotel: siad0; ekspres: kubek.
- Ruchome części: `Czesc("d0")` z osią w zawiasie. szafka i klatka_d: d0 d1 (obrót Y); zegar: godz min (obrót X); akwarium: ryba0..5.
- Rodzaj slotu: `reczniki` w wieszak_recz, reszta dowolna (null).
- Typy: regal_kosm polka_mala regal_mag szafka wozek wieszak_recz stol2 wanna2 (wymaga lazienka) suszarka_st klatka_d legowisko drapak kanapa fotel lawka stolik dywan dywan_o ekspres gablota akwarium monstera fikus kaktusy obraz1 obraz2 obraz3 zegar lampa_st kinkiet. Typy od `_` (folia) nie trafiają do sklepu.
- Pokój rysuje się tylko, gdy widać jego otwór; jego meble znikają razem z nim. `Mokro/Wytrzyj/MokroW` i okluzja obejmują wszystkie pokoje.
- Budowanie danych: `blender/tekstury.py` → `ciecie.py` → `pokoje.py -- id` → `wypiecz_p.sh id S L [B]` → `lm.py` → `eksport_a.py`; meble: `meble.py`.

## Ulica: furgonetka, kontener, fasada
Furgonetka jest na klasie `Salon` (metody jak w `IFurgonetka` części E): `Podjedz()`, `Odjedz()`, `bool Stoi` (stoi i ma otwartą pakę), `Transform3D Tyl` (gdzie staje człowiek, +X od auta, Y = jezdnia −0,138). Od wezwania do otwarcia paki mija 10–16 s, odjazd trwa do 17 s.
- `EtapAuta Auto`: Brak, Czeka, Jedzie, Staje, Otwarte, Zamyka, Odjezdza. `PakaZakryta` = drzwi zamknięte przed otwarciem: wtedy tworzyć kartony, nikt ich nie zobaczy. `DrzwiPaki` 0..1.
- `Punkt("kurier_karton")`: dno kartonu na podłodze paki (na postoju). Więcej kartonów: `Fura.GlobalTransform*Salon.MiejsceWAucie(i)`, i=0..3 na podłodze, 4..7 na nich.
- `Punkt("kurier_auto")` = miejsce kuriera za autem, `Punkt("kurier_kierowca")` = przy drzwiach kierowcy (od jezdni).
- `Salon.WysUlicy(p)`: wysokość gruntu (chodnik 0, jezdnia −0,138); bez tego człowiek za autem wisi 14 cm nad ulicą.
- Kontener: `Punkt("kontener")`, `kontener_ja`, `kontener_papier`, `kontener_papier_ja`; `Klapa` 0..1, `KlapaStan`, `KontenerWezel`. Gdy w scenie pojawi się węzeł `poj_*` (pojemniki części D), kontener A sam znika. Pojemniki D trzeba ustawić w tych punktach, bo ich dotychczasowe miejsce (x 9,02) wchodzi w fasadę.
- Lico budynku jest na x = 8,88–8,93, chodnik do 12,2. Na chodniku są kolizje i przeszkody tras: drzewa, latarnie, stojak, stolik kawiarni, kontener.
- Na zewnątrz w dzień ekspozycja schodzi do 0,62 (oko się przyzwyczaja), wieczorem bez zmian.
