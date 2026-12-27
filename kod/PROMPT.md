# GROOMER — prompt, który sam sobie napisałem

Zrób natywną grę na Windows (EXE, Godot 4.8, C#, Forward+/Vulkan) o prowadzeniu małego salonu groomerskiego. Widok z 1. i 3. osoby. Obraz ma wyglądać jak zdjęcie `groomer/blender/wzor.png`, futro jak `groomer/blender/wzor_futro.png`.

## Zasada nadrzędna: wszystko robię rękami
Nic się nie teleportuje i nic nie dzieje się „z menu”, jeśli da się to zrobić w świecie.
- **Każdy przedmiot w salonie można wziąć, nieść, odłożyć i rzucić**: butelki, szczotki, nożyczki, maszynki, suszarki, ręczniki, kosze, miski, stołek, wózek, miotła. Mają ciężar, spadają, turlają się i zostają tam, gdzie je odłożysz.
- **Narzędzie biorę z haka lub półki.** Klawisze 1–7 to pas narzędziowy: chowam tam to, co wziąłem. Zostawione narzędzie trzeba znaleźć.
- **Zwierzaka niosę na rękach albo prowadzę na smyczy**: lada → klatka → stół → wanna → stół → lada. Małego biorę pod pachę, średniego oburącz, dużego niosę wolno i z wysiłkiem albo pomaga mi asystentka. Zwierzak się wierci, gdy jest zdenerwowany.
- **Wanna działa jak wanna**: biorę słuchawkę z uchwytu (wąż się ciągnie), odkręcam wodę, ustawiam temperaturę, moczę, wyciskam szampon na dłoń lub sierść, pienię, spłukuję, wycieram ręcznikiem, zwierzak się otrzepuje i chlapie.
- **Strzyżenie**: długość zależy od nasadki i kąta, sierść zostaje tam, gdzie ją ściąłem, na podłodze trzeba ją zamieść.

## Spokojne tempo
- 3–5 klientów dziennie na początku, najwyżej 7 przy świetnej opinii. Nigdy nie więcej niż dwoje klientów w środku naraz.
- Klient czeka cierpliwie, można go posadzić na krześle. Dzień kończy się, kiedy obrócę kartkę, nie kiedy skończy się zegar.
- Zawsze widać jedną podpowiedź: co teraz.

## Asystentka
- Zatrudniam ją przy komputerze. Trzy kandydatki, różne umiejętności, tempo, stawka i charakter.
- Chodzi po salonie i naprawdę wykonuje pracę: przyjmuje klientów, kąpie, suszy, czesze, zamiata, odkłada narzędzia, pomaga nieść dużego psa.
- Wydaję polecenie, patrząc na nią i trzymając klawisz (koło poleceń), albo ustalam stały obowiązek. Uczy się, męczy, popełnia błędy, dostaje dniówkę, można ją zwolnić.

## Prowadzenie salonu
- Kartka OPEN/CLOSED na drzwiach zaczyna i kończy dzień. Klienci z ulicy płacą więcej, rezerwacje z komputera są pewne. Cztery klatki to twardy limit.
- Klient mówi, czego chce, i czasem się myli (np. chce ogolić husky'ego): mogę doradzić, dostaję za to lepszą opinię.
- Każdy zwierzak ma charakter: jeden boi się suszarki, inny gryzie przy pazurach. Karta stałego klienta to pamięta.
- Opinie wynikają z tego, co faktycznie zrobiłem: równość strzyżenia, suchość, spokój, czas. Po wizycie jest zdjęcie „przed i po”.
- Zarobki wydaję na sprzęt, wystrój, dodatkowe klatki i asystentkę.

## Obraz
- Prawdziwe lustro na ścianie i odbicia w metalu, wodzie i mokrej podłodze. Widzę w lustrze siebie, psa i ruch za oknem.
- Światło pośrednie wypalone w Cycles, słońce i cienie w czasie rzeczywistym, pora dnia od rana do wieczora.
- Skóra z podpowierzchniowym rozpraszaniem, prawdziwe fałdy ubrań, włosy z pasm, żywa mimika i oczy. Nikt nie wygląda jak lalka ani z gliny.
- Futro z pojedynczych włosów, reaguje na dłoń, wodę, wiatr z suszarki i cięcie. Krótkowłose psy mają widoczny krótki włos, mięśnie i fałdy skóry.
- Klimat: kurz w słońcu, para, krople, skroplona woda na lustrze, mokre ślady łap.

## Dźwięk
Maszynka zmienia ton na sierści, suszarka szumi, woda chlupie, dzwonek u drzwi, zwierzaki dyszą, mruczą i skomlą, za oknem ulica.

## Technika i odbiór
- 1440p, co najmniej 60 kl./s na RTX 4070; ustawienia od niskich po ultra. EXE uruchamia się bez instalowania czegokolwiek.
- Gotowe jest wtedy, gdy: automat przechodzi 2 pełne dni bez błędów w **wyeksportowanym EXE**, zrzuty obejrzane obok wzoru, każdy przedmiot da się wziąć i odłożyć, a wszystkie dotychczasowe braki z listy poprawek zniknęły.
