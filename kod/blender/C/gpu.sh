# narz_gpu.sh "args"... : koszt GPU ludzi 1440p (w jednym procesie, odporny na inne programy)
source /d/gra/groomer_prace/C/narz/env.sh; for a in "$@"; do echo "== $a" | cut -c1-60; timeout 100 bash -c "source $KAT/narz/env.sh; gra proba=ProbaLudzie czekaj=1 w=${GW:-2560} h=${GH:-1440} klatki=25 pomiar=${N:-40} foto=$KAT/pod/_g.png $a" | grep -E "KOSZT p15|WL |ERROR|Exc"; done
