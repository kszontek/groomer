# tex2.sh id... : tekstury skor w 2 procesach + import ustawien; koniec = pod/tex2.ok
cd /d/gra/groomer_prace/C/blender; rm -f pod/tex2.ok; . ./py.sh; A=("$@"); n=$(( ($#+1)/2 ))
nice -n 10 $PY tekstury_ludzi.py "${A[@]:0:n}" > pod/tx_a.log 2>&1 & nice -n 10 $PY tekstury_ludzi.py "${A[@]:n}" > pod/tx_b.log 2>&1 & wait; bash importy.sh > pod/tx_i.log 2>&1; date > pod/tex2.ok
