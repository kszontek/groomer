# paczki.sh "typy1" "typy2" "typy3" : trzy proby skladania obok siebie
source proby/D/test.sh; F='^ .*\[[0-9]|skora|WARN|   at |backtr|\.webp|leaked|BLOK|celuje|Rzeczy:|w gore'
i=0; for t in "$@"; do i=$((i+1)); (hl proba=ProbaZaop sc=paczka dbg=1 rz=$t >pod/me$i.txt)& done; wait
for k in $(seq $i); do grep -hvE "$F" pod/me$k.txt | sed -E 's/([0-9]\.[0-9]{2})[0-9]+/\1/g; s/, zad.*Stoi/ S/; s/, od czlowieka//; s/zad //' | cut -c1-260; done
