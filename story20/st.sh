n=$1; d=$(python3 -c "
import re
t=open('ep/$n/index.html').read()
m=re.search(r'DUR\s*=\s*([0-9.]+)',t);print(m.group(1) if m else 40)")
ts=$(python3 -c "d=float('$d');print(','.join('%.1f'%(d*(i+.5)/16) for i in range(16)))")
python3 /tmp/rs/pk/randomania-studio/tools/render_html.py ep/$n --stills $ts >/dev/null 2>&1
python3 sheet.py $n
