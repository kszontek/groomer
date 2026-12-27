# Kazdy gatunek: uslugi z argumentu (domyslnie uszy+pazury), po 4 naraz. bash proby/E/gatunki.sh uszy+pazury
cd "$(dirname "${BASH_SOURCE[0]}")/../.."; source narz/env.sh; mkdir -p pod/g; U=${1:-uszy+pazury}; export G KAT U
one(){ nice -n 10 timeout 100 "$G" --headless --path "$KAT" -- bot=dzien szyb=12 limit=${L:-50} maxkl=1 dbg=1 zapis=g$1 gat=$1 usl=$U ziarno=5 >pod/g/$1.txt 2>&1; echo "$1 $(grep -a -m1 WYNIK pod/g/$1.txt | cut -c14-100) | $(grep -aE "^BLAD" pod/g/$1.txt | cut -c1-110 | sort | uniq -c | sort -rn | head -2 | tr '\n' ';')"; }; export -f one
printf '%s\n' ${GAT:-doodle buldog husky owczarek pudel corgi jamnik mops brytyjczyk mainecoon ragdoll krolik swinka chomik fretka szynszyla} | xargs -P 5 -I{} bash -c 'one {}'
