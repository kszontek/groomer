cd /d/gra/groomer_prace/C/blender; PY=python
RN=${RN:-3} bash lud.sh "$@" > pod/gen.log 2>&1; n=0; for i in "$@"; do nice -n 10 $PY tekstury_ludzi.py $i & n=$((n+1)); [ $((n%3)) = 0 ] && wait; done; wait; bash importy.sh; source ../narz/env.sh; import_ | head -3; grep -E "ZAPIS|Error|line" pod/gen.log | cut -c1-90
