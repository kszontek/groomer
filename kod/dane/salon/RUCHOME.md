# Rzeczy ruchome salonu (dane/salon/ruchome.json + .bin) – dla części D
Wczytanie: `var d=new Dane("res://dane/salon/ruchome"); foreach(var r in d.J.GetProperty("rzeczy").EnumerateArray())`. Wszystko w układzie Godota (Y w górę, metry). Pola tablic: `[przesunięcie_bajtów, liczba_liczb, typ]`.
**Gotowe pomocnicze (src/Salon/MatSalon.cs):** `MatSalon.Wyglad(d,r)` → Node3D z siatkami (z poziomami szczegółowości), części ruchome jako dzieci o nazwie części z początkiem w osi obrotu; `MatSalon.Bryly(d,r)` → kształty wypukłe; `MatSalon.Tr(r.GetProperty("dom"))` → Transform3D domowy; `MatSalon.Rzecz(nazwaMat,wpis)` → wspólny materiał.
| pole | znaczenie |
|---|---|
| id, rodzaj, nazwa | jednoznaczny id (`maszynka_02`), rodzaj (`maszynka`), klucz tekstu |
| narz | liczba enum Narz (0 = brak) |
| masa | kg |
| dom | 12 liczb: osie x,y,z i początek (świat). Rzecz stoi/wisi tu na początku |
| chwyt | `wzdluz` – ręka obejmuje oś X (początek = środek chwytu, +X przód narzędzia, +Y grzbiet dłoni); `piesc` – pionowy uchwyt: butelki, suszarki, kubek, słoiki (+X przód/wylot, **góra rzeczy = −Z**, +Y = grzbiet prawej dłoni skierowany w bok); `oburacz` – punkty dłoni w `rece` |
| gora | kierunek góry w układzie rzeczy przy ustawieniu pionowym ([0,1,0] lub [0,0,-1]) |
| rece | [lewa, prawa] punkty chwytu dla `oburacz` (układ rzeczy) |
| czubek, kier | punkt pracy / wylotu i kierunek działania (układ rzeczy) |
| koniec | tylko `sluchawka`: miejsce przyłączenia węża (drugi koniec węża: `ISalon.Sluchawka`) |
| osie | części ruchome: `{nazwa:{p,os,zdejmij}}` – oś obrotu; nożyczki i obcinacz: `a`,`b` (obrót ±); spray: `spust`; kosz: `pokrywa` (otwieranie wokół os); słoiki: `pokrywka` (zdejmij=1 → podnieś). Części bez osi (`ostrze` maszynki – drgania wzdłuż Z; `wlacznik`; `pompka` szamponu – wciskanie wzdłuż +Z o 0,012) są też osobnymi węzłami |
| kol | lista brył wypukłych (punkty float32 xyz) |
| aabb | [min,max] rogi (Blender→Godot, uporządkuj składowe) |
| siatki | {cz (''=nieruchoma), m (materiał), p, nr, uv (float32), i (int32)}; indeksy w kolejności Blendera – dla Godota zamień 2. i 3. w trójkącie (robi to MatSalon.Siatka) |
| wisi | 1 = wisi na haku (ścierki – kształt wiszący) |
| kolka, siedzisko | stołek i wózek jeżdżą (małe tarcie) |
`mat[nazwa]`: tex (dane/salon/tex/{tex}_{kolor,normal,arm}.webp), k kolor liniowy, r szorstkość, m metal, arm/nor czy są mapy, p przezroczystość. UV mają już skalę.
**Shader:** shadery/salon/rzecz.gdshader (słońce + sondy + odbicia; parametr `mokre` 0..1), rzecz_szklo.gdshader (przezroczyste). Światło sond ustawia część A w globalnych sonda*.
Rzeczy leżą w stosach (ręczniki) i stykają się – trzymaj je zamrożone (Freeze) aż do pierwszego dotknięcia/uderzenia. Drzwi, drzwiczki klatek, kran, ekran, krzesła i stojaki są statyczne (część A).
Podgląd: `gra proba=ProbaRzeczy foto=... x= y= z= kat= poch= pole=` (współrzędne Blendera).
