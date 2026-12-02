# Genera descripcion.txt del episodio 28. Los capítulos (⏱️) se calculan con los tiempos reales de la voz:
# mientras no exista align.json (voz del 3 de diciembre) la descripción sale sin ellos.
import os, json, sys
here = os.path.dirname(os.path.abspath(__file__))
spec = json.load(open(os.path.join(here, 'spec.json')))
CAP = [(0, '7 de marzo de 1945'), (2, 'El Rin, la última barrera'), (5, 'La orden de Hitler'), (7, 'El puente Ludendorff'), (13, 'Ha llegado el momento'), (15, 'Karl Timmermann'), (17, 'La explosión y la carrera'),
       (24, 'Cruce el Rin sin mojarse los pies'), (29, 'El tribunal de Hitler'), (32, 'Diez días de ataques'), (38, 'El derrumbe'), (41, 'Alemania se derrumba'), (46, '¿Acortó la guerra?'), (49, 'Memoria'), (52, 'Conclusión')]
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
titulo = 'El puente de Remagen: 10 días que acortaron la guerra'
desc = f"""7 de marzo de 1945: los alemanes han volado todos los puentes del Rin. Todos menos uno. En Remagen, un teniente estadounidense de 22 años, Karl Timmermann, recibe la orden de cruzar un puente que puede saltar por los aires en cualquier momento. En este documental: la orden de Hitler, el puente Ludendorff, la carga que no lo derribó, la carrera bajo el fuego, el tribunal que condenó a los oficiales alemanes, diez días de bombas, hombres rana y cohetes V-2, el derrumbe del 17 de marzo y lo que queda hoy del puente.

📌 Capítulo 28 de la serie sobre la Segunda Guerra Mundial. Anterior: El Alamein. Próximo: el Anschluss.

{cap}📚 Fuentes
- Ken Hechler, «The Bridge at Remagen» (1957); US Army Center of Military History, «The Last Offensive»
- National WWII Museum; Encyclopaedia Britannica
- Friedensmuseum Brücke von Remagen
Algunas cifras (tropas que cruzaron, bajas, ejecutados) son aproximadas y varían según las fuentes.

{CRED}

Contenido histórico y educativo. Este canal no hace apología de ninguna ideología: contamos la historia para que no se repita.

#historia #segundaguerramundial #remagen #documental #rin"""
tags = 'puente de remagen, remagen, puente ludendorff, karl timmermann, cruce del rin, rin 1945, segunda guerra mundial, frente occidental, documental, historia'

open(os.path.join(here, 'descripcion.txt'), 'w').write(f"TÍTULO\n{titulo}\n\nDESCRIPCIÓN\n{desc}\n\nETIQUETAS\n{tags}\n")
print('OK descripcion.txt ·', len(titulo), 'car. título ·', len(desc), 'car. descripción', '(con capítulos)' if cap else '(sin capítulos: falta la voz)')
