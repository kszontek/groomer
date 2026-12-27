# lud.sh id... : generuj ludzi (po 4 naraz, niski priorytet)
cd /d/gra/groomer_prace/C/blender; n=0; for i in "$@"; do nice -n 10 /d/blender.exe -b --factory-startup -P ludzie.py -- $i > pod/l_$i.log 2>&1 & n=$((n+1)); [ $((n%${RN:-4})) = 0 ] && wait; done; wait; for i in "$@"; do grep -hE "Error|line [0-9]|ZAPIS|BRAK|TKANINA" pod/l_$i.log | cut -c1-${SZ:-130}; done
