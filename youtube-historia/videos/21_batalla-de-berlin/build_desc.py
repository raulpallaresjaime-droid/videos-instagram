# Genera descripcion.txt del episodio 21. Los capítulos (⏱️) se calculan con los tiempos reales de la voz:
# mientras no exista align.json (voz del 3 de diciembre) la descripción sale sin ellos.
import os, json, sys
here = os.path.dirname(os.path.abspath(__file__))
spec = json.load(open(os.path.join(here, 'spec.json')))
CAP = [(0, '30 de abril de 1945'), (2, 'El búnker'), (7, 'Ancianos y niños: el Volkssturm'), (10, 'Zhúkov contra Kóniev'), (13, 'Las colinas de Seelow'),
       (15, 'El último cumpleaños'), (16, '«La guerra está perdida»'), (19, 'El cerco y Torgau'), (21, 'Las calles de Berlín'), (26, 'La vida en el búnker'),
       (29, 'La boda y el testamento'), (32, 'El suicidio'), (34, 'El Reichstag'), (36, 'Goebbels y la huida'), (39, 'La rendición'), (41, 'El precio'),
       (45, 'Qué pasó con el cuerpo de Hitler'), (48, 'El búnker hoy'), (51, 'Conclusión')]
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
titulo = 'Batalla de Berlín: los últimos días del Tercer Reich'
desc = f"""Abril de 1945: más de dos millones de soldados soviéticos atacan Berlín, defendida por restos del ejército, ancianos y niños. Ocho metros bajo tierra, Hitler vive sus últimos días en el búnker. En este documental: las colinas de Seelow, la carrera entre Zhúkov y Kóniev, la traición de Göring y Himmler, la boda con Eva Braun, el suicidio del 30 de abril, el asalto al Reichstag, la rendición, el precio en vidas y qué pasó con el cuerpo de Hitler.

📌 Capítulo 21 de la serie sobre el nazismo y la Segunda Guerra Mundial. Anterior: ¿Y si Alemania hubiera ganado? Próximo: Dresde.

{cap}📚 Fuentes
- Deutsches Historisches Museum (DHM) y Encyclopaedia Britannica: la batalla de Berlín
- G. F. Krivoshéiev, «Soviet Casualties and Combat Losses» (bajas soviéticas)
- FSB/archivos rusos y MI5: los últimos días de Hitler y el destino de sus restos
- Antony Beevor, «Berlín. La caída: 1945»; Traudl Junge, «Hasta el último momento»
Cifras aproximadas: las bajas alemanas y civiles varían según las fuentes.

{CRED}

Contenido histórico y educativo. Este canal no hace apología de ninguna ideología: contamos la historia para que no se repita.

#historia #segundaguerramundial #berlin1945 #hitler #documental"""
tags = 'batalla de berlín, berlín 1945, búnker de hitler, muerte de hitler, reichstag, fin de la segunda guerra mundial, eva braun, zhukov, segunda guerra mundial, documental, historia'

open(os.path.join(here, 'descripcion.txt'), 'w').write(f"TÍTULO\n{titulo}\n\nDESCRIPCIÓN\n{desc}\n\nETIQUETAS\n{tags}\n")
print('OK descripcion.txt ·', len(titulo), 'car. título ·', len(desc), 'car. descripción', '(con capítulos)' if cap else '(sin capítulos: falta la voz)')
