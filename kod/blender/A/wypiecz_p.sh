# wypiecz_p.sh id [S L B] : lightmapa i sondy pokoju
cd /d/gra/groomer_prace/A/blender; I=$1; shift; for T in ${*:-S L B}; do PROBKI=${PROBKI:-256} nice -n 15 /d/blender.exe -b pok_$I.blend -P wypiek_p.py -- $I $T p_$I sondy 2>&1 | grep -E "Error|WYPIEK [SLB]|rror:"; done; echo KONIEC $I
