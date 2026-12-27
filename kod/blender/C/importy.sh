# ustawienia importu tekstur: BC7 + mipmapy (normalne: RG)
cd /d/gra/groomer_prace/C/dane/ludzie/tex; for f in *.webp; do [ -f $f.import ] && continue; n=0; case $f in n_*|*_n.webp) n=1;; esac
printf '[remap]\nimporter="texture"\ntype="CompressedTexture2D"\n[deps]\nsource_file="res://dane/ludzie/tex/%s"\n[params]\ncompress/mode=2\ncompress/high_quality=true\ncompress/normal_map=%s\nmipmaps/generate=true\nprocess/fix_alpha_border=false\ndetect_3d/compress_to=0\n' $f $((n==1?1:2)) > $f.import; done
