# Genera descripcion.txt del episodio 15. Los capítulos (⏱️) se calculan con los tiempos reales de la voz:
# mientras no exista align.json (voz del 3 de diciembre) la descripción sale sin ellos.
import os, json, sys
here = os.path.dirname(os.path.abspath(__file__))
spec = json.load(open(os.path.join(here, 'spec.json')))
CAP = [(0, '5 de julio de 1943'), (2, 'Después de Stalingrado'), (4, 'El saliente de Kursk'), (7, 'Operación Ciudadela'), (8, 'Hitler duda'),
       (10, 'Espías: los soviéticos lo sabían'), (12, 'Las defensas más profundas de la historia'), (15, 'Los partisanos'), (17, 'Tiger, Panther y T-34'),
       (21, 'Empieza la batalla'), (22, 'El norte: Model y Ponyri'), (26, 'El sur: Manstein'), (28, 'Prójorovka'), (30, 'Mito y realidad'),
       (34, 'Sicilia: Hitler detiene la ofensiva'), (36, 'La contraofensiva soviética'), (39, 'El precio'), (43, 'El fin se vuelve inevitable'),
       (46, 'Los hombres y las mujeres de Kursk'), (48, 'Tierra quemada'), (50, 'Qué fue de ellos'), (52, 'Prójorovka hoy'), (53, 'Conclusión')]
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
titulo = 'Kursk: la mayor batalla de carros de la historia'
desc = f"""5 de julio de 1943: Alemania lanza su última gran ofensiva en el este contra el saliente de Kursk. Pero los soviéticos lo sabían todo y llevaban meses esperando: trincheras, minas, cañones y unos 5.000 carros. En este documental: la operación Ciudadela, las dudas de Hitler, los espías, los Tiger y los T-34, Ponyri, el mito y la realidad de Prójorovka, el desembarco en Sicilia y la contraofensiva que cambió la guerra.

📌 Capítulo 15 de la serie sobre el nazismo y la Segunda Guerra Mundial. Anterior: Gueto de Varsovia. Próximo: Mengele.

{cap}📚 Fuentes
- David M. Glantz y Jonathan M. House, «The Battle of Kursk» (1999)
- Karl-Heinz Frieser y otros, «Das Deutsche Reich und der Zweite Weltkrieg», vol. 8 (Oficina de Historia Militar alemana)
- Valeri Zamulin, «Demolishing the Myth: The Tank Battle at Prokhorovka»
- Encyclopaedia Britannica y The National WWII Museum (Nueva Orleans)
Las cifras de soldados, carros y bajas varían según las fuentes: damos valores aproximados.

{CRED}

Contenido histórico y educativo. Este canal no hace apología de ninguna ideología: contamos la historia para que no se repita.

#historia #segundaguerramundial #kursk #documental #historiaenespañol"""
tags = 'batalla de kursk, kursk, prokhorovka, operación ciudadela, segunda guerra mundial, frente oriental, tiger, t-34, manstein, zhukov, documental, historia'

open(os.path.join(here, 'descripcion.txt'), 'w').write(f"TÍTULO\n{titulo}\n\nDESCRIPCIÓN\n{desc}\n\nETIQUETAS\n{tags}\n")
print('OK descripcion.txt ·', len(titulo), 'car. título ·', len(desc), 'car. descripción', '(con capítulos)' if cap else '(sin capítulos: falta la voz)')
