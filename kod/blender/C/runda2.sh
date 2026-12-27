# runda2.sh id... : ciala -> wlosy -> tekstury dla podanych osob (w tle, niski priorytet); koniec = plik pod/runda2.ok
cd /d/gra/groomer_prace/C/blender; rm -f pod/runda2.ok; . ./py.sh
RN=4 bash lud.sh "$@" > pod/r2_lud.log 2>&1; RN=3 bash wl.sh "$@" > pod/r2_wl.log 2>&1
[ -z "$BEZTEX" ] && nice -n 10 $PY tekstury_ludzi.py "$@" > pod/r2_tex.log 2>&1 && bash importy.sh >> pod/r2_tex.log 2>&1
date > pod/runda2.ok
