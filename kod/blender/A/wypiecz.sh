cd /d/gra/groomer_prace/A/blender
jest(){ T=$1; shift; for g in $*; do [ $g = sondy ] && { [ -f lm/${T}_sondy.npy ] || return 1; } || { [ $g = sondy ] || [ -f lm/${T}_${g}_ods.exr ] || return 1; }; done; }
for T in S L B; do for g in sciany podloga meble stol sondy; do jest $T $g && continue; PROBKI=${PROBKI:-200} nice -n 15 /d/blender.exe -b salon_lm.blend -P wypiek_a.py -- $T $g 2>&1 | grep -E "Error|WYPIEK [SLB]|rror:"; done; done; echo KONIEC
