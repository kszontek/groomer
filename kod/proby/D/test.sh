# source proby/D/test.sh : graD = z obnizonym priorytetem; hl = bez okna (logika)
source /d/gra/groomer_prace/D/narz/env.sh
graD(){ timeout ${T:-90} nice -n 10 "$G" --path "$KAT" -- "$@" 2>&1 | grep -vE "^Godot Engine|^Vulkan|^$|OpenGL|^ZRZUT"; }
hl(){ timeout ${T:-90} nice -n 10 "$G" --headless --fixed-fps 60 --path "$KAT" -- "$@" 2>&1 | grep -vE "^Godot Engine|^$|^ZRZUT"; }
PYV="python"
# ark wynik.png kolumny pliki... : arkusz
ark(){ "$PYV" -c "
import sys; from PIL import Image
o,k=sys.argv[1],int(sys.argv[2]); f=sys.argv[3:]; I=[Image.open(x).convert('RGB') for x in f]; w,h=I[0].size
if k*w>1900: s=1900/(k*w); w,h=int(w*s),int(h*s); I=[i.resize((w,h)) for i in I]
n=(len(I)+k-1)//k; A=Image.new('RGB',(k*w,n*h)); [A.paste(i,((j%k)*w,(j//k)*h)) for j,i in enumerate(I)]; A.save(o)" "$@"; }
# test kazdej rzeczy w 6 procesach: run [argumenty]
run(){ rm -f pod/w?.txt; for g in "0 1 2" "3 4 5"; do for k in $g; do hl proba=ProbaGracz sc=wszystko n=6 k=$k "$@" > pod/w$k.txt & done; wait; done; grep -h "ZLE" pod/w?.txt | cut -c1-140; grep -h WYNIK pod/w?.txt; }
