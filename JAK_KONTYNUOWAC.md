# Jak wznowić pracę na innym komputerze

## Co jest w repozytorium
- `kod/` – cały projekt gry (Godot 4.8 .NET, C#): źródła, shadery, modele, tekstury, skrypty Blendera, testy.
- `blender_strzyzenie/` – scena i skrypt strzyżenia doodla do Blendera (4.5 i 5.3).
- `notatki/` – stan prac poszczególnych części: A salon, B zwierzęta, C ludzie, D przedmioty i gracz, E rozgrywka.
- Najpierw przeczytaj `kod/STAN_CALOSC.md` (stan i lista rzeczy do zrobienia), potem `kod/KONTRAKT.md` i `kod/ROZBUDOWA.md`.

## Uruchomienie projektu
1. Zainstaluj **Godot 4.8 w wersji .NET** z szablonami eksportu oraz **.NET 10 SDK**.
2. Pobierz repozytorium i otwórz w Godocie plik `kod/project.godot`. Pierwszy import zasobów chwilę potrwa.
3. Uruchom grę klawiszem F5.

## Budowanie EXE
W `kod/narz/env.sh` popraw ścieżki do Godota (`G`) i .NET (`DOTNET_ROOT`), utwórz obok `kod` folder `Groomer_EXE`, a potem w Git Bash, w folderze `kod`:

    source narz/env.sh
    eksport

Eksportuj tylko tą komendą. Ustawia ona importer „keep” dla plików czytanych wprost, a bez tego w EXE brakuje tekstur.

## Czego tu nie ma
- Skrypty w `kod/blender/C` (ludzie) korzystają z bazy MakeHuman/MPFB, a `kod/blender/A` (salon) z plików z Poly Haven i dużych plików pośrednich. Są potrzebne tylko do ponownego wygenerowania modeli. Gotowe modele są w `kod/dane`.
- Skrypty w `kod/blender` mają wpisane ścieżki `D:/gra/...`, które na innym komputerze trzeba zmienić.
- Starszej wersji gry w przeglądarce (three.js).
