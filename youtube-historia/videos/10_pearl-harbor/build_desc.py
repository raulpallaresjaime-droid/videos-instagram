# Genera descripcion.txt del episodio 10. Los capítulos (⏱️) se calculan con los tiempos reales de la voz:
# mientras no exista align.json (voz del 3 de diciembre) la descripción sale sin ellos.
import os, json, sys
here = os.path.dirname(os.path.abspath(__file__))
spec = json.load(open(os.path.join(here, 'spec.json')))
CAP = [(0, '7:02: la mancha en el radar'), (2, 'Japón y la guerra de Asia'), (5, 'El embargo de petróleo'), (8, 'Yamamoto y el plan'), (12, 'La flota secreta'),
       (14, 'Los avisos que nadie unió'), (17, 'La mañana del 7 de diciembre'), (21, '«Tora, tora, tora»'), (24, 'El Oklahoma y el Arizona'), (27, 'Doris Miller'),
       (28, 'La segunda oleada'), (29, 'Un ataque en todo el Pacífico'), (30, 'El balance'), (32, 'Lo que no destruyeron'), (33, 'Los civiles de Honolulu'),
       (34, 'La nota que llegó tarde'), (35, '«Una fecha que vivirá en la infamia»'), (39, 'Hitler declara la guerra'), (42, 'De Midway al internamiento'),
       (45, 'Yamamoto, Kimmel y Short'), (48, 'El memorial del Arizona'), (49, 'Conclusión')]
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
titulo = 'Pearl Harbor: el ataque que Estados Unidos no vio venir'
desc = f"""Domingo 7 de diciembre de 1941, 7:02 de la mañana: un radar de Hawái detecta más de 350 aviones japoneses y alguien dice que no se preocupen. En menos de dos horas mueren 2.403 estadounidenses y la guerra se vuelve mundial. En este documental: el embargo de petróleo, el plan de Yamamoto, la flota secreta, los avisos que nadie unió, el minisubmarino del Ward, el Arizona y el Oklahoma, Doris Miller, la nota que llegó tarde, el discurso de la infamia, la declaración de guerra de Hitler y el internamiento de los japoneses-estadounidenses.

📌 Capítulo 10 de la serie sobre el nazismo y la Segunda Guerra Mundial. Anterior: Stalingrado. Próximo: Wannsee.

{cap}📚 Fuentes
- National Park Service (Pearl Harbor National Memorial): cronología minuto a minuto, víctimas y radar de Opana
- Naval History and Heritage Command (US Navy): fuerzas japonesas, Doris Miller, USS Ward
- Encyclopaedia Britannica y National WWII Museum: balance del ataque
- National Archives (NARA) y Cámara de Representantes de EE. UU.: discurso del 8 de diciembre y votaciones (82-0 y 388-1)
- National Archives: Orden Ejecutiva 9066 y Ley de Libertades Civiles de 1988
La frase del «gigante dormido» se atribuye a Yamamoto, pero no hay prueba de que la dijera. Las cifras de barcos y aviones dañados varían según cómo se cuenten; usamos las del NPS y la US Navy. «December 7th» (1943) mezcla metraje real y escenas recreadas: los pies de imagen lo indican.

{CRED}

Contenido histórico y educativo. Este canal no hace apología de ninguna ideología: contamos la historia para que no se repita.

#historia #segundaguerramundial #pearlharbor #documental #historiaenespañol"""
tags = 'pearl harbor, ataque a pearl harbor, 7 de diciembre de 1941, segunda guerra mundial, yamamoto, roosevelt, uss arizona, guerra del pacifico, japon, documental, historia'

open(os.path.join(here, 'descripcion.txt'), 'w').write(f"TÍTULO\n{titulo}\n\nDESCRIPCIÓN\n{desc}\n\nETIQUETAS\n{tags}\n")
print('OK descripcion.txt ·', len(titulo), 'car. título ·', len(desc), 'car. descripción', '(con capítulos)' if cap else '(sin capítulos: falta la voz)')
