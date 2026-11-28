# Fotos del Bundesarchiv (archivo federal alemán), originales en alta resolución.
# Uso:
#   python3 bundesarchiv.py search "Hindenburg Porträt"      → signatura | fecha | tamaño | título
#   python3 bundesarchiv.py get "Bild 102-14439" salida.jpg   → descarga (máx. 2400 px) y apunta el crédito
#   python3 bundesarchiv.py check "Bild 102-14439"           → ¿está en Commons? (licencia verificable)
# OJO: solo vale la licencia CC BY-SA 3.0 DE si la foto está en Wikimedia Commons (donación de 2008).
# Si no está, el crédito queda marcado «SIN LICENCIA VERIFICADA» y la foto NO se debe usar.
import sys, re, html, json, urllib.request, urllib.parse, io, os, time
UA = {'User-Agent': 'HistoriaDocBot/1.0 (https://claude.ai/code; educational documentary video tool)'}

def get(u):
    for k in range(4):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=180).read()
        except Exception:
            if k == 3: raise
            time.sleep(15)

def en_commons(sig):
    """Título del fichero en Commons con esta signatura (donación de 2008, CC BY-SA 3.0 DE) o None.
    Solo las fotos que el Bundesarchiv publicó en Commons tienen licencia libre verificable;
    el portal del archivo no indica la licencia de cada foto."""
    q = urllib.parse.urlencode(dict(action='query', list='search', srnamespace=6, srlimit=10, format='json',
                                    srsearch=f'Bundesarchiv {sig}'))
    for k in range(8):
        try:
            d = json.loads(get('https://commons.wikimedia.org/w/api.php?' + q)); break
        except Exception: time.sleep(40)
    else: return None
    clave = sig.replace(' ', '')
    for x in d.get('query', {}).get('search', []):
        if 'Bundesarchiv' in x['title'] and clave in x['title'].replace(' ', '').replace('_', ''):
            return x['title']
    return None

def records(query):
    page = html.unescape(get('https://www.bild.bundesarchiv.de/dba/de/search/?query=' + urllib.parse.quote(query)).decode('utf-8', 'replace'))
    prev = 0
    for m in re.finditer(r'"orignalurl":"([^"]+)"', page):
        seg = page[prev:m.start()]; prev = m.end()
        f = lambda lab: (re.findall(r'"values":\["([^"]*)"\],"label":"' + lab + '"', seg) or [''])[-1]
        yield dict(sig=f('Signatur'), title=f('Archivtitel').replace('\n', ' '), size=f('Abmessungen'),
                   date=(re.findall(r'"date":"([^"]*)"', page[m.end():m.end() + 400]) or [''])[0],
                   url=m.group(1).replace('\\/', '/').replace('bundesbildarchiv.init-ag.de', 'bild.bundesarchiv.de'))

if sys.argv[1] == 'check':
    t = en_commons(sys.argv[2]); print(t or 'NO está en Commons: licencia no verificable'); sys.exit(0 if t else 1)
elif sys.argv[1] == 'search':
    seen = set()
    for r in records(sys.argv[2]):
        if r['sig'] in seen: continue
        seen.add(r["sig"]); print(f"{r['url'].split('/')[2][:5]} {r['sig']} | {r['date']} | {r['size']} | {r['title'][:110]}")
else:
    from PIL import Image
    sig, out = sys.argv[2], sys.argv[3]
    r = next((r for r in records(sig) if r['sig'] == sig), None)
    if not r: sys.exit(f'NO ENCONTRADA {sig}')
    im = Image.open(io.BytesIO(get(r['url']))).convert('RGB')
    im.thumbnail((2400, 2400)); im.save(out, quality=90)
    com = en_commons(sig)
    with open(os.path.join(os.path.dirname(os.path.abspath(out)), 'creditos.txt'), 'a') as fh:
        if com: fh.write(f"{os.path.basename(out)}\tBundesarchiv, {sig} ({r['title'][:80]})\tCC BY-SA 3.0 DE\t\n")
        else: fh.write(f"{os.path.basename(out)}\tBundesarchiv, {sig} ({r['title'][:80]})\tSIN LICENCIA VERIFICADA (no está en Commons): NO USAR\t\n")
    print('OK', out, im.size, '·', r['title'][:70])
    if com: print('   licencia verificada en Commons:', com)
    else: print('   ¡AVISO! Esta foto NO está en Wikimedia Commons: su licencia no es verificable. No la uses (o compruébalo a mano).')
