# Część B – stan (26.12.2026)
## Gotowe i oddane
- src/Zwierz (Szkielet, DaneZw, Futro, Zwierze, Ruch), shadery/zwierz, dane/zwierz (16 gatunków, WSZYSTKIE z nowymi modelami), proby/B/ProbaZwierz.
- Pozy: stoi, siedzi, leży, na rękach, otrzepuje, chód/trucht (IK, stopy stoją w świecie). Obejrzane na wszystkich 16.
- Runda wg uwag koordynatora: husky (kufa, uszy, kryza, zawinięty ogon, maska, granice plam z włosów), ragdoll/mainecoon/brytyjczyk (większa okrągła głowa, policzki, kryza, uszy), doodle (krótsze miękkie fale, kremowy), corgi i owczarek (maska), fretka, jamnik; uszy stojące szersze, grubsze, z włosem na brzegu i w środku; ogony bez zgrubień; powieki w kolorze futra; niższe zęby.
- Białe punkty: MSAA ekstrapoluje varyingi poza trójkąt -> ujemny kolor -> pow/sqrt = NaN. Zabezpieczone wszystkie pow, sqrt, normalize. Serie 20 klatek (w połowie mokry): studio husky, pudel; salon husky, pudel, mops, ragdoll: 0 podejrzanych klatek.
## Pomiary (RTX 4070 współdzielona z innymi procesami, studio)
- 2560x1440 MSAA4x, zwierzę na cały kadr: razem 8,4 ms doodle, 6,6 ms mops; bez zwierzęcia 2,1-2,3 ms. Cień poniżej szumu pomiaru.
- 1920x1080 doodle: MSAA4x 5,6 / MSAA2x 4,4 / FXAA 3,5 / SMAA 3,5 / TAA 4,0 / FSR2 77% 3,4 ms.
- Kamera musi mieć maskę bez warstwy 3 (bit 4), lustro bez warstwy 2 (bit 2) - w Gracz.cs i Lustro.cs jest dobrze.
## Robocze
- `source narz/env.sh; source blender/r.sh`; `r nazwa gat=mops widok=pysk poza=Siedzi`; `mac "gatunki" "arg1;arg2" kol`; `prz gatunek` (z portretem); `gen gatunek...`; `$C blender/nan.py wzorzec`. Dodatkowe arg proby: salon=1, seria=20, zmoc=1, bez=kam|lus|cien|cale, drugi=5, aa=m2|m1|s1|s2|taa|fsr2.
- Salon 2560x1440 doodle na cały kadr: 17,3 ms przy soft_shadow_filter_quality=4, 9,9 ms przy 2 (wygląd ten sam); sam salon 5,0 -> 3,5 ms. ZALECENIE dla koordynatora: w project.godot directional_shadow/soft_shadow_filter_quality=2. Pysk z bliska 10,8, mops 7,2 (quality 2). FSR2 77%: 5,5 ms.
- LOD futra: pełna liczba pasm dopiero przy zbliżeniu (Futro.Lod, stała 2.0); Futro.Jakosc 1 / .6 / .35 jako ustawienie jakości.
## Zostało (drobne)
- jasna obwódka wokół łap na blacie (SSR z części A), powieki to gładka skóra bez włosków, wąsy kotów proste, ucho_* bez osobnych pędzelków u Maine Coona.
