# blat.sh "stol reka stoi" "lada zmiotka mysz" ... : zgarnianie siersci (nar: reka|zmiotka|szuf, ster: stoi|mysz|npc)
source /d/gra/groomer_prace/D/proby/D/test.sh; i=0
for x in "$@"; do set -- $x; i=$((i+1)); (T=100 hl proba=ProbaBlat gdzie=$1 nar=$2 ster=$3 $4 $5 > pod/b_$i.txt)& [ $((i%3)) = 0 ] && wait; done; wait
for k in $(seq $i); do grep -hE "blacie .* podpow|WYNIK|biore|w rece|Exception:|at Groomer.*(Zgar|Klaki|Blat)" pod/b_$k.txt | grep -v NullRef | cut -c1-330; done
