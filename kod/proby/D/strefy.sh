# strefy.sh "gat,gat" "gat" ... [-- argumenty]: praca narzedziem w punktach calego ciala (postawa, ostrze, druga dlon)
source proby/D/test.sh; F='^ .*\[[0-9]+\]|skora|WARN|   at|backtr|\.webp|leaked|BLOK|Exception|AUTO|^\[|Rzeczy:'
g=(); while [ $# -gt 0 ] && [ "$1" != "--" ]; do g+=("$1"); shift; done; shift; i=0
for x in "${g[@]}"; do i=$((i+1)); (hl proba=ProbaGracz sc=strefy dbg=1 gat=$x "$@" > pod/t$i.txt)& done; wait
for k in $(seq $i); do grep -vE "$F" pod/t$k.txt | sed -E 's/([0-9]\.[0-9]{2})[0-9]+/\1/g' | cut -c1-220; done
