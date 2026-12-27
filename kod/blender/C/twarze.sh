# twarze.sh plik.png id...  -> twarze w kadrze wzgledem oczu; KP=x,y(gora),z(bok) kamery, CE=cel, FOV, X=dodatkowe argumenty, R=rozmiar
O=$1; shift; A=(); for i in "$@"; do A+=("ids=$i salon=stol_ja twarz=${KP:-.80,.02,.28} cel=${CE:-0,-.02,0} fov=${FOV:-19} $X"); done
rm -f /d/gra/groomer_prace/C/pod/$O; RN=${RN:-2} timeout ${LIM:-110} bash /d/gra/groomer_prace/C/blender/kadry.sh $O ${R:-1000x1000} "${A[@]}" | grep -iE "error|except"; ls -la --time-style=+%T /d/gra/groomer_prace/C/pod/$O
