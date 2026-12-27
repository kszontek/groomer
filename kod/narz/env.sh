# source narz/env.sh ; bud = kompilacja C#, import_ = import zasobow, gra = uruchom
export DOTNET_ROOT=/d/gra/narzedzia/dotnet DOTNET_CLI_TELEMETRY_OPTOUT=1 DOTNET_NOLOGO=1; export PATH=$DOTNET_ROOT:$PATH
G=/d/gra/narzedzia/godot/Godot_v4.8-stable_mono_win64_console.exe
KAT=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd -W)
bud(){ dotnet build "$KAT/Groomer.csproj" -v q -clp:NoSummary 2>&1 | grep -E "error|Error" | sort -u | head -${1:-20}; }
import_(){ timeout ${TI:-900} "$G" --headless --path "$KAT" --import 2>&1 | grep -E "ERROR|SCRIPT" | head; }
gra(){ timeout ${T:-90} "$G" --path "$KAT" -- "$@" 2>&1 | grep -vE "^Godot Engine|^Vulkan|^$|OpenGL"; }
# dane/rzeczy i dane/gra sa czytane surowo (FileAccess): musza miec importer="keep", inaczej w EXE ich nie ma
zachowaj(){ local f; find "$KAT/dane/rzeczy" "$KAT/dane/gra" -type f \( -name '*.webp' -o -name '*.png' -o -name '*.ttf' -o -name '*.woff2' \) | while read -r f; do grep -qs 'importer="keep"' "$f.import" || printf '[remap]\n\nimporter="keep"\n' > "$f.import"; done; }
# eksport [plik.exe]: caly EXE; najpierw zachowaj, kompilacja, import
eksport(){ zachowaj; local e; e=$(bud 5); [ -n "$e" ] && { echo "$e"; return 1; }; import_; timeout ${TE:-170} "$G" --headless --path "$KAT" --export-release Windows "${1:-../Groomer_EXE/GROOMER.exe}" 2>&1 | grep -E "ERROR|error"; ls -la --time-style=+%H:%M "$KAT/${1:-../Groomer_EXE/GROOMER.exe}"; }
