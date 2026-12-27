# Portrety klientow (k1-k8), asystentek (a1-a3) i 16 gatunkow z aktualnych modeli gry do dane/gra/portrety (+ .import keep).
# bash proby/E/portrety.sh            wszystkie (ok. minuty, otwiera okno)
# bash proby/E/portrety.sh doodle+a2  wybrane
cd "$(dirname "${BASH_SOURCE[0]}")/../.."; source narz/env.sh
nice -n 10 timeout 280 "$G" --path "$KAT" -- ekran=portrety zapis=portrety w=640 h=360 kat=$KAT/dane/gra/portrety tylko=${1:-} 2>&1 | tee pod/portrety.txt | grep -aE "PORTRET|^ERROR" | sort | uniq -c
