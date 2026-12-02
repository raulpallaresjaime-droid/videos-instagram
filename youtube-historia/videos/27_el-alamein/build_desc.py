# Genera descripcion.txt del episodio 27. Los capítulos (⏱️) se calculan con los tiempos reales de la voz:
# mientras no exista align.json (voz del 3 de diciembre) la descripción sale sin ellos.
import os, json, sys
here = os.path.dirname(os.path.abspath(__file__))
spec = json.load(open(os.path.join(here, 'spec.json')))
CAP = [(0, '23 de octubre de 1942, 21:40'), (2, 'La guerra del desierto'), (5, 'El Zorro del Desierto'), (12, 'La línea de El Alamein'), (15, 'Montgomery'),
       (18, 'Malta y los suministros'), (21, 'El engaño y los jardines del diablo'), (25, 'La batalla'), (32, 'La ruptura'), (38, 'El final del principio'), (42, 'Monty y el mito de Rommel'), (45, 'Memoria'), (47, 'Conclusión')]
cap = ''
al_p = os.path.join(here, 'align.json')
if os.path.exists(al_p) and os.path.getsize(al_p) > 1000 and not os.path.exists(os.path.join(here, '.voz_falsa')):
    al = json.load(open(al_p)); starts, off = [], 0
    for s in spec['scenes']:
        starts.append(al['character_start_times_seconds'][min(off, len(al['characters']) - 1)]); off += len(s['say'].strip()) + 1
    mmss = lambda t: f'{int(t // 60)}:{int(t % 60):02d}'
    cap = '⏱️ Capítulos\n' + '\n'.join(f'{mmss(0 if i == 0 else max(0, starts[i] - 0.25))} {t}' for i, t in CAP) + '\n\n'
sys.path.insert(0, os.path.join(here, '..', '..', 'engine')); import creditos
CRED = creditos.bloque(here, spec)
# Agrupar créditos de dominio público para no pasar de 5.000 caracteres con los capítulos
_l = CRED.split('\n'); _pel, _pd, _resto = [], [], []
for x in _l:
    if x.endswith(' (película, dominio público en EE. UU.; vía Wikimedia Commons)'): _pel.append(x[2:].split(' (película')[0])
    elif x.endswith(' (dominio público)'): _pd.append(x[2:-len(' (dominio público)')])
    else: _resto.append(x)
CRED = '\n'.join([_resto[0], '- Películas (dominio público en EE. UU.): ' + '; '.join(_pel), '- Fotos de dominio público: ' + '; '.join(_pd)] + _resto[1:])
titulo = 'El Alamein: el día que Rommel empezó a perder'
desc = f"""23 de octubre de 1942: casi 900 cañones británicos abren fuego a la vez en el desierto de Egipto. Empieza la segunda batalla de El Alamein, el duelo entre Rommel y Montgomery que cambió la guerra en África. En este documental: por qué se combatía en el desierto, Tobruk y «Lili Marleen», Malta y la guerra de los suministros, el engaño de la Operación Bertram, los «jardines del diablo», la batalla y la orden de Hitler de «victoria o muerte», las campanas de Inglaterra y el mito de Rommel.

📌 Capítulo 27 de la serie sobre la Segunda Guerra Mundial. Anterior: Batalla de las Ardenas. Próximo: El puente de Remagen.

{cap}📚 Fuentes
- Imperial War Museums; National Army Museum (Londres)
- Encyclopaedia Britannica; despacho oficial del general Alexander (London Gazette, 1948)
- Commonwealth War Graves Commission
Las cifras de efectivos y bajas son aproximadas y varían según las fuentes.

{CRED}

Contenido histórico y educativo. Este canal no hace apología de ninguna ideología: contamos la historia para que no se repita.

#historia #segundaguerramundial #elalamein #rommel #documental"""
tags = 'el alamein, batalla de el alamein, rommel, montgomery, afrika korps, zorro del desierto, tobruk, guerra del desierto, segunda guerra mundial, documental, historia'

open(os.path.join(here, 'descripcion.txt'), 'w').write(f"TÍTULO\n{titulo}\n\nDESCRIPCIÓN\n{desc}\n\nETIQUETAS\n{tags}\n")
print('OK descripcion.txt ·', len(titulo), 'car. título ·', len(desc), 'car. descripción', '(con capítulos)' if cap else '(sin capítulos: falta la voz)')
