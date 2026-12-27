# wypiecz_b.sh "plik:id:T" ... : udzial scian i podlogi w sondach
cd /d/gra/groomer_prace/A/blender; for q in $*; do IFS=: read f i t <<< $q; nice -n 15 /d/blender.exe -b $f.blend -P wypiek_b.py -- $i $t 2>&1 | grep -E "rror|BARWA|czarne" | grep -v HIP; done
