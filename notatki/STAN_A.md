# STAN części A (salon)
- [x] rzeczy ruchome, salon statyczny, kolizje, Punkt, Droga, drzwi, klatki, Kup ODDANE
- [x] wypiek S/L/B + sondy (blender/wypiecz.sh, lm.py) ODDANE
- [x] kadr wzoru dostrojony (Swiatlo.cs, Stroj()), lustro (Lustro.cs), ulica (Ulica.cs, blender/ulica.py), efekty (Efekty.cs) ODDANE
- [x] końcowy przegląd, SALON.md, skrypty w groomer_godot/blender/A ODDANE
- narzędzia: `bash pod/ser.sh ujecia [arg=]` -> pod/ark.png; `$PY blender/stat.py pod/s_wzor.png` porównanie z wzorem

**26.12 00:48 PRZERWANE w trakcie pracy – co nieoddane i co dalej: D:/gra/groomer_godot/STAN_CALOSC.md**
- [x] okluzja od ruchomych ciał, obwódka SSR, przygaszone okno i podłoga ODDANE; porównanie pod/przed_po.jpg
## ROZBUDOWA (ROZBUDOWA.md, IRozbudowa)
- [x] 1. Meble.cs (IRozbudowa w klasie Salon), modele: blender/meble.py + meble_lista.py -> dane/salon/meble.*; regal_kosm 24 sloty, polka_mala 6, test=1 przechodzi. ODDANE
- [x] 2. magazynek: Pokoje.cs (Budowa, folia, drzwi, zaslony, widocznosc), blender/{tekstury,ciecie,pokoje,pokoj_*,wypiek_p,lm,eksport_a}; regal_mag 48 slotow
- [x] 3. 30 typow mebli (meble_lista.py, meble_lista2.py), lazienka, poczekalnia, Farby/Podlogi; test=1 zle=0; 1440p 3,7-4,1 ms
- [x] 4. ulica: Fasada.cs (szyld, sasiedzi, zaklejona witryna, cien budynku, ekspozycja na zewnatrz), Furgonetka.cs (podjazd, paka, odjazd, kontener), blender/{fasada,kurier,kurier_tex}.py, shadery/salon/{zewn,dal}; test ulica=1 i ulica=2 zle=0 (dlugie testy: klatki=999999). ODDANE 26.12
- [x] 5. przeglad 1. i 3. osoba dzien/wieczor (ulica, magazynek, poczekalnia), GPU 1440p przy spokojnej karcie: sala 4,0 + lustro 0,65 ms, ulica 4,1 ms. ODDANE
- [x] scalenie z D i E: Salon wykonuje IFurgonetka, pojemniki D ustawiane pod murem (UstawPojemniki), kartka2 od srodka drzwi; bot E z zamowieniem: kurier przyjezdza i wnosi karton
- [x] 6. auta 3D: blender/auta.py (sedan, suv, kompakt x 2 poziomy szczegolu, kolo, zapora) -> dane/salon/auta.*, src/Salon/Auta.cs (parkowanie x=19.03, pasy 13.8 i 16.6, hamowanie przed graczem, swiatla), lakier w zewn.gdshader. ODDANE
- [x] 7. dwor: Fasada.Dwor(u) - mgla, niebo z chmurami, odbicia w szybach, ciemniejszy asfalt; tylko gdy kamera x>8.3; swiatlo latarni (latarnie.gdshaderinc). Okno od srodka bez zmian. ODDANE
- [x] 8. odbity kolor po malowaniu: wypiek_b.py/wypiecz_b.sh -> lm.py -> dane/salon/barwa.bin; Swiatlo.Odbarw/Zmiany; sprawdzian spr_barwa.py: ok. 2% od prawdziwego wypieku (zestaw S). ODDANE
- [x] 9. przepalenia: zasieg cienia slonca 25 m (bylo 16: slonce przeswiecalo przez mury w glebi i w lustrze), polysk slonca .10, biel_sl, diffuse_lambert. ODDANE
- [x] 10. wyjscie z gry: salon bez wyciekow (kartka); reszta u B i E: proby/A/uwagi_dla_B_D_E.md. Fatal error nie wystapil w 36 probach
- [x] 11. ulica do chodzenia: kolizje domow, drzew, latarni, zapory na chodnikach z=+-24, koniec jezdni z=+-27, punkty paczka_duza i paczka_duza_ja; test proba=ProbaSpacer zle=0. ODDANE
- [x] 12. kurier we wlasciwej grze: proba=ProbaKurier (bot, zrzuty z ulicy); KrokFurgonetki dzieli dlugi krok, zeby auto nadazalo za zegarem gry. ODDANE
- [x] 13. para nad wanna: calkowity szum (bez kwadratow), zanik do zera na brzegu, miekko przy powierzchniach i przy kamerze, 22 czastki; wzor zalezny tylko od numeru czastki (wczesniej od polozenia: migotalo co klatke). Pomiar: pod/mig.py na klatkach z --write-movie. ODDANE 27.12
- [x] 14. rekawiczki w sloncu: shadery/ludzie/tkanina.gdshader (czesc C, za zgoda koordynatora) - bs przygasza tylko bezposrednie slonce, lateks mocniej; skopiowane do C i projektu glownego. ODDANE 27.12
Do C (nie ruszane): skora ramion w ostrym sloncu nadal przepalona (godz=11, czl=groomer:12.7:-1.6:300)
Znane braki: koniec jezdni z=+-27 to granica bez widocznej przeszkody (auta musza tamtedy jechac); gracz na jezdni stoi na Y=0 (czesc D, patrz uwagi).
