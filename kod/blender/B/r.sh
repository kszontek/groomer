gra(){ timeout ${T:-90} nice -n 15 "$G" --path "$KAT" -- "$@" 2>&1 | grep -vE "^Godot Engine|^Vulkan|^$|OpenGL"; }
# r nazwa klucz=wartosc... -> pod/nazwa.png, krotki wypis bledow i czasow
r(){ n=$1; shift; gra proba=ProbaZwierz foto=$KAT/pod/$n.png czekaj=1 klatki=${KL:-50} "$@" </dev/null >pod/$n.log; grep -hE "SHADER ERROR|^ERROR|   at: .*res://|FPS|TRAF|NAF|masa" pod/$n.log | cut -c1-230 | sort | uniq -c | head -${WYP:-8}; }
C="python"
# mac "gatunki" "argumenty1;argumenty2;..." [kol] -> pod/ark.jpg (wiersz = zestaw argumentow, kolumna = gatunek)
mac(){ rm -f pod/m?_*.log; local L=() i=0; IFS=';' read -ra Q <<<"$2"; for q in "${Q[@]}"; do for g in $1; do L+=(pod/m${i}_$g.png); rm -f pod/m${i}_$g.png; KL=${KL:-22} r m${i}_$g gat=$g w=${W:-800} h=${H:-600} $q >/dev/null & while [ $(jobs -r | wc -l) -ge ${J:-4} ]; do wait -n; done; done; i=$((i+1)); done; wait; grep -h "^ERROR\|SHADER" pod/m?_*.log | sort | uniq -c | head -4; $C blender/arkusz.py ${O:-pod/ark.jpg} ${3:-$(wc -w <<<"$1")} ${S:-480} "${L[@]}"; }
# gen gatunek... : Blender w tle, niski priorytet, po 3 naraz
gen(){ for g in "$@"; do ( timeout 900 nice -n 5 /d/blender.exe -b --factory-startup -P $KAT/blender/zwierz.py -- $g </dev/null >pod/gen_$g.log 2>&1; grep -E "Error|error|File .*zwierz|ZAPIS" pod/gen_$g.log | tail -3 | sed "s/^/$g: /"; grep -q ZAPIS pod/gen_$g.log || echo "$g: BRAK ZAPISU" ) & while [ $(jobs -r | wc -l) -ge ${JG:-3} ]; do wait -n; done; done; wait; }
# prz gatunek [dodatkowe arg]: 6 ujec + wzor -> pod/prz_<gat>.jpg
prz(){ local g=$1; shift; rm -f pod/q*_$g.png pod/q*_$g.log; local i=0 L=(pod/w_$g.png); for q in "widok=caly" "widok=przod" "widok=profil" "widok=pysk" "widok=twarz" "widok=lapy" "widok=tyl"; do L+=(pod/q${i}_$g.png); KL=8 r q${i}_$g gat=$g kroki=60 w=640 h=560 $q "$@" >/dev/null & while [ $(jobs -r | wc -l) -ge ${J:-2} ]; do wait -n; done; i=$((i+1)); done; wait; grep -h "^ERROR\|SHADER" pod/q?_$g.log | sort | uniq -c | head -4; $C blender/arkusz.py pod/prz_$g.jpg 4 ${S:-400} "${L[@]}"; }
# obr gatunek [arg]: cztery ujecia siadu na ciemnym tle + wzor -> pod/obr.jpg (B=bez wzoru)
obr(){ local g=$1; shift; rm -f pod/o_${g}_?.png; KL=3 T=120 r o_$g gat=$g widok=obrot bezobrozy=1 w=750 h=900 poza=${PO:-Siedzi} kroki=140 pozaplik=pod/poza_$g.txt "$@"; $C blender/obr.py ${O2:-pod/obr.jpg} pod/o_${g}_ ${B:-1}; }
# cyk gatunek [ujecia] [probki]: render Cycles tych samych pasm -> pod/cyk.jpg
cyk(){ timeout 900 nice -n 5 /d/blender.exe -b --factory-startup -P $KAT/blender/cyk.py -- "$@" </dev/null >pod/cyk_$1.log 2>&1; grep -E "Error|File .*cyk|PASMA" pod/cyk_$1.log | tail -4; $C blender/obr.py pod/cyk.jpg pod/c_$1_ 1; }
