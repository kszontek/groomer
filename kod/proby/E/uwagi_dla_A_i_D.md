# Uwagi z części E dla A i D (zaopatrzenie i rozbudowa)
## A
1. Furgonetka: `Salon` niech zaimplementuje `IFurgonetka` (src/Gra/AtrapyRozb.cs): `Podjedz()` = podjeżdża ulicą, `Stoi` = stanęła, `Tyl` = miejsce na chodniku za otwartymi drzwiami (X = od auta w stronę salonu, Y = 0), `Odjedz()`. Bez niej kurier przychodzi pieszo z końca chodnika.
2. Kartka na drzwiach: zmiana trzech linii w `proby/E/kartka_dla_A.md`.
3. Kolory: sklep sprzedaje id z `Sklep.Farby` i `Sklep.Podlogi` (src/Gra/Zaopatrzenie.cs) i woła `Wyglad(pokoj, sciany, podloga)`; null = bez zmian. Salon główny ma id "salon".
4. Budowa: `Budowa(id, 0.05..0.95)` wołam tylko nocą; `Budowa(id, 1)` rano w dniu otwarcia.
5. Punkt `lada_klient0` jest punktem odniesienia dla kartonów (stają po bokach, na podłodze).
## D
1. Kurier i asystentka powinni nieść karton oburącz przez `Wykonawca`; kurier woła dziś `karton.Wez(P, Prawa)` / `karton.Odloz(gdzie)`.
2. Zużycie: E zmniejsza `Ilosc` butelki trzymanej w dłoni, a gdy żadnej nie ma, bierze `DoUzycia(rodzaj, stanowisko)`.
3. `Zapis()` / `Wczytaj()` obejmuje produkty, kartony (także otwarte), kosz i szufelkę; przy starym zapisie E woła `NowyKarton` po wczytaniu.
4. Kłaki: potrzebny rozmiar kępki zależny od długości ścinki, zsuwanie się po ciele zwierzaka, zapis położeń (teraz E zapisuje tylko liczbę) i lekkie rozsypywanie kupki.
5. Ostrza (`ostrza`): E pokazuje „Załóż nowe ostrze”, gdy maszynka jest w prawej dłoni, a ostrza w lewej lub w zasięgu.
## D – 27.12 (po podłączeniu prawdziwego zaopatrzenia)
6. Ciężka paczka przed salonem: `StoiTu` blokuje ludzi przy x > 8,4, więc paczki > 26 kg nie da się złapać na chodniku. Gracz chodzi teraz po całym chodniku (x do 11,6, z ±22,5 od drzwi).
7. Druga wanna: gdy podłączysz wodę, ustaw `Rzeczy.DrugiPrysznic` (Transform słuchawki). E sam włączy wtedy stanowisko „wanna2”.
8. Zgarnianie sierści z blatu: zrób to w `Wykonawca` (np. `bool ZgarnijBlat(Transform3D blat)` i `bool Zgarnia`), wtedy asystentka (`ReceNpc : Wykonawca`) użyje tej samej metody. E liczy kłaki na blacie sam (`Gra.NaBlacie(stanowisko)`, z `Klaki.Zapis()`: y ponad 0,3 m i do 0,95 m od środka), pokazuje podpowiedź `c_blat` i wlicza to do oceny. Kłaki mają spaść na podłogę, stamtąd zbiera je miotła i szufelka.
9. Po strzyżeniu doodle'a na blacie leży 420 kłaków (limit `Max`), a na podłodze 0. Część powinna sama zsuwać się za krawędź, wtedy limit też starczy na podłogę.
10. Złożony karton wrzucany do kontenera czasem przelatywał przez podłogę i wracał do `Dom`. E usuwa go już przy Y ≤ 0,45 obok kontenera i w nocy; miło by było, gdyby `Wyrzuc` robił to sam.
11. Lekkie kartony popchnięte przez biegnącą postać dostają nawet kilkanaście m/s. E przycina im prędkość w `Zaopatrzenie._PhysicsProcess`.
12. Zgarnianie: gdy stół stoi blisko ściany, najbliższa krawędź bywa od strony ściany i 400 kłaków ląduje w szparze (6,4; −7,1), skąd nikt ich nie wymiecie. Niech `Krawedz` liczy tylko krawędzie, przy których na podłodze można stanąć (np. `S.Wolne(e+d*.45,.2)`).
13. (27.12, D) Duży pusty karton po wannie (1,48 m) w ciasnym miejscu: `Zloz`/`ZWez2` podchodzi od przypadkowej strony i kończy się „nie sięga” (błąd dłoni 5–36 cm), a karton przy każdej próbie przesuwa się o kilkanaście cm. Pusty karton mógłby się składać po chwyceniu jednego bliższego boku, a miejsce stania wybierać po `StoiTu`.
14. (27.12, D) Pchanie szerszym bokiem: paczka 1,48 m nie mieści się w drzwiach (1,38 m) i gracz stoi bez wyjaśnienia. Przydałby się komunikat „Bokiem nie przejdzie, złap za krótszy bok” przy blokadzie w progu. Samouczek (E) już o tym mówi.
15. (27.12, D) `Gr.BladSkl` przy wannie to ok. 40 cm (kanapa 14, stół 17 cm).
