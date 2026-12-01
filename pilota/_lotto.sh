# uso: bash pilota/_lotto.sh N  -> raccoglie i primi N comuni ancora senza dossier
cd /c/Users/07500932/Articolo-analisi
mapfile -t L < <(python -I -c "
import re,os
for c in open('pilota/_restanti.txt',encoding='utf-8').read().split('\n'):
    if c and not os.path.exists('pilota/dossier/%s.md'%re.sub(r'[^A-Za-z0-9_-]','_',c)): print(c)
" | head -${1:-3})
[ ${#L[@]} -eq 0 ] && { echo FINITO; exit 0; }
python -I scripts/pilota_raccogli.py "${L[@]}" 2>&1 | grep --line-buffered -v "wrong pointing\|XObject\|Ignoring\|incorrect startxref\|Multiple definitions\|Stream length" | tee -a pilota/raccolta_lotti.log
