# ROZBUDOWA SALONU I ZAOPATRZENIE (życzenie użytkownika z 26.12.2026)
„Gra ma być realna, więc nic nie powinno się teleportować. Kosmetyki trzeba podnosić, później odłożyć, tak samo sprzątnąć sierść. Możliwość dokupowania mebli: mamy podstawę i budujemy, możemy rozbudować pomieszczenia. Trzeba zamawiać kosmetyki, a jak mamy kupiony magazynek, to tam niesiemy.”

## Zasada nadrzędna
Każda rzecz ma jedno miejsce w świecie i przemieszcza się tylko w czyichś rękach, na wózku, w paczce albo siłą fizyki. Żadnych pojawień i zniknięć na widoku gracza. Zapas = to, co naprawdę stoi w salonie, a nie licznik w menu.

## Obieg kosmetyków
1. **Komputer**: zamówienie (koszyk, dostawa zwykła następnego ranka, ekspres za dopłatą tego samego dnia po 1–2 h gry). Pieniądze schodzą od razu.
2. **Kurier**: furgonetka staje na ulicy, kurier wnosi karton i stawia go przy ladzie (gdy zamknięte: przed drzwiami). Większe zamówienie = kilka kartonów, meble w dużej paczce wnoszą kurierzy.
3. **Gracz** niesie karton oburącz (postawa, wolniejszy krok), stawia go gdziekolwiek jest miejsce, przytrzymuje E i rozcina taśmę, klapy się otwierają, w środku widać prawdziwe butelki.
4. Butelki wyjmuje się po jednej (dwie ręce = dwie sztuki) i stawia na półce: podpowiedź pokazuje wolne miejsce, ruch wykonuje dłoń. Pusty karton: złożyć i wynieść do kosza.
5. **Używanie**: butelka stojąca przy wannie/stole ubywa naprawdę (poziom płynu). Pusta = bierzemy nową z półki lub magazynku, pustą do kosza. Bez zapasu w salonie usługa nie idzie.
6. Bez magazynku miejsca jest mało (półka w salonie, ok. 6 sztuk), więc kartony zawadzają na podłodze. **Magazynek** daje regały na 40+ sztuk.
7. Asystentka z obowiązkiem „magazyn” robi to samo, własnymi rękami.

## Sprzątanie
Miotła zgarnia sierść w kupkę → szufelka (osobna rzecz, trzymana drugą ręką) → zawartość widać na szufelce → wysypać do kosza → kosz się zapełnia, worek zawiązać i wynieść do kontenera na ulicy → założyć nowy worek. Mokrą podłogę wytrzeć mopem/ścierką. Koniec dnia NIE sprząta sam: rano jest tak, jak zostawiono.

## Budowanie
- Start: skromna podstawa (jest dzisiejszy salon, ale bez dodatków). Sklep z meblami: regał na kosmetyki, szafka, wieszak na ręczniki, drugi stół, druga wanna, suszarka stojąca, klatki, kanapa/fotele, stolik, dywan, lampy, rośliny, obrazy, ekspres do kawy, akwarium, drapak, gablota.
- **Tryb urządzania** (po godzinach albo gdy nie ma klientów): łapiemy mebel i przesuwamy po podłodze własnymi rękami (obrót kółkiem, przyciąganie do ścian i siatki 5 cm, zielony/czerwony obrys: kolizje, przejście min. 80 cm, dostęp do drzwi i klatek). Ciężkie meble: suwanie z oporem i dźwiękiem albo z asystentką.
- Nowy mebel przychodzi w paczce, stawia się paczkę tam, gdzie ma stać, i składa (przytrzymaj E, części wskakują po kolei z rąk, 5–10 s).
- **Pomieszczenia** (drogie, etapami): 1. magazynek, 2. łazienka dla psów/druga stanowiskownia, 3. większa poczekalnia. Po zakupie ekipa pracuje po zamknięciu: folia na ścianie, wieczorem robotnicy, następnego dnia otwarte przejście i pusty, surowy pokój do urządzenia.
- Ściany i podłogi: kilka kolorów farby i podłóg do kupienia.

## Kto co robi
| Część | Zakres |
|---|---|
| **A** | Pomieszczenia (geometria, światło/lightmapy lub sondy dla każdego wariantu, przejścia, kolizje, Droga), meble jako obiekty przestawialne (klasa wykonująca `IRozbudowa`), sloty na półkach, obrys, kolory ścian, furgonetka i kontener na ulicy, folia budowlana. Uwaga na wypieki: meble przestawialne NIE mogą być wypieczone w lightmapie (cień z okluzji ruchomej + sondy). |
| **D** | Karton (zamknięty/otwarty/złożony), butelki i opakowania z poziomem płynu, stawianie dłonią w slot, niesienie oburącz, nóż, szufelka, worek, mop; obsługa trybu urządzania (łapanie i suwanie mebli); paczka z meblem i składanie. |
| **E** | Sklep w komputerze (koszyk, dostawa), ekonomia i ceny, kurier i ekipa, zużycie z prawdziwych butelek, obowiązek „magazyn” asystentki, zapis układu (meble, pokoje, półki, kartony, worek), samouczek, podpowiedzi. |
| **C** | Postać kuriera (id `kurier`) i robotnika (id `robotnik`) po skończeniu włosów i brody. Do tego czasu E używa `k7`/`k8`. |

Wspólne typy: `src/Rdzen/Rozbudowa.cs`. Brakuje czegoś: dopisz u siebie i zgłoś w raporcie.
