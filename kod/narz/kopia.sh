# Praca rownolegla: kazda czesc ma wlasna kopie D:/gra/groomer_prace/<A..E>.
# bash narz/kopia.sh nowa X | wez X (pobierz cudze gotowe czesci do kopii X) | oddaj X (po czystej kompilacji: moje katalogi -> projekt glowny)
Z=/d/gra/groomer_godot; P=/d/gra/groomer_prace/$2
declare -A M=([A]=Salon:salon [B]=Zwierz:zwierz [C]=Ludzie:ludzie [D]=Rzeczy:rzeczy [E]=Gra:gra)
kop(){ s=$(cygpath -w "$1"); d=$(cygpath -w "$2"); MSYS_NO_PATHCONV=1 robocopy "$s" "$d" /MIR /NFL /NDL /NJH /NJS /NP /MT:8 >/dev/null; }
czesc(){ S=${M[$3]%%:*}; D=${M[$3]##*:}; for k in src/$S shadery/$D dane/$D proby/$3; do mkdir -p "$1/$k"; kop "$1/$k" "$2/$k"; done; }
case $1 in
nowa) mkdir -p $P/pod; for k in src shadery dane proby narz; do kop $Z/$k $P/$k; done; cp $Z/{project.godot,Groomer.csproj,Groomer.sln,Main.tscn,export_presets.cfg,.gitignore,KONTRAKT.md,PROMPT.md} $P/ 2>/dev/null;;
wez) for c in A B C D E; do [ $c = $2 ] || czesc $Z $P $c; done; for k in src/Rdzen shadery/rdzen narz; do kop $Z/$k $P/$k; done; cp $Z/{project.godot,KONTRAKT.md,ROZBUDOWA.md} $P/;;
oddaj) source $P/narz/env.sh; e=$(bud 5); [ -n "$e" ] && { echo "NIE KOMPILUJE SIE: $e"; exit 1; }; czesc $P $Z $2; echo oddane $2;;
esac
