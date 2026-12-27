# Automat E: dwa pelne dni rownolegle (dzien 1 sam gracz, dzien 2 z asystentka), potem wczytanie zapisu z dnia 1.
# bash proby/E/test.sh [sciezka do GROOMER.exe]   (bez argumentu: Godot z tej kopii). Bez okna, niski priorytet, ok. 100 s
cd "$(dirname "${BASH_SOURCE[0]}")/../.."; source narz/env.sh; mkdir -p pod/t; S=${SZ:-12}; L=${L:-150}
r(){ o=pod/t/$1.txt; shift; if [ -n "$EXE" ]; then nice -n 10 timeout $((L+40)) "$EXE" --headless -- limit=$L szyb=$S dziennik=1 dbg=1 "$@" >$o 2>&1; else nice -n 10 timeout $((L+40)) "$G" --headless --path "$KAT" -- limit=$L szyb=$S dziennik=1 dbg=1 "$@" >$o 2>&1; fi; }
EXE=$1
r d1 bot=dzien zapis=d1 ziarno=${Z1:-11} & r d2 bot=asyst start=2 as=${AS:-a1} zapis=d2 ziarno=${Z2:-12} & wait
r z bot=dzien dalej=1 zapis=d1 maxkl=0 dni=2 limit=40
for k in d1 d2 z; do echo "$k: $(grep -a WYNIK pod/t/$k.txt || echo BRAK WYNIKU)"; grep -aE "^BLAD|Exception|^ERROR: S" pod/t/$k.txt | grep -v NullReference | sort | uniq -c | head -5; done
