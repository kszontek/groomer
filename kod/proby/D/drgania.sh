# drgania.sh "gdzie nz gat tryb" ... : 60 s pracy z udawana mysza, wypisuje drgania kamery i zmiany pozy (najwyzej 3 naraz)
source /d/gra/groomer_prace/D/proby/D/test.sh; i=0
for x in "$@"; do set -- $x; i=$((i+1)); (hl proba=ProbaDrgania gdzie=$1 nz=$2 gat=$3 tryb=$4 $5 $6 > pod/dr$i.txt)& [ $((i%3)) = 0 ] && wait; done; wait
for k in $(seq $i); do grep -A5 "WYNIK" pod/dr$k.txt || tail -3 pod/dr$k.txt; done
