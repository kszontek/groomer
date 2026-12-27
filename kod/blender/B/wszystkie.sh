# arkusz: portret z wzor_zwierzeta / cale zwierze / pysk dla podanych gatunkow -> pod/<wynik>.jpg
source narz/env.sh; source blender/r.sh; W1=$1; shift; L=()
for g in $@; do L+=(pod/w_$g.png pod/x0_$g.png pod/x1_$g.png pod/x2_$g.png); for q in "0 caly" "1 profil" "2 pysk"; do set -- $q; KL=6 r x$1_$g gat=$g kroki=60 w=720 h=560 widok=$2 >/dev/null & while [ $(jobs -r | wc -l) -ge 4 ]; do wait -n; done; done; done; wait
grep -h "^ERROR\|SHADER" pod/x?_*.log | sort | uniq -c | head -3; $C blender/arkusz.py pod/$W1.jpg 4 480 "${L[@]}"
